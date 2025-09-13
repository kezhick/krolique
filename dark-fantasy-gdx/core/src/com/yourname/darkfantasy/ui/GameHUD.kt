package com.yourname.darkfantasy.ui

import com.badlogic.gdx.graphics.Color
import com.badlogic.gdx.graphics.Pixmap
import com.badlogic.gdx.graphics.Texture
import com.badlogic.gdx.graphics.g2d.BitmapFont
import com.badlogic.gdx.scenes.scene2d.Stage
import com.badlogic.gdx.scenes.scene2d.ui.*
import com.badlogic.gdx.scenes.scene2d.utils.TextureRegionDrawable
import com.badlogic.gdx.utils.Disposable
import com.badlogic.gdx.utils.viewport.ScreenViewport
import com.yourname.darkfantasy.assets.GameAssetManager
import com.yourname.darkfantasy.inventory.InventorySystem
import com.yourname.darkfantasy.quests.QuestManager
import com.yourname.darkfantasy.skills.SkillSystem

class GameHUD : Disposable {

    val stage: Stage = Stage(ScreenViewport())
    private val skin: Skin
    private val font: BitmapFont
    private val inventoryUI: InventoryUI
    private val questJournalUI: QuestJournalUI
    private val skillTreeUI: SkillTreeUI

    private val healthBar: ProgressBar
    private val manaBar: ProgressBar
    private val healthLabel: Label
    private val manaLabel: Label
    private val weaponLabel: Label

    init {
        font = GameAssetManager.generateFont(GameAssetManager.FONT, 18, "HP: /0123456789ManaWepon:")
        skin = Skin()
        skin.add("default-font", font)
        
        val labelStyle = Label.LabelStyle(font, Color.WHITE)
        skin.add("default", labelStyle)
        
        // --- Create ProgressBar Style ---
        val progressBarStyle = ProgressBar.ProgressBarStyle()
        skin.add("default-horizontal", progressBarStyle)

        val healthPixmap = Pixmap(100, 20, Pixmap.Format.RGBA8888)
        healthPixmap.setColor(Color.RED)
        healthPixmap.fill()
        progressBarStyle.knob = TextureRegionDrawable(Texture(healthPixmap))
        healthPixmap.dispose()

        val manaPixmap = Pixmap(100, 20, Pixmap.Format.RGBA8888)
        manaPixmap.setColor(Color.BLUE)
        manaPixmap.fill()
        val manaKnob = TextureRegionDrawable(Texture(manaPixmap))
        manaPixmap.dispose()

        val healthBarStyle = ProgressBar.ProgressBarStyle(skin.newDrawable("white", Color.DARK_GRAY), healthPixmap)
        val manaBarStyle = ProgressBar.ProgressBarStyle(skin.newDrawable("white", Color.DARK_GRAY), manaKnob)
        
        healthBar = ProgressBar(0f, 100f, 1f, false, healthBarStyle)
        manaBar = ProgressBar(0f, 100f, 1f, false, manaBarStyle)
        
        val table = Table()
        table.setFillParent(true)
        table.top().left()
        table.pad(15f)

        healthLabel = Label("Health", skin)
        manaLabel = Label("Mana", skin)
        weaponLabel = Label("Weapon: None", skin)

        table.add(healthLabel).left()
        table.add(healthBar).width(200f).height(20f).padLeft(10f).row()
        table.add(manaLabel).left().padTop(10f)
        table.add(manaBar).width(200f).height(20f).padLeft(10f).padTop(10f).row()
        table.add(weaponLabel).left().padTop(20f).colspan(2).row()

        stage.addActor(table)

        inventoryUI = InventoryUI(stage, skin)
        questJournalUI = QuestJournalUI(skin)
        stage.addActor(questJournalUI.window)

        skillTreeUI = SkillTreeUI(stage, skin)
    }

    fun updateInventory(inventorySystem: InventorySystem) {
        inventoryUI.update(inventorySystem)
    }

    fun toggleInventory() {
        inventoryUI.toggle()
    }

    fun updateQuests(questManager: QuestManager) {
        questJournalUI.update(questManager)
    }

    fun toggleQuestJournal() {
        questJournalUI.toggle()
    }

    fun updateSkills(skillSystem: SkillSystem) {
        skillTreeUI.update(skillSystem)
    }

    fun toggleSkillTree() {
        skillTreeUI.toggle()
    }

    fun updateHealth(current: Int, max: Int) {
        healthBar.value = current.toFloat()
        healthBar.setRange(0f, max.toFloat())
    }

    fun updateMana(current: Int, max: Int) {
        manaBar.value = current.toFloat()
        manaBar.setRange(0f, max.toFloat())
    }

    fun updateWeapon(weaponName: String) {
        weaponLabel.setText("Weapon: $weaponName")
    }

    fun render(delta: Float) {
        stage.act(delta)
        stage.draw()
    }

    fun resize(width: Int, height: Int) {
        stage.viewport.update(width, height, true)
    }

    override fun dispose() {
        stage.dispose()
        skin.dispose()
        font.dispose()
    }
}