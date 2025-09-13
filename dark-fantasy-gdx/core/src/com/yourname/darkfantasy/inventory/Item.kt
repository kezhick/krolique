package com.yourname.darkfantasy.inventory

import java.util.UUID

sealed class Item {
    abstract val id: String
    abstract val name: String
    abstract val description: String
}

data class Weapon(
    override val id: String = UUID.randomUUID().toString(),
    override val name: String,
    override val description: String,
    val damage: Int
) : Item()

data class Armor(
    override val id: String = UUID.randomUUID().toString(),
    override val name: String,
    override val description: String,
    val defense: Int
) : Item()

data class Potion(
    override val id: String = UUID.randomUUID().toString(),
    override val name: String,
    override val description: String,
    val effect: String
) : Item()

data class QuestItem(
    override val id: String = UUID.randomUUID().toString(),
    override val name: String,
    override val description: String
) : Item()