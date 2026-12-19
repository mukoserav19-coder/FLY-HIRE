[app]
title = fly Hire
package.name = flyhire
package.domain = org.flyhire
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3==3.11.9,hostpython3==3.11.9,kivy==2.3.1,pillow
orientation = portrait
fullscreen = 0
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True

# Pin stable Android SDK/NDK/Build-Tools so Buildozer avoids broken RC versions
android.api = 33
android.minapi = 21
android.ndk = 25b
android.build_tools_version = 33.0.2
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
