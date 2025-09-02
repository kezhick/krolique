package com.yourname.darkfantasy.combat

import com.yourname.darkfantasy.assets.GameAssetManager
import com.yourname.darkfantasy.audio.AudioManager
import com.yourname.darkfantasy.creatures.Creature
import com.yourname.darkfantasy.player.PlayerController

class CombatSystem {
    private val playerAttackCooldown = 0.5f
    private var currentPlayerAttackTimer = 0f

    private val creatureAttackCooldowns = mutableMapOf<Creature, Float>()

    fun handlePlayerAttack(player: PlayerController, creatures: List<Creature>) {
        if (currentPlayerAttackTimer <= 0) {
            AudioManager.playSound(GameAssetManager.SFX_ATTACK_1)
            val playerPosition = player.getPosition()
            val attackRange = 50f // Дальность атаки игрока
            val playerDamage = 25

            creatures.filter { it.position.dst(playerPosition) < attackRange }
                .minByOrNull { it.position.dst(playerPosition) }
                ?.let { target ->
                    println("Player attacks ${target.type} for $playerDamage damage.")
                    target.takeDamage(playerDamage)
                    AudioManager.playSound(GameAssetManager.SFX_HIT_1)
                    currentPlayerAttackTimer = playerAttackCooldown
                }
        }
    }

    fun handleCreatureAttack(creature: Creature, player: PlayerController) {
        val creatureAttackCooldown = 2.0f
        if (creatureAttackCooldowns.getOrDefault(creature, 0f) <= 0) {
            AudioManager.playSound(GameAssetManager.SFX_ATTACK_2)
            println("${creature.type} attacks player for ${creature.damage} damage.")
            player.takeDamage(creature.damage)
            creatureAttackCooldowns[creature] = creatureAttackCooldown
        }
    }

    fun update(delta: Float) {
        if (currentPlayerAttackTimer > 0) {
            currentPlayerAttackTimer -= delta
        }

        val completedCooldowns = mutableListOf<Creature>()
        creatureAttackCooldowns.forEach { (creature, timer) ->
            val newTime = timer - delta
            if (newTime <= 0) {
                completedCooldowns.add(creature)
            } else {
                creatureAttackCooldowns[creature] = newTime
            }
        }
        completedCooldowns.forEach { creatureAttackCooldowns.remove(it) }
    }
}