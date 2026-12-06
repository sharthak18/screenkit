package com.screenkit.screenrecorder.services

import android.graphics.Bitmap
import android.graphics.Color
import android.hardware.display.DisplayManager
import android.hardware.display.VirtualDisplay
import android.media.projection.MediaProjection
import android.os.Handler
import android.view.Surface

/** Standard Android capture only. Never changes secure settings or tries shell/root capture. */
internal object CaptureFrames {
    fun createDisplay(projection: MediaProjection, name: String, width: Int, height: Int,
                      densityDpi: Int, surface: Surface, handler: Handler): VirtualDisplay? =
        projection.createVirtualDisplay(name, width, height, densityDpi,
            DisplayManager.VIRTUAL_DISPLAY_FLAG_AUTO_MIRROR, surface, null, handler)

    fun isFrameBlackOrBlank(bitmap: Bitmap): Boolean {
        if (bitmap.width <= 0 || bitmap.height <= 0) return true
        val stepX = (bitmap.width / 14).coerceAtLeast(1)
        val stepY = (bitmap.height / 14).coerceAtLeast(1)
        var sampled = 0
        var dark = 0
        var y = stepY / 2
        while (y < bitmap.height) {
            var x = stepX / 2
            while (x < bitmap.width) {
                val pixel = bitmap.getPixel(x, y)
                sampled++
                val a = Color.alpha(pixel)
                val r = Color.red(pixel)
                val g = Color.green(pixel)
                val b = Color.blue(pixel)
                if (a == 0 || (r <= 3 && g <= 3 && b <= 3)) {
                    dark++
                }
                x += stepX
            }
            y += stepY
        }
        return sampled > 0 && dark == sampled
    }
}
