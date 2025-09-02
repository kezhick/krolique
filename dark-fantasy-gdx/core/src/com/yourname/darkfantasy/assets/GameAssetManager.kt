package com.yourname.darkfantasy.assets

import com.badlogic.gdx.assets.AssetManager
import com.badlogic.gdx.audio.Music
import com.badlogic.gdx.audio.Sound
import com.badlogic.gdx.graphics.Texture
import com.badlogic.gdx.graphics.g2d.BitmapFont
import com.badlogic.gdx.graphics.g2d.TextureAtlas
import com.badlogic.gdx.graphics.g2d.freetype.FreeTypeFontGenerator
import com.badlogic.gdx.utils.Disposable

object GameAssetManager : Disposable {

    private val manager = AssetManager()

    // Fonts
    const val FONT_ATARI = "fonts/atari.ttf"

    // Music
    const val MUSIC_ADVENTURE = "8BIT CanariPack TopDown/MUSIC/1BITTopDownMusics - Track 01 (1BIT Adventure).wav"

    // Sounds
    const val SOUND_DUNGEON_AMBIENCE = "sounds/ambient/dungeon.wav"
    const val SOUND_EERIE_AMBIENCE = "sounds/ambient/eerie.wav"
    const val SOUND_MAGIC_EXPLODE = "sounds/magic/explode-6.wav"
    const val SFX_ATTACK_1 = "8BIT CanariPack TopDown/SFX/Attack01.wav"
    const val SFX_ATTACK_2 = "8BIT CanariPack TopDown/SFX/Attack02.wav"
    const val SFX_ATTACK_3 = "8BIT CanariPack TopDown/SFX/Attack03.wav"
    const val SFX_DEATH_1 = "8BIT CanariPack TopDown/SFX/Death01.wav"
    const val SFX_DEATH_2 = "8BIT CanariPack TopDown/SFX/Death02.wav"
    const val SFX_COIN_1 = "8bit-SFX-Library/Collect/coin-1.wav"
    const val SFX_COIN_2 = "8bit-SFX-Library/Collect/coin-2.wav"
    const val SFX_HIT_1 = "8bit-SFX-Library/Collide/hit-1.wav"
    const val SFX_PLAYER_JUMP_1 = "8bit-SFX-Library/Player/jump-1.wav"
    const val SFX_PLAYER_HURT = "8bit-SFX-Library/Collide/bonk-1.wav"
    const val SFX_PLAYER_FOOTSTEP = "8bit-SFX-Library/Player/footstep.wav"
 
     // Textures & Sprites
    const val TEXTURE_TILESET = "8BIT CanariPack TopDown/TILESET/PixelPackTOPDOWN8BIT.png"
    const val SPRITE_ADVENTURER_IDLE = "8BIT CanariPack TopDown/SPRITES/HEROS/spritesheets/HEROS8bit_Adventurer Idle D.png"
    const val SPRITE_SKELETON_IDLE = "8BIT CanariPack TopDown/SPRITES/ENEMIES/spritesheets/ENEMIES8bit_Blob Idle.png" // Placeholder, assuming blob is skeleton

    fun load() {
        // Music
        manager.load(MUSIC_ADVENTURE, Music::class.java)

        // Sounds
        manager.load(SOUND_DUNGEON_AMBIENCE, Sound::class.java)
        manager.load(SOUND_EERIE_AMBIENCE, Sound::class.java)
        manager.load(SOUND_MAGIC_EXPLODE, Sound::class.java)
        manager.load(SFX_ATTACK_1, Sound::class.java)
        manager.load(SFX_ATTACK_2, Sound::class.java)
        manager.load(SFX_ATTACK_3, Sound::class.java)
        manager.load(SFX_DEATH_1, Sound::class.java)
        manager.load(SFX_DEATH_2, Sound::class.java)
        manager.load(SFX_COIN_1, Sound::class.java)
        manager.load(SFX_COIN_2, Sound::class.java)
        manager.load(SFX_HIT_1, Sound::class.java)
        manager.load(SFX_PLAYER_JUMP_1, Sound::class.java)
        manager.load(SFX_PLAYER_HURT, Sound::class.java)
        manager.load(SFX_PLAYER_FOOTSTEP, Sound::class.java)
 
         // Textures
        manager.load(TEXTURE_TILESET, Texture::class.java)
        manager.load(SPRITE_ADVENTURER_IDLE, Texture::class.java)
        manager.load(SPRITE_SKELETON_IDLE, Texture::class.java)
    }

    fun createSolidColorTexture(name: String, color: com.badlogic.gdx.graphics.Color, width: Int, height: Int): Texture {
        val pixmap = com.badlogic.gdx.graphics.Pixmap(width, height, com.badlogic.gdx.graphics.Pixmap.Format.RGBA8888)
        pixmap.setColor(color)
        pixmap.fill()
        val texture = Texture(pixmap)
        pixmap.dispose()
        return texture
    }

    fun createStoneTexture(name: String, baseColor: com.badlogic.gdx.graphics.Color, width: Int, height: Int): Texture {
        val pixmap = com.badlogic.gdx.graphics.Pixmap(width, height, com.badlogic.gdx.graphics.Pixmap.Format.RGBA8888)
        for (y in 0 until height) {
            for (x in 0 until width) {
                val noise = ((((x * 31 + y * 17) % 256) / 256.0f) - 0.5f) * 0.2f
                val r = (baseColor.r + noise).coerceIn(0f, 1f)
                val g = (baseColor.g + noise).coerceIn(0f, 1f)
                val b = (baseColor.b + noise).coerceIn(0f, 1f)
                var finalR = r
                var finalG = g
                var finalB = b
                if ((x + y) % 23 < 3) {
                    finalR *= 0.8f
                    finalG *= 0.8f
                    finalB *= 0.8f
                }
                pixmap.setColor(finalR, finalG, finalB, baseColor.a)
                pixmap.drawPixel(x, y)
            }
        }
        val texture = Texture(pixmap)
        pixmap.dispose()
        return texture
    }

    fun createFloorTexture(name: String, baseColor: com.badlogic.gdx.graphics.Color, width: Int, height: Int, tileSize: Int): Texture {
        val pixmap = com.badlogic.gdx.graphics.Pixmap(width, height, com.badlogic.gdx.graphics.Pixmap.Format.RGBA8888)
        for (y in 0 until height) {
            for (x in 0 until width) {
                val inTile = ((x % tileSize) > 2) && ((y % tileSize) > 2)
                var r: Float
                var g: Float
                var b: Float
                if (inTile) {
                    r = baseColor.r * 1.1f
                    g = baseColor.g * 1.1f
                    b = baseColor.b * 1.1f
                } else {
                    r = baseColor.r * 0.7f
                    g = baseColor.g * 0.7f
                    b = baseColor.b * 0.7f
                }
                val noise = ((((x * 7 + y * 13) % 256) / 256.0f) - 0.5f) * 0.1f
                r = (r + noise).coerceIn(0f, 1f)
                g = (g + noise).coerceIn(0f, 1f)
                b = (b + noise).coerceIn(0f, 1f)
                pixmap.setColor(r, g, b, baseColor.a)
                pixmap.drawPixel(x, y)
            }
        }
        val texture = Texture(pixmap)
        pixmap.dispose()
        return texture
    }
    
    fun createWoodTexture(name: String, baseColor: com.badlogic.gdx.graphics.Color, width: Int, height: Int): Texture {
        val pixmap = com.badlogic.gdx.graphics.Pixmap(width, height, com.badlogic.gdx.graphics.Pixmap.Format.RGBA8888)
        for (y in 0 until height) {
            for (x in 0 until width) {
                val grain1 = kotlin.math.sin(y * 0.1f) * 0.1f
                val grain2 = kotlin.math.sin(y * 0.05f + x * 0.02f) * 0.05f
                var r = (baseColor.r + grain1 + grain2).coerceIn(0f, 1f)
                var g = (baseColor.g + grain1 + grain2).coerceIn(0f, 1f)
                var b = (baseColor.b + grain1 + grain2).coerceIn(0f, 1f)
                if ((x * y) % 1543 < 50) {
                    r *= 0.9f
                    g *= 0.8f
                    b *= 0.7f
                }
                pixmap.setColor(r, g, b, baseColor.a)
                pixmap.drawPixel(x, y)
            }
        }
        val texture = Texture(pixmap)
        pixmap.dispose()
        return texture
    }

    fun createMetalTexture(name: String, baseColor: com.badlogic.gdx.graphics.Color, width: Int, height: Int): Texture {
        val pixmap = com.badlogic.gdx.graphics.Pixmap(width, height, com.badlogic.gdx.graphics.Pixmap.Format.RGBA8888)
        for (y in 0 until height) {
            for (x in 0 until width) {
                val highlight = kotlin.math.sin(x * 0.2f) * kotlin.math.cos(y * 0.2f) * 0.2f
                var r = (baseColor.r + highlight).coerceIn(0f, 1f)
                var g = (baseColor.g + highlight).coerceIn(0f, 1f)
                var b = (baseColor.b + highlight).coerceIn(0f, 1f)
                if ((x * 7 + y * 11) % 127 < 10) {
                    r *= 0.8f
                    g *= 0.6f
                    b *= 0.5f
                }
                pixmap.setColor(r, g, b, baseColor.a)
                pixmap.drawPixel(x, y)
            }
        }
        val texture = Texture(pixmap)
        pixmap.dispose()
        return texture
    }

    fun createCrystalTexture(name: String, baseColor: com.badlogic.gdx.graphics.Color, width: Int, height: Int): Texture {
        val pixmap = com.badlogic.gdx.graphics.Pixmap(width, height, com.badlogic.gdx.graphics.Pixmap.Format.RGBA8888)
        for (y in 0 until height) {
            for (x in 0 until width) {
                val facet = kotlin.math.abs(kotlin.math.sin(x * 0.1f) * kotlin.math.sin(y * 0.1f)) * 0.3f
                var r = (baseColor.r + facet).coerceIn(0f, 1f)
                var g = (baseColor.g + facet).coerceIn(0f, 1f)
                var b = (baseColor.b + facet).coerceIn(0f, 1f)
                if ((x * y) % 89 < 5) {
                    r = (r * 1.5f).coerceIn(0f, 1f)
                    g = (g * 1.5f).coerceIn(0f, 1f)
                    b = (b * 1.5f).coerceIn(0f, 1f)
                }
                pixmap.setColor(r, g, b, baseColor.a)
                pixmap.drawPixel(x, y)
            }
        }
        val texture = Texture(pixmap)
        pixmap.dispose()
        return texture
    }

    fun createBoneTexture(name: String, baseColor: com.badlogic.gdx.graphics.Color, width: Int, height: Int): Texture {
        val pixmap = com.badlogic.gdx.graphics.Pixmap(width, height, com.badlogic.gdx.graphics.Pixmap.Format.RGBA8888)
        for (y in 0 until height) {
            for (x in 0 until width) {
                val pore = kotlin.math.sin(x * 0.3f) * kotlin.math.cos(y * 0.3f) * 0.1f
                var r = (baseColor.r + pore).coerceIn(0f, 1f)
                var g = (baseColor.g + pore).coerceIn(0f, 1f)
                var b = (baseColor.b + pore).coerceIn(0f, 1f)
                if ((x * 13 + y * 17) % 97 < 8) {
                    r *= 0.9f
                    g *= 0.9f
                    b *= 0.9f
                }
                pixmap.setColor(r, g, b, baseColor.a)
                pixmap.drawPixel(x, y)
            }
        }
        val texture = Texture(pixmap)
        pixmap.dispose()
        return texture
    }

    fun createFleshTexture(name: String, baseColor: com.badlogic.gdx.graphics.Color, width: Int, height: Int): Texture {
        val pixmap = com.badlogic.gdx.graphics.Pixmap(width, height, com.badlogic.gdx.graphics.Pixmap.Format.RGBA8888)
        for (y in 0 until height) {
            for (x in 0 until width) {
                val decay = ((((x * 23 + y * 29) % 256) / 256.0f) - 0.5f) * 0.2f
                var r = (baseColor.r + decay).coerceIn(0f, 1f)
                var g = (baseColor.g + decay).coerceIn(0f, 1f)
                var b = (baseColor.b + decay).coerceIn(0f, 1f)
                if ((x * y) % 337 < 20) {
                    r *= 0.7f
                    g *= 0.8f
                    b *= 0.6f
                }
                pixmap.setColor(r, g, b, baseColor.a)
                pixmap.drawPixel(x, y)
            }
        }
        val texture = Texture(pixmap)
        pixmap.dispose()
        return texture
    }

    fun createShadowTexture(name: String, baseColor: com.badlogic.gdx.graphics.Color, width: Int, height: Int): Texture {
        val pixmap = com.badlogic.gdx.graphics.Pixmap(width, height, com.badlogic.gdx.graphics.Pixmap.Format.RGBA8888)
        val centerX = width / 2.0f
        val centerY = height / 2.0f
        for (y in 0 until height) {
            for (x in 0 until width) {
                val distanceFromCenter = kotlin.math.sqrt((x - centerX) * (x - centerX) + (y - centerY) * (y - centerY))
                var alpha = (1.0f - distanceFromCenter / centerX).coerceIn(0f, 1f)
                val noise = ((((x * 19 + y * 31) % 256) / 256.0f) - 0.5f) * 0.1f
                alpha = (alpha + noise).coerceIn(0f, 1f)
                pixmap.setColor(baseColor.r, baseColor.g, baseColor.b, alpha)
                pixmap.drawPixel(x, y)
            }
        }
        val texture = Texture(pixmap)
        pixmap.dispose()
        return texture
    }

    fun createStoneNormalMap(name: String, width: Int, height: Int): Texture {
        val pixmap = com.badlogic.gdx.graphics.Pixmap(width, height, com.badlogic.gdx.graphics.Pixmap.Format.RGBA8888)
        for (y in 0 until height) {
            for (x in 0 until width) {
                val bump1 = kotlin.math.sin(x * 0.1f) * kotlin.math.cos(y * 0.1f) * 0.2f
                val bump2 = kotlin.math.sin(x * 0.05f + y * 0.07f) * 0.15f
                val nx = (0.5f + bump1 + bump2).coerceIn(0f, 1f)
                val ny = (0.5f + bump1 - bump2).coerceIn(0f, 1f)
                val nz = (0.8f + kotlin.math.abs(bump1) * 0.2f).coerceIn(0f, 1f)
                pixmap.setColor(nx, ny, nz, 1.0f)
                pixmap.drawPixel(x, y)
            }
        }
        val texture = Texture(pixmap)
        pixmap.dispose()
        return texture
    }
    
    fun createWoodNormalMap(name: String, width: Int, height: Int): Texture {
        val pixmap = com.badlogic.gdx.graphics.Pixmap(width, height, com.badlogic.gdx.graphics.Pixmap.Format.RGBA8888)
        for (y in 0 until height) {
            for (x in 0 until width) {
                val grain1 = kotlin.math.sin(y * 0.05f) * 0.3f
                val grain2 = kotlin.math.sin(y * 0.1f + x * 0.02f) * 0.2f
                val knotX = (x - width / 2.0f) / (width / 2.0f)
                val knotY = (y - height / 2.0f) / (height / 2.0f)
                val knotDist = kotlin.math.sqrt(knotX * knotX + knotY * knotY)
                var knot = 0f
                if (knotDist < 0.3f) {
                    knot = (0.3f - knotDist) * 2.0f
                }
                val nx = (0.5f + grain1 + grain2 + knot * 0.5f).coerceIn(0f, 1f)
                val ny = (0.5f + grain1 - grain2).coerceIn(0f, 1f)
                val nz = (0.7f + kotlin.math.abs(grain1) * 0.3f + knot * 0.3f).coerceIn(0f, 1f)
                pixmap.setColor(nx, ny, nz, 1.0f)
                pixmap.drawPixel(x, y)
            }
        }
        val texture = Texture(pixmap)
        pixmap.dispose()
        return texture
    }

    fun createMetalNormalMap(name: String, width: Int, height: Int): Texture {
        val pixmap = com.badlogic.gdx.graphics.Pixmap(width, height, com.badlogic.gdx.graphics.Pixmap.Format.RGBA8888)
        for (y in 0 until height) {
            for (x in 0 until width) {
                val scratch1 = kotlin.math.sin(x * 0.2f) * kotlin.math.cos(y * 0.2f) * 0.1f
                val scratch2 = kotlin.math.sin(x * 0.15f + y * 0.25f) * 0.08f
                var dent = 0f
                if ((x * y) % 487 < 20) {
                    dent = 0.2f
                }
                val nx = (0.5f + scratch1 + scratch2 + dent).coerceIn(0f, 1f)
                val ny = (0.5f + scratch1 - scratch2).coerceIn(0f, 1f)
                val nz = (0.9f + kotlin.math.abs(scratch1) * 0.1f - dent * 0.5f).coerceIn(0f, 1f)
                pixmap.setColor(nx, ny, nz, 1.0f)
                pixmap.drawPixel(x, y)
            }
        }
        val texture = Texture(pixmap)
        pixmap.dispose()
        return texture
    }

    fun generateFont(fontPath: String, size: Int, characters: String): BitmapFont {
        val generator = FreeTypeFontGenerator(com.badlogic.gdx.Gdx.files.internal(fontPath))
        val parameter = FreeTypeFontGenerator.FreeTypeFontParameter().apply {
            this.size = size
            this.characters = characters
            this.color = com.badlogic.gdx.graphics.Color.WHITE
            this.borderWidth = 1f
            this.borderColor = com.badlogic.gdx.graphics.Color.BLACK
        }
        val font = generator.generateFont(parameter)
        generator.dispose()
        return font
    }

    fun finishLoading() {
        manager.finishLoading()
    }

    fun <T> get(fileName: String, type: Class<T>): T {
        return manager.get(fileName, type)
    }

    val progress: Float
        get() = manager.progress

    fun update(): Boolean {
        return manager.update()
    }

    override fun dispose() {
        manager.dispose()
    }
}