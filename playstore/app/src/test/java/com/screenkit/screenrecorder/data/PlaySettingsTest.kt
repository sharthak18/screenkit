package com.screenkit.screenrecorder.data

import android.content.Context
import org.junit.Assert.*
import org.junit.Before
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.RuntimeEnvironment
import org.robolectric.annotation.Config

@RunWith(RobolectricTestRunner::class)
@Config(sdk = [28, 34])
class PlaySettingsTest {
    private lateinit var context: Context
    @Before fun reset() {
        context = RuntimeEnvironment.getApplication()
        SettingsStore.prefs(context).edit().clear().commit()
    }
    @Test fun freshInstallDoesNotEnableOverlayCameraTouchOrMicrophone() {
        assertFalse(SettingsStore.overlayEnabled(context))
        assertFalse(SettingsStore.cameraOverlayEnabled(context))
        assertFalse(SettingsStore.showTouches(context))
        assertEquals(CaptureAudioMode.NONE, SettingsStore.audioMode(context))
    }
    @Test fun explicitOverlayOptOutPersists() {
        SettingsStore.setOverlayEnabled(context, true)
        assertTrue(SettingsStore.overlayEnabled(context))
        SettingsStore.setOverlayEnabled(context, false)
        assertFalse(SettingsStore.overlayEnabled(context.applicationContext))
    }
}
