package com.yourname.darkfantasy.ui

import com.badlogic.gdx.scenes.scene2d.Stage
import com.badlogic.gdx.scenes.scene2d.ui.Label
import com.badlogic.gdx.scenes.scene2d.ui.List
import com.badlogic.gdx.scenes.scene2d.ui.Skin
import com.badlogic.gdx.scenes.scene2d.ui.Window
import com.yourname.darkfantasy.quests.QuestManager

class QuestJournalUI(private val skin: Skin) {

    val window: Window = Window("Quest Journal", skin)
    private val questList = List<String>(skin)

    init {
        window.add(questList).expand().fill()
        window.pack()
        window.isVisible = false
    }

    fun update(questManager: QuestManager) {
        val activeQuests = questManager.getActiveQuests()
        val questTitles = activeQuests.map { "${it.title}: ${it.description}" }.toTypedArray()
        questList.setItems(*questTitles)
        window.pack()
    }

    fun toggle() {
        window.isVisible = !window.isVisible
    }
}