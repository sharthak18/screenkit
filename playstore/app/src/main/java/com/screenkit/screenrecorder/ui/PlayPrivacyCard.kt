package com.screenkit.screenrecorder.ui

import android.content.Intent
import android.net.Uri
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Card
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import com.screenkit.screenrecorder.BuildConfig

@Composable
internal fun PlayPrivacyCard() {
    val context = LocalContext.current
    Card(Modifier.fillMaxWidth()) {
        Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
            Text("Privacy & support · Play edition ${BuildConfig.VERSION_NAME}")
            Text("Screen capture requires Android's approval for each session. Camera and microphone are requested when used. Floating controls are optional and can be closed at any time. Protected content stays protected.")
            Text("Recordings, screenshots and edits are saved to your selected device location. Delete them through your gallery/file manager. Settings stay on the device. ScreenKit does not run an analytics or advertising SDK, keep a DNS history, or provide an account system in this edition.")
            Text("If you start Go Live, the selected screen and chosen audio are transmitted using encrypted RTMPS to the destination you enter. That provider may store your broadcast under its own terms. Stream keys remain in memory during setup/streaming; they are not saved as settings. Opening a platform launches an external app/browser; it is not account linking.")
            Text("ScreenKit receives touch events delivered to its own controls; it does not request accessibility access or inspect other apps. No VPN, cross-app ad filtering, protected-content workaround, or external APK updater is included.")
            if (BuildConfig.PUBLISHER_NAME.isNotBlank()) Text("Publisher: ${BuildConfig.PUBLISHER_NAME}")
            if (BuildConfig.PRIVACY_POLICY_URL.isNotBlank()) OutlinedButton(onClick = {
                runCatching { context.startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(BuildConfig.PRIVACY_POLICY_URL))) }
            }) { Text("Full privacy policy") }
            else Text("Preview build: publisher contact and hosted privacy policy must be configured before submission.")
            if (BuildConfig.SUPPORT_EMAIL.isNotBlank()) OutlinedButton(onClick = {
                runCatching { context.startActivity(Intent(Intent.ACTION_SENDTO, Uri.parse("mailto:${BuildConfig.SUPPORT_EMAIL}"))) }
            }) { Text("Contact support") }
        }
    }
}
