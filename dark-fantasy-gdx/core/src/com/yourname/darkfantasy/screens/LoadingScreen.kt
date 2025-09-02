package com.yourname.darkfantasy.screens

import com.badlogic.gdx.Gdx
import com.badlogic.gdx.Screen
import com.badlogic.gdx.graphics.Color
import com.badlogic.gdx.graphics.GL20
import com.badlogic.gdx.graphics.Pixmap
import com.badlogic.gdx.graphics.Texture
import com.badlogic.gdx.graphics.g2d.BitmapFont
import com.badlogic.gdx.scenes.scene2d.Stage
import com.badlogic.gdx.scenes.scene2d.ui.*
import com.badlogic.gdx.scenes.scene2d.utils.TextureRegionDrawable
import com.badlogic.gdx.utils.viewport.ScreenViewport
import com.yourname.darkfantasy.DarkFantasyGame
import com.yourname.darkfantasy.assets.GameAssetManager

class LoadingScreen(private val game: DarkFantasyGame, private val assetManager: GameAssetManager) : Screen {

    private val stage: Stage = Stage(ScreenViewport())
    private val skin: Skin
    private val font: BitmapFont

    private val loadingLabel: Label
    private val progressBar: ProgressBar

    init {
        font = GameAssetManager.generateFont(GameAssetManager.FONT, 24, "Loading...")
        skin = Skin()
        skin.add("default-font", font)
        
        val labelStyle = Label.LabelStyle(font, Color.WHITE)
        skin.add("default", labelStyle)

        // --- Create ProgressBar Style ---
        val progressBarStyle = ProgressBar.ProgressBarStyle()
        val pixmap = Pixmap(100, 20, Pixmap.Format.RGBA8888)
        pixmap.setColor(Color.GOLD)
        pixmap.fill()
        progressBarStyle.knob = TextureRegionDrawable(Texture(pixmap))
        pixmap.dispose()
        
        progressBarStyle.background = skin.newDrawable("white", Color.DARK_GRAY)
        skin.add("default-horizontal", progressBarStyle)

        val table = Table()
        table.setFillParent(true)
        table.center()
        stage.addActor(table)

        loadingLabel = Label("Loading...", skin)
        table.add(loadingLabel).padBottom(20f).row()

        progressBar = ProgressBar(0f, 1f, 0.01f, false, skin)
        table.add(progressBar).width(400f).height(25f).row()
    }

    override fun show() {
        Gdx.input.inputProcessor = stage
    }

    override fun render(delta: Float) {
        Gdx.gl.glClearColor(0.1f, 0.1f, 0.15f, 1f)
        Gdx.gl.glClear(GL20.GL_COLOR_BUFFER_BIT)

        if (assetManager.update()) {
            game.screen = MainMenuScreen(game)
        }

        progressBar.value = assetManager.progress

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