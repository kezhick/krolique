package com.yourname.darkfantasy.quests

data class Quest(
    val id: String,
    val name: String,
    val description: String,
    val state: QuestState,
    val objectives: List<QuestObjective>
)