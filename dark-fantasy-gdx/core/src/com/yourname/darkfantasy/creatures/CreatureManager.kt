package com.yourname.darkfantasy.creatures

import com.badlogic.gdx.math.Vector2
import com.yourname.darkfantasy.combat.CombatSystem
import com.yourname.darkfantasy.player.PlayerController
import kotlin.random.Random

enum class AIState {
    LURKING, AGGRESSIVE, PATROLLING, DEAD
}

enum class CreatureType {
    SKELETON, GHOUL
}

class Creature(
    val type: CreatureType,
    val position: Vector2,
    var health: Int,
    val damage: Int,
    private val movementSpeed: Float,
    private val detectionRange: Float,
    private val attackRange: Float,
    val patrolPoints: List<Vector2> = emptyList()
) {
    var aiState = if (patrolPoints.isEmpty()) AIState.LURKING else AIState.PATROLLING
    private var currentPatrolPointIndex = 0
    private val velocity = Vector2()

    fun update(delta: Float, playerController: PlayerController, combatSystem: CombatSystem) {
        val playerPosition = playerController.getPosition()
        val distanceToPlayer = position.dst(playerPosition)

        when (aiState) {
            AIState.LURKING -> {
                if (distanceToPlayer < detectionRange) {
                    aiState = AIState.AGGRESSIVE
                }
            }
            AIState.PATROLLING -> {
                if (distanceToPlayer < detectionRange) {
                    aiState = AIState.AGGRESSIVE
                    return
                }

                if (patrolPoints.isNotEmpty()) {
                    val targetPoint = patrolPoints[currentPatrolPointIndex]
                    if (position.dst(targetPoint) < 5f) {
                        currentPatrolPointIndex = (currentPatrolPointIndex + 1) % patrolPoints.size
                    }
                    velocity.set(targetPoint).sub(position).nor().scl(movementSpeed * 0.5f) // Move slower when patrolling
                    position.add(velocity.x * delta, velocity.y * delta)
                } else {
                    // Если нет точек патрулирования, просто скрываться
                    aiState = AIState.LURKING
                }
            }
            AIState.AGGRESSIVE -> {
                if (distanceToPlayer > detectionRange * 1.5f) {
                    aiState = if (patrolPoints.isNotEmpty()) AIState.PATROLLING else AIState.LURKING
                    velocity.set(0f, 0f)
                } else {
                    // Двигаться к игроку
                    velocity.set(playerPosition).sub(position).nor().scl(movementSpeed)
                    position.add(velocity.x * delta, velocity.y * delta)

                    if (distanceToPlayer < attackRange) {
                        // Атаковать игрока
                        combatSystem.handleCreatureAttack(this, playerController)
                    }
                }
            }
            AIState.DEAD -> {
                // Ничего не делать
            }
        }
    }

    fun takeDamage(damage: Int) {
        health = (health - damage).coerceAtLeast(0)
        if (health == 0) {
            aiState = AIState.DEAD
        }
    }
}

class CreatureManager(
    private val playerController: PlayerController,
    private val combatSystem: CombatSystem
) {
    val creatures = mutableListOf<Creature>()

    init {
        spawnInitialCreatures()
    }

    private fun spawnInitialCreatures() {
        spawnCreature(
            CreatureType.SKELETON,
            Vector2(200f, 300f),
            listOf(Vector2(100f, 100f), Vector2(300f, 100f), Vector2(300f, 400f), Vector2(100f, 400f))
        )
        spawnCreature(
            CreatureType.GHOUL,
            Vector2(500f, 400f) // This one will remain lurking
        )
    }

    fun spawnCreature(type: CreatureType, position: Vector2, patrolPoints: List<Vector2> = emptyList()) {
        val creature = when (type) {
            CreatureType.SKELETON -> Creature(type, position, 50, 10, 80f, 200f, 30f, patrolPoints)
            CreatureType.GHOUL -> Creature(type, position, 35, 15, 120f, 250f, 40f, patrolPoints)
        }
        creatures.add(creature)
    }

    fun update(delta: Float) {
        creatures.forEach { it.update(delta, playerController, combatSystem) }
        creatures.removeAll { it.aiState == AIState.DEAD }
    }
}