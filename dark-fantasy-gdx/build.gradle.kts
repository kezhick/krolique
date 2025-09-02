import org.jetbrains.kotlin.gradle.tasks.KotlinCompile

plugins {
    alias(libs.plugins.kotlin.jvm) apply false
    alias(libs.plugins.libgdx) apply false
}

allprojects {
    group = "com.yourname.darkfantasy"
    version = "1.0.0"

    repositories {
        mavenCentral()
        google()
        maven { url = uri("https://s01.oss.sonatype.org/content/repositories/snapshots/") }
        maven { url = uri("https://oss.sonatype.org/content/repositories/snapshots/") }
    }
}

subprojects {
    apply(plugin = "org.jetbrains.kotlin.jvm")

    tasks.withType<KotlinCompile>().configureEach {
        kotlinOptions {
            jvmTarget = "1.8"
        }
    }
}

project(":desktop") {
    apply(plugin = "com.badlogicgames.gdx.gdx-platform")

    dependencies {
        implementation(project(":core"))
        api(libs.gdx.backend.lwjgl3)
        api(libs.gdx.platform) { classifier = "natives-desktop" }
        api(libs.gdx.freetype.platform) { classifier = "natives-desktop" }
        api(libs.gdx.bullet.platform) { classifier = "natives-desktop" }
    }
}

project(":core") {
    dependencies {
        api(libs.gdx)
        api(libs.gdx.freetype)
        api(libs.gdx.bullet)
        api(libs.kotlin.stdlib.jdk8)
    }
}