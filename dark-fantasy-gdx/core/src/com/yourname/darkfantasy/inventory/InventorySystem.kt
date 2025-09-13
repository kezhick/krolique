package com.yourname.darkfantasy.inventory

class InventorySystem {
    private val items = mutableListOf<Item>()

    fun addItem(item: Item) {
        items.add(item)
    }

    fun removeItem(item: Item) {
        items.remove(item)
    }

    fun getItems(): List<Item> {
        return items.toList()
    }
}