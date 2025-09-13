package com.yourname.darkfantasy.ui

import com.badlogic.gdx.scenes.scene2d.Stage
import com.badlogic.gdx.scenes.scene2d.ui.Skin
import com.badlogic.gdx.scenes.scene2d.ui.Window
import com.badlogic.gdx.scenes.scene2d.ui.Table
import com.yourname.darkfantasy.skills.Skill
import com.yourname.darkfantasy.skills.SkillSystem

class SkillTreeUI(private val stage: Stage, private val skin: Skin) {
    private val window: Window = Window("Skills", skin)
    private val skillTable: Table = Table(skin)

    init {
        window.add(skillTable).expand().fill()
        window.pack()
        window.isVisible = false
        stage.addActor(window)
    }

    fun update(skillSystem: SkillSystem) {
        skillTable.clear()
        for (skill in skillSystem.getLearnedSkills()) {
            skillTable.add(skill.name).row()
        }
    }

    fun toggle() {
        window.isVisible = !window.isVisible
    }
}