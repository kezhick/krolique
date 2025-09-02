package com.yourname.darkfantasy.audio

import com.badlogic.gdx.audio.Sound
import com.yourname.darkfantasy.assets.GameAssetManager

object AudioManager {

    fun playSound(soundName: String) {
        if (GameAssetManager.manager.isLoaded(soundName, Sound::class.java)) {
            val sound = GameAssetManager.get(soundName, Sound::class.java)
            sound.play()
        }
    }

    fun loopSound(soundName: String): Long {
        if (GameAssetManager.manager.isLoaded(soundName, Sound::class.java)) {
            val sound = GameAssetManager.get(soundName, Sound::class.java)
            return sound.loop()
        }
        return -1
    }

    fun stopSound(soundId: Long) {
        // TODO: Need a way to get the Sound object from the id
    }
}