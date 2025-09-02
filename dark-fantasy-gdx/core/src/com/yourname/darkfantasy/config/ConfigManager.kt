package com.yourname.darkfantasy.config

import com.badlogic.gdx.Gdx
import com.badlogic.gdx.utils.JsonReader
import com.badlogic.gdx.utils.JsonValue

class ConfigManager(configPath: String) {
    private val settings: JsonValue

    init {
        val fileHandle = Gdx.files.internal(configPath)
        settings = if (fileHandle.exists()) {
            JsonReader().parse(fileHandle)
        } else {
            Gdx.app.error("ConfigManager", "Config file not found at $configPath")
            // Create an empty JsonValue or load defaults
            JsonValue(JsonValue.ValueType.`object`)
        }
    }

    fun getSetting(category: String, key: String): String? {
        val categoryValue = settings.get(category)
        return categoryValue?.getString(key)
    }
}