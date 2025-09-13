package com.yourname.darkfantasy.quests

abstract class QuestObjective {
    // Цель: убить определенное количество врагов
    data class KillObjective(val target: String, val count: Int) : QuestObjective()

    // Цель: собрать определенное количество предметов
    data class CollectObjective(val item: String, val count: Int) : QuestObjective()
}