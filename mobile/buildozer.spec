[app]
title = Authenticating Lion
package.name = authenticatinglion
package.domain = org.authenticatinglion
source.dir = .
source.include_exts = py,png,jpg,kv,json,upd,upd-add
version = 1.0.0
requirements = hostpython3==3.11.9,python3==3.11.9,kivy,requests
orientation = portrait
fullscreen = 0

android.api = 33
android.sdk = 33
android.sdk_path = /usr/local/lib/android/sdk
android.minapi = 23
android.archs = arm64-v8a
android.accept_sdk_license = True
android.permissions = INTERNET
p4a.branch = 2024.1.21
p4a.commit = HEAD

[buildozer]
log_level = 2
warn_on_root = 1
