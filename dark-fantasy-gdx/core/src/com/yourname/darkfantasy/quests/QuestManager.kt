package com.yourname.darkfantasy.quests

class QuestManager {
    private val quests = mutableMapOf<String, Quest>()

    fun startQuest(id: String) {
        val quest = quests[id]
        if (quest != null && quest.state == QuestState.NOT_STARTED) {
            quests[id] = quest.copy(state = QuestState.IN_PROGRESS)
        }
    }

    fun completeObjective(questId: String, objective: QuestObjective) {
        // Логика завершения цели квеста будет добавлена позже
    }

    fun getQuest(id: String): Quest? {
        return quests[id]
    }
}