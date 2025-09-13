package com.yourname.darkfantasy.player

import com.badlogic.gdx.Gdx
import com.badlogic.gdx.Input
import com.badlogic.gdx.InputAdapter
import com.badlogic.gdx.math.Vector2
import com.yourname.darkfantasy.assets.GameAssetManager
import com.yourname.darkfantasy.audio.AudioManager
import com.yourname.darkfantasy.combat.CombatSystem
import com.yourname.darkfantasy.config.ConfigManager
import com.yourname.darkfantasy.inventory.InventorySystem
import com.yourname.darkfantasy.skills.SkillSystem
import com.yourname.darkfantasy.ui.GameHUD

class PlayerController(
    private val configManager: ConfigManager,
    private val combatSystem: CombatSystem,
    private val gameHud: GameHUD
) : InputAdapter() {

    val inventory = InventorySystem()
    val skillSystem = SkillSystem()
     var health = 100
    var mana = 100
    val position = Vector2(0f, 0f)
    private val velocity = Vector2(0f, 0f)
    private val movementSpeed = 150.0f
    private val sprintMultiplier = 1.5f
    private var footstepTimer = 0f
    private val footstepCooldown = 0.4f
 
     // Ключи управления
    private val forwardKey: Int
    private val backwardKey: Int
    private val leftKey: Int
    private val rightKey: Int
    private val sprintKey: Int
    private val attackKey: Int
    private val inventoryKey: Int
    private val questKey: Int
    private val skillTreeKey: Int

    init {
        // Загрузка клавиш из конфига
        forwardKey = Input.Keys.valueOf(configManager.getSetting("movement", "forward", "W"))
        backwardKey = Input.Keys.valueOf(configManager.getSetting("movement", "backward", "S"))
        leftKey = Input.Keys.valueOf(configManager.getSetting("movement", "left", "A"))
        rightKey = Input.Keys.valueOf(configManager.getSetting("movement", "right", "D"))
        sprintKey = Input.Keys.valueOf(configManager.getSetting("movement", "sprint", "SHIFT_LEFT"))
        attackKey = Input.Keys.valueOf(configManager.getSetting("actions", "primary_action", "MOUSE_LEFT"))
        inventoryKey = Input.Keys.valueOf(configManager.getSetting("actions", "inventory", "I"))
        questKey = Input.Keys.valueOf(configManager.getSetting("actions", "quest_journal", "J"))
        skillTreeKey = Input.Keys.valueOf(configManager.getSetting("actions", "skill_tree", "K"))
    }

    fun setPosition(x: Float, y: Float) {
        position.set(x, y)
    }

    fun getPosition(): Vector2 = position

    fun takeDamage(damage: Int) {
        health = (health - damage).coerceAtLeast(0)
        AudioManager.playSound(GameAssetManager.SFX_PLAYER_HURT)
    }
 
     fun update(delta: Float, creatures: List<com.yourname.darkfantasy.creatures.Creature>) {
        handleInput(delta, creatures)
        position.add(velocity.x * delta, velocity.y * delta)

        if (velocity.len2() > 0) {
            footstepTimer -= delta
            if (footstepTimer <= 0) {
                AudioManager.playSound(GameAssetManager.SFX_PLAYER_FOOTSTEP)
                footstepTimer = footstepCooldown
            }
        }
    }

    private fun handleInput(delta: Float, creatures: List<com.yourname.darkfantasy.creatures.Creature>) {
        velocity.set(0f, 0f)
        var currentSpeed = movementSpeed

        if (Gdx.input.isKeyPressed(sprintKey)) {
            currentSpeed *= sprintMultiplier
        }

        if (Gdx.input.isKeyPressed(forwardKey)) {
            velocity.y = currentSpeed
        }
        if (Gdx.input.isKeyPressed(backwardKey)) {
            velocity.y = -currentSpeed
        }
        if (Gdx.input.isKeyPressed(leftKey)) {
            velocity.x = -currentSpeed
        }
        if (Gdx.input.isKeyPressed(rightKey)) {
            velocity.x = currentSpeed
        }

        if (Gdx.input.isKeyJustPressed(attackKey)) {
            combatSystem.handlePlayerAttack(this, creatures)
        }

        if (Gdx.input.isKeyJustPressed(inventoryKey)) {
            gameHud.toggleInventory()
        }

        if (Gdx.input.isKeyJustPressed(questKey)) {
            gameHud.toggleQuestJournal()
        }

        if (Gdx.input.isKeyJustPressed(skillTreeKey)) {
            gameHud.toggleSkillTree()
        }
    }
}