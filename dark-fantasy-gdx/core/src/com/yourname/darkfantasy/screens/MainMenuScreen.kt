package com.yourname.darkfantasy.screens

import com.badlogic.gdx.Gdx
import com.badlogic.gdx.Screen
import com.badlogic.gdx.graphics.Color
import com.badlogic.gdx.graphics.GL20
import com.badlogic.gdx.scenes.scene2d.Actor
import com.badlogic.gdx.scenes.scene2d.Stage
import com.badlogic.gdx.scenes.scene2d.ui.Label
import com.badlogic.gdx.scenes.scene2d.ui.Skin
import com.badlogic.gdx.scenes.scene2d.ui.Table
import com.badlogic.gdx.scenes.scene2d.ui.TextButton
import com.badlogic.gdx.scenes.scene2d.utils.ChangeListener
import com.badlogic.gdx.utils.viewport.ScreenViewport
import com.yourname.darkfantasy.DarkFantasyGame
import com.yourname.darkfantasy.assets.GameAssetManager

class MainMenuScreen(private val game: DarkFantasyGame) : Screen {

    private val stage: Stage = Stage(ScreenViewport())
    private val skin: Skin
    private val font: com.badlogic.gdx.graphics.g2d.BitmapFont

    companion object {
        private const val CYRILLIC_CHARACTERS = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдеёжзийклмнопрстуфхцчшщъыьэюя"
    }

    init {
        Gdx.input.inputProcessor = stage

        val allChars = com.badlogic.gdx.graphics.g2d.freetype.FreeTypeFontGenerator.DEFAULT_CHARS + CYRILLIC_CHARACTERS
        font = GameAssetManager.generateFont(GameAssetManager.FONT, 28, allChars)
        
        skin = Skin()
        skin.add("default-font", font)

        val labelStyle = Label.LabelStyle(font, Color.GOLD)
        skin.add("default", labelStyle)

        val buttonStyle = TextButton.TextButtonStyle().apply {
            this.font = font
            this.fontColor = Color.WHITE
            this.overFontColor = Color.YELLOW
        }
        skin.add("default", buttonStyle)

        val table = Table()
        table.setFillParent(true)
        table.center()
        stage.addActor(table)

        val title = Label("Dark Fantasy", skin)
        table.add(title).padBottom(50f).row()

        val newGameButton = TextButton("Новая игра", skin)
        newGameButton.addListener(object : ChangeListener() {
            override fun changed(event: ChangeEvent?, actor: Actor?) {
                game.screen = GameScreen(game)
                dispose()
            }
        })
        table.add(newGameButton).padBottom(20f).row()
        
        val settingsButton = TextButton("Настройки", skin)
        settingsButton.addListener(object : ChangeListener() {
            override fun changed(event: ChangeEvent?, actor: Actor?) {
                // Логика будет добавлена позже
            }
        })
        table.add(settingsButton).padBottom(20f).row()

        val exitButton = TextButton("Выход", skin)
        exitButton.addListener(object : ChangeListener() {
            override fun changed(event: ChangeEvent?, actor: Actor?) {
                Gdx.app.exit()
            }
        })
        table.add(exitButton).row()
    }

    override fun show() {
        Gdx.input.inputProcessor = stage
    }

    override fun render(delta: Float) {
        Gdx.gl.glClearColor(0.1f, 0.1f, 0.15f, 1f)
        Gdx.gl.glClear(GL20.GL_COLOR_BUFFER_BIT)
        stage.act(delta)
        stage.draw()
    }

    override fun resize(width: Int, height: Int) {
        stage.viewport.update(width, height, true)
    }

    override fun pause() {}

    override fun resume() {}

    override fun hide() {}

    override fun dispose() {
        stage.dispose()
        skin.dispose()
        font.dispose()
    }
}