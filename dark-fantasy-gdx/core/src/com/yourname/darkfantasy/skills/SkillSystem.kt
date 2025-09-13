package com.yourname.darkfantasy.skills

class SkillSystem {
    private val learnedSkills = mutableMapOf<String, Skill>()

    fun learnSkill(skill: Skill) {
        if (!learnedSkills.containsKey(skill.id)) {
            learnedSkills[skill.id] = skill
        }
    }

    fun getSkillLevel(skillId: String): Int {
        return learnedSkills[skillId]?.level ?: 0
    }

    fun getLearnedSkills(): Collection<Skill> {
        return learnedSkills.values
    }
}