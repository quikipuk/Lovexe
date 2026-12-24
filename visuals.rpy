# =========================================================
# НОВЫЕ ФОНЫ, СПРАЙТЫ И ПОЗИЦИИ
# (картинки лежат в game/images/)
# =========================================================

# ---------------------------------------------------------
# ФОНЫ
# ---------------------------------------------------------

# Дневной коридор с табличкой «108 Компьютерный класс»
image bg corridor = im.Scale("images/corridor_day_108.png", 1920, 1080)

# Вечерний коридор и его "сломанная" версия (трещина, ночь)
image bg evening_corridor = im.Scale("images/corridor_evening.png", 1920, 1080)
image bg evening_corridor_glitch = im.Scale("images/corridor_glitch.png", 1920, 1080)

# Серверная: целая и со стеной, рассыпающейся пикселями
image bg server = im.Scale("images/server_clean.png", 1920, 1080)
image bg server_cracked = im.Scale("images/server_cracked.png", 1920, 1080)

# Коворкинг с людьми и тот же кадр, когда все "замерли" (пустые глаза)
image bg coworking_crowd = im.Scale("images/coworking_crowd.png", 1920, 1080)
image bg coworking_frozen = im.Scale("images/coworking_frozen.png", 1920, 1080)

# Площадь у университета (утро главы 3) и её "сломанная" версия
image bg street = im.Scale("images/plaza_day.png", 1920, 1080)
image bg street_glitch = im.Scale("images/plaza_glitch.png", 1920, 1080)

# Библиотека (приглушённый свет) — для главы 3
image bg library_dim = im.Scale("images/library_dim.png", 1920, 1080)

# Ядро: тёмный зал -> трещина в стене -> стена обрушена -> экран включился
image bg core_dark = im.Scale("images/core_dark.png", 1920, 1080)
image bg core_glow = im.Scale("images/core_glow.png", 1920, 1080)
image bg core_breach = im.Scale("images/core_breach.png", 1920, 1080)
image bg core_online = im.Scale("images/core_online.png", 1920, 1080)

# ---------------------------------------------------------
# СПРАЙТЫ
# ---------------------------------------------------------

# Кирилл: новый основной спрайт (куртка), толстовка — для ночных сцен дома.
# Старые остаются: "kirill think" (рука у головы) и "kirill shy".
image kirill normal = "images/kirill_jacket.png"
image kirill think = "images/kirill_normal.PNG"
image kirill home = "images/kirill_home.png"

# Вика в клубном наряде (серебристая юбка)
image vika club = "images/vika_club.png"

# ---------------------------------------------------------
# ПОЗИЦИИ ДЛЯ СЕРВЕРНОЙ (стол слева, стойки справа)
# ---------------------------------------------------------

transform karina_server:
    xalign 0.30
    yalign 1.0
    yoffset -200
    zoom 0.6

transform kirill_server:
    xalign 0.58
    yalign 1.0
    yoffset -200
    zoom 0.6

transform kirill_server_focus:
    xalign 0.58
    yalign 1.0
    yoffset -200
    zoom 0.6
    linear 0.25 zoom 0.64

# Позиции для коворкинга с толпой (ставим героев так, чтобы не закрывать всех)
transform vika_crowd:
    xalign 0.36
    yalign 1.0
    yoffset -200
    zoom 0.6

transform kirill_crowd:
    xalign 0.64
    yalign 1.0
    yoffset -200
    zoom 0.6

# Дрожь спрайта при испуге
transform sprite_tremble:
    linear 0.04 xoffset 4
    linear 0.04 xoffset -4
    repeat 6
    xoffset 0

# Спрайт "мигает" перед исчезновением (для сцены, когда героини пропадают)
transform sprite_fade_glitch:
    alpha 1.0
    linear 0.06 alpha 0.2
    linear 0.06 alpha 1.0
    linear 0.06 alpha 0.0
