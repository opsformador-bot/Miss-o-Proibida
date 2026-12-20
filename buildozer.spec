[app]
title = Missao Proibida
package.name = missaoproibida
package.domain = org.missaoproibida
source.dir = .
source.include_exts = py,png,jpg,jpeg
version = 0.1
requirements = python3,pygame

# IMPORTANTE: apague o nome abaixo e escreva o nome COMPLETO da sua imagem (ex: IMG_5e1a50ff-f574-43...png)
icon.filename = %(source.dir)s/IMG_5e1a50ff-f574-4313-8cd0-bd9319abc7d1.png

orientation = landscape
fullscreen = 1
android.permissions = INTERNET
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
