package com.yourname.darkfantasy.physics

import com.badlogic.gdx.math.Vector3
import com.badlogic.gdx.physics.bullet.Bullet
import com.badlogic.gdx.physics.bullet.collision.*
import com.badlogic.gdx.physics.bullet.dynamics.btDiscreteDynamicsWorld
import com.badlogic.gdx.physics.bullet.dynamics.btSequentialImpulseConstraintSolver
import com.badlogic.gdx.utils.Disposable

class PhysicsSystem : Disposable {

    val collisionWorld: btDiscreteDynamicsWorld
    private val collisionConfig: btDefaultCollisionConfiguration
    private val dispatcher: btCollisionDispatcher
    private val broadphase: btDbvtBroadphase
    private val solver: btSequentialImpulseConstraintSolver

    init {
        Bullet.init()
        collisionConfig = btDefaultCollisionConfiguration()
        dispatcher = btCollisionDispatcher(collisionConfig)
        broadphase = btDbvtBroadphase()
        solver = btSequentialImpulseConstraintSolver()
        collisionWorld = btDiscreteDynamicsWorld(dispatcher, broadphase, solver, collisionConfig)
        collisionWorld.setGravity(Vector3(0f, -9.8f, 0f))
    }

    fun update(delta: Float) {
        collisionWorld.stepSimulation(delta, 5, 1f / 60f)
    }

    override fun dispose() {
        collisionWorld.dispose()
        solver.dispose()
        broadphase.dispose()
        dispatcher.dispose()
        collisionConfig.dispose()
    }
}