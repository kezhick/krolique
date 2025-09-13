package com.yourname.darkfantasy.ui

import com.badlogic.gdx.scenes.scene2d.Stage
import com.badlogic.gdx.scenes.scene2d.ui.Label
import com.badlogic.gdx.scenes.scene2d.ui.Skin
import com.badlogic.gdx.scenes.scene2d.ui.Table
import com.badlogic.gdx.scenes.scene2d.ui.Window
import com.yourname.darkfantasy.inventory.InventorySystem

class InventoryUI(private val stage: Stage, private val skin: Skin) {

    private val inventoryWindow: Window = Window("Inventory", skin)
    private val inventoryTable: Table = Table(skin)

    init {
        inventoryWindow.add(inventoryTable).pad(5f)
        inventoryWindow.pack()
        inventoryWindow.setPosition(stage.width / 2 - inventoryWindow.width / 2, stage.height / 2 - inventoryWindow.height / 2)
    }

    fun update(inventory: InventorySystem) {
        inventoryTable.clear()
        for (item in inventory.getItems()) {
            inventoryTable.add(Label(item.name, skin))
            inventoryTable.row()
        }
    }

    fun show() {
        stage.addActor(inventoryWindow)
    }

    fun hide() {
        inventoryWindow.remove()
    }

    fun toggle() {
        if (inventoryWindow.hasParent()) {
            hide()
        } else {
            show()
        }
    }
}