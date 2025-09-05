import org.jetbrains.kotlin.gradle.tasks.KotlinCompile

plugins {
    alias(libs.plugins.kotlin.jvm) apply false
    // Use the built-in application plugin for desktop runs
    id("application") apply false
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

    // Kotlin target
    tasks.withType<KotlinCompile>().configureEach {
        kotlinOptions {
            jvmTarget = "17"
        }
    }
}

project(":desktop") {
    // Desktop app entrypoint configuration
    apply(plugin = "application")

    dependencies {
        implementation(project(":core"))
        api(libs.gdx.backend.lwjgl3)
        api(libs.gdx.platform) { classifier = "natives-desktop" }
        api(libs.gdx.freetype.platform) { classifier = "natives-desktop" }
        api(libs.gdx.bullet.platform) { classifier = "natives-desktop" }
    }

    // Set main class for the application plugin (Gradle 7/8 syntax)
    extensions.configure<org.gradle.api.plugins.JavaApplication> {
        mainClass.set("com.yourname.darkfantasy.DesktopLauncherKt")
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
