package com.yourname.darkfantasy

import com.badlogic.gdx.Game
import com.badlogic.gdx.Gdx
import com.badlogic.gdx.graphics.GL20
import com.yourname.darkfantasy.assets.GameAssetManager
import com.yourname.darkfantasy.config.ConfigManager
import com.yourname.darkfantasy.graphics.ShaderManager
import com.yourname.darkfantasy.quests.QuestManager
import com.yourname.darkfantasy.screens.LoadingScreen

/**
 * Главный класс игры, наследующий com.badlogic.gdx.Game.
 * Управляет экранами и жизненным циклом приложения.
 */
class DarkFantasyGame : Game() {

    lateinit var assetManager: GameAssetManager
    lateinit var configManager: ConfigManager
    lateinit var shaderManager: ShaderManager
    lateinit var questManager: QuestManager

    override fun create() {
        Gdx.app.log("DarkFantasyGame", "Game instance created.")

        assetManager = GameAssetManager()
        configManager = ConfigManager("config/controls.json")
        shaderManager = ShaderManager()
        questManager = QuestManager()

        assetManager.loadAll()
        shaderManager.loadShader("default", "shaders/default.vert", "shaders/default.frag")
        shaderManager.loadShader("phong", "shaders/phong.vert", "shaders/phong.frag")

        setScreen(LoadingScreen(this, assetManager))
    }

    override fun render() {
        // Очистка экрана. LibGDX требует этого в каждом кадре.
        Gdx.gl.glClearColor(0.02f, 0.02f, 0.05f, 1f) // Очень темный синий, как в оригинале
        Gdx.gl.glClear(GL20.GL_COLOR_BUFFER_BIT)

        // Вызов рендера текущего активного экрана (если он установлен)
        super.render()
    }

    override fun dispose() {
        // Освобождение ресурсов текущего экрана и других общих ресурсов
        super.dispose()
        screen?.dispose()
        assetManager.dispose()
        shaderManager.dispose()
        Gdx.app.log("DarkFantasyGame", "Game instance disposed.")
    }
}