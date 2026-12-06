# Preserve generic signatures used by the transport/coroutine libraries.
-keepattributes Signature,InnerClasses,EnclosingMethod
# Upstream transport public API kept while the rest of the app is optimized.
-keep class com.pedro.rtmp.** { public *; }
