package com.yourname.darkfantasy.graphics

import com.badlogic.gdx.Gdx
import com.badlogic.gdx.graphics.glutils.ShaderProgram
import com.badlogic.gdx.utils.Disposable
import com.badlogic.gdx.utils.ObjectMap

class ShaderManager : Disposable {

    private val shaderCache = ObjectMap<String, ShaderProgram>()

    fun loadShader(name: String, vertexPath: String, fragmentPath: String) {
        if (shaderCache.containsKey(name)) {
            Gdx.app.log("ShaderManager", "Shader '$name' is already loaded.")
            return
        }

        val vertexShader = Gdx.files.internal(vertexPath).readString()
        val fragmentShader = Gdx.files.internal(fragmentPath).readString()

        val shaderProgram = ShaderProgram(vertexShader, fragmentShader)

        if (!shaderProgram.isCompiled) {
            Gdx.app.error("ShaderManager", "Error compiling shader '$name': ${shaderProgram.log}")
            return
        }

        shaderCache.put(name, shaderProgram)
        Gdx.app.log("ShaderManager", "Shader '$name' loaded and compiled successfully.")
    }

    fun getShader(name: String): ShaderProgram? {
        return shaderCache.get(name)
    }

    override fun dispose() {
        Gdx.app.log("ShaderManager", "Disposing all shaders.")
        for (shader in shaderCache.values()) {
            shader.dispose()
        }
        shaderCache.clear()
    }
}