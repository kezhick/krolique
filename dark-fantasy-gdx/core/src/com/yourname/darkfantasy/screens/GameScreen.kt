package com.yourname.darkfantasy.screens

import com.badlogic.gdx.Gdx
import com.badlogic.gdx.Screen
import com.badlogic.gdx.graphics.GL20
import com.badlogic.gdx.graphics.OrthographicCamera
import com.badlogic.gdx.utils.viewport.FitViewport
import com.yourname.darkfantasy.DarkFantasyGame
import com.yourname.darkfantasy.combat.CombatSystem
import com.yourname.darkfantasy.creatures.CreatureManager
import com.yourname.darkfantasy.player.PlayerController
import com.yourname.darkfantasy.ui.GameHUD

class GameScreen(private val game: DarkFantasyGame) : Screen {

    private val camera = OrthographicCamera()
    private val viewport = FitViewport(800f, 600f, camera)
    private val hud = GameHUD()

    // Игровые системы
    private lateinit var playerController: PlayerController
    private lateinit var creatureManager: CreatureManager
    private lateinit var combatSystem: CombatSystem

    init {
        camera.setToOrtho(false, 800f, 600f)
    }

    override fun show() {
        // Инициализация игровых систем
        combatSystem = CombatSystem()
        playerController = PlayerController(game.configManager, combatSystem, hud)
        creatureManager = CreatureManager(playerController, combatSystem)
        Gdx.input.inputProcessor = playerController

        // Здесь будет логика загрузки уровня, спавна игрока и врагов
    }

    override fun render(delta: Float) {
        // Обновление
        playerController.update(delta, creatureManager.creatures)
        creatureManager.update(delta)
        combatSystem.update(delta)
        hud.updateHealth(playerController.health, 100) // maxHealth is not in controller
        hud.updateMana(playerController.mana, 100) // maxMana is not in controller
        hud.updateInventory(playerController.inventory)
        hud.updateQuests(game.questManager)

        // Отрисовка
        Gdx.gl.glClearColor(0.1f, 0.1f, 0.1f, 1f)
        Gdx.gl.glClear(GL20.GL_COLOR_BUFFER_BIT)

        game.batch.projectionMatrix = camera.combined
        game.batch.begin()
        // Здесь будет отрисовка игрового мира (уровень, игрок, враги)
        game.batch.end()

        // Отрисовка HUD
        hud.render(delta)
    }

    override fun resize(width: Int, height: Int) {
        viewport.update(width, height)
        hud.resize(width, height)
    }

    override fun pause() {}

    override fun resume() {}

    override fun hide() {}

    override fun dispose() {
        hud.dispose()
    }
}