package com.yourname.darkfantasy.graphics

import com.badlogic.gdx.graphics.Color
import com.badlogic.gdx.math.Vector3

data class Light(
    val position: Vector3 = Vector3(),
    val color: Color = Color.WHITE
)