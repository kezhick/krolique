package com.yourname.darkfantasy.skills

data class Skill(
    val id: String,
    val name: String,
    val description: String,
    val type: SkillType,
    val level: Int = 1
)