plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
    id("org.jetbrains.kotlin.plugin.compose")
}

fun setting(name: String): String = providers.environmentVariable(name).orElse(providers.gradleProperty(name)).orNull.orEmpty()
fun quoted(value: String) = "\"" + value.replace("\\", "\\\\").replace("\"", "\\\"").replace("\n", "\\n") + "\""
val signingNames = listOf("PLAY_UPLOAD_STORE_FILE", "PLAY_UPLOAD_STORE_PASSWORD", "PLAY_UPLOAD_KEY_ALIAS", "PLAY_UPLOAD_KEY_PASSWORD")
val signingReady = signingNames.all { setting(it).isNotBlank() }
val publisher = setting("PLAY_PUBLISHER_NAME")
val support = setting("PLAY_SUPPORT_EMAIL")
val privacy = setting("PLAY_PRIVACY_POLICY_URL")
if (setting("PLAY_REQUIRE_SIGNING") == "true") {
    require(signingReady) { "Missing upload signing settings. See playstore/README.md; never use a debug key for Play." }
    require(publisher.isNotBlank() && '@' in support && privacy.startsWith("https://")) {
        "Set publisher name, support email and a real hosted HTTPS privacy-policy URL before signing for submission."
    }
}

android {
    namespace = "com.screenkit.screenrecorder"
    compileSdk = 36
    defaultConfig {
        // Separate identity allows the GitHub and Play editions to coexist. Confirm before first upload.
        applicationId = "com.screenkit.screenrecorder.play"
        minSdk = 24
        targetSdk = 36
        versionCode = 1
        versionName = "1.0.0"
        buildConfigField("String", "PUBLISHER_NAME", quoted(publisher))
        buildConfigField("String", "SUPPORT_EMAIL", quoted(support))
        buildConfigField("String", "PRIVACY_POLICY_URL", quoted(privacy))
    }
    if (signingReady) {
        signingConfigs.create("playUpload") {
            storeFile = file(setting("PLAY_UPLOAD_STORE_FILE"))
            storePassword = setting("PLAY_UPLOAD_STORE_PASSWORD")
            keyAlias = setting("PLAY_UPLOAD_KEY_ALIAS")
            keyPassword = setting("PLAY_UPLOAD_KEY_PASSWORD")
        }
    }
    buildTypes {
        debug {
            applicationIdSuffix = ".debug"
            versionNameSuffix = "-debug"
        }
        release {
            isDebuggable = false
            isMinifyEnabled = true
            isShrinkResources = true
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
            if (signingReady) signingConfig = signingConfigs.getByName("playUpload")
        }
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions { jvmTarget = "17" }
    testOptions {
        unitTests.isIncludeAndroidResources = true
        unitTests.all {
            it.testLogging.exceptionFormat = org.gradle.api.tasks.testing.logging.TestExceptionFormat.FULL
        }
    }
    buildFeatures { compose = true; buildConfig = true }
    lint {
        abortOnError = true
        checkReleaseBuilds = true
    }
}

dependencies {
    implementation(project(":stream-rtmp"))
    testImplementation("junit:junit:4.13.2")
    testImplementation("org.robolectric:robolectric:4.14.1")
    implementation(platform("androidx.compose:compose-bom:2024.12.01"))
    implementation("androidx.activity:activity-compose:1.9.3")
    implementation("androidx.compose.ui:ui")
    implementation("androidx.compose.ui:ui-tooling-preview")
    implementation("androidx.compose.material3:material3")
    implementation("androidx.compose.material:material-icons-extended")
    implementation("androidx.core:core-ktx:1.15.0")
    implementation("androidx.documentfile:documentfile:1.0.1")
    implementation("androidx.lifecycle:lifecycle-runtime-ktx:2.8.7")
    implementation("androidx.lifecycle:lifecycle-viewmodel-ktx:2.8.7")
    implementation("androidx.lifecycle:lifecycle-runtime-compose:2.8.7")
    implementation("androidx.lifecycle:lifecycle-service:2.8.7")
    val cameraX = "1.5.0"
    implementation("androidx.camera:camera-core:$cameraX")
    implementation("androidx.camera:camera-camera2:$cameraX")
    implementation("androidx.camera:camera-lifecycle:$cameraX")
    implementation("androidx.camera:camera-view:$cameraX")
    implementation("androidx.camera:camera-video:$cameraX")
    debugImplementation("androidx.compose.ui:ui-tooling")
}
