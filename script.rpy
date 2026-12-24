# =========================================================
# FULL VISUAL NOVEL CODE
# С ИСПРАВЛЕННЫМИ ПРОПОРЦИЯМИ ПЕРСОНАЖЕЙ
# =========================================================

# =========================================================
# НАСТРОЙКА ОКНА ДИАЛОГОВ
# =========================================================
define config.window = "show"
define config.window_show_transition = None
define config.window_hide_transition = None

# =========================================================
# ФОНЫ
# =========================================================

image bg university_day = im.Scale("images/bg_university_day.jpg", 1920, 1080)
image bg stairs = im.Scale("images/bg_stairs.png", 1920, 1080)
image bg classroom = im.Scale("images/bg_classroom.jpg", 1920, 1080)
image bg classroom_evening = im.Scale("images/bg_classroom_evening.png", 1920, 1080)
image bg coworking = im.Scale("images/bg_coworking.png", 1920, 1080)
image bg classroom_small = im.Scale("images/bg_classroom_small.png", 1920, 1080)
image bg library = im.Scale("images/bg_library.png", 1920, 1080)
image bg club = im.Scale("images/bg_club.png", 1920, 1080)
image bg tea_shop = im.Scale("images/bg_tea_shop.png", 1920, 1080)
image bg bedroom_night = im.Scale("images/bg_bedroom_night.png", 1920, 1080)
image bg corridor_normal = im.Scale("images/koridor.png", 1920, 1080)
image bg corridor_night = im.Scale("images/vechercor.png", 1920, 1080)
image bg library_light = im.Scale("images/library_dim.png", 1920, 1080)


# =========================================================
# СПРАЙТЫ ПЕРСОНАЖЕЙ
# =========================================================

image kirill shy = "images/kirill_shy.png"
image karina normal = "images/karina_normal.png"
image karina glasses = "images/karina_normal.png"
image vika smile = "images/vika_smile.png"
image vika party = "images/vika_party.png"
image azalia normal = "images/azalia_normal.png"
image azalia smile = "images/azalia_smile.png"
image sofya normal = "images/sofya_normal.png"
image milana smile = "images/milana_smile.png"
image samira normal = "images/samira_normal.png"
image glitch = "images/glitch.png"
image paren1 = "images/kirill_home.png"
image paren2 = "images/kirill_jacket.png"

# =========================================================
# БАЗОВЫЕ ПОЗИЦИИ
# =========================================================

transform character_attention:
    easein 0.3 zoom 0.7
    easeout 0.3 zoom 0.6

transform leftchar:
    xalign 0.18
    yalign 1.0
    yoffset -120
    zoom 0.38

transform centerchar:
    xalign 0.5
    yalign 1.0
    yoffset -120
    zoom 0.38

transform rightchar:
    xalign 0.82
    yalign 1.0
    yoffset -120
    zoom 0.38

# =========================================================
# КРУПНЫЙ ПЛАН ДЛЯ МОНОЛОГОВ
# =========================================================

transform focus_left:
    xalign 0.25
    yalign 1.0
    yoffset -120
    zoom 0.38
    linear 0.2 zoom 0.46

transform focus_center:
    xalign 0.5
    yalign 1.0
    yoffset -120
    zoom 0.38
    linear 0.2 zoom 0.46

transform focus_right:
    xalign 0.75
    yalign 1.0
    yoffset -120
    zoom 0.38
    linear 0.2 zoom 0.46

# =========================================================
# ПОЗИЦИИ ДЛЯ КОНКРЕТНЫХ СЦЕН
# =========================================================

# --- УНИВЕРСИТЕТ (снаружи) ---
transform leftchar_university:
    xalign 0.18
    yalign 1.0
    yoffset -120
    zoom 0.70

transform centerchar_university:
    xalign 0.5
    yalign 1.0
    yoffset -120
    zoom 0.70

transform rightchar_university:
    xalign 0.82
    yalign 1.0
    yoffset -120
    zoom 0.38

transform focus_center_university:
    xalign 0.5
    yalign 1.0
    yoffset -120
    zoom 0.70
    linear 0.2 zoom 0.70

# --- ЛЕСТНИЦА ---
transform leftchar_stairs:
    xalign 0.1
    yalign 1.0
    yoffset -80
    zoom 0.7

transform centerchar_stairs:
    xalign 0.2
    yalign 1.0
    yoffset -80
    zoom 0.7

transform rightchar_stairs:
    xalign 0.82
    yalign 1.0
    yoffset -80
    zoom 0.7

transform focus_left_stairs:
    xalign 0.1
    yalign 1.0
    yoffset -80
    zoom 0.6
    linear 0.2 zoom 0.7

transform focus_center_stairs:
    xalign 0.2
    yalign 1.0
    yoffset -80
    zoom 0.60
    linear 0.2 zoom 0.70

transform focus_right_stairs:
    xalign 0.75
    yalign 1.0
    yoffset -80
    zoom 0.6
    linear 0.2 zoom 0.7

# --- КОРИДОР ---
transform leftchar_corridor:
    xalign 0.18
    yalign 1.0
    yoffset -120
    zoom 0.60

transform rightchar_corridor:
    xalign 0.82
    yalign 1.0
    yoffset -120
    zoom 0.60

# --- АУДИТОРИЯ ---
transform leftchar_classroom:
    xalign 0.10
    yalign 1.0
    yoffset -200
    zoom 0.6
    linear 0.1 zoom 0.65

transform centerchar_classroom:
    xalign 0.5
    yalign 1.0
    yoffset -200
    zoom 0.6
    linear 0.1 zoom 0.65

transform rightchar_classroom:
    xalign 1.0
    yalign 1.0
    yoffset -190
    zoom 0.6
    linear 0.1 zoom 0.65

transform focus_center_classroom:
    xalign 0.5
    yalign 1.0
    yoffset -200
    zoom 0.6
    linear 0.2 zoom 0.58

# --- АУДИТОРИЯ ВЕЧЕРОМ ---
transform leftchar_classroom_evening:
    xalign 0.18
    yalign 1.0
    yoffset -200
    zoom 0.6

transform rightchar_classroom_evening:
    xalign 0.82
    yalign 1.0
    yoffset -200
    zoom 0.6

transform focus_left_classroom_evening:
    xalign 0.25
    yalign 1.0
    yoffset -200
    zoom 0.7
    linear 0.2 zoom 0.6

transform focus_center_classroom_evening:
    xalign 0.5
    yalign 1.0
    yoffset -330
    zoom 0.38
    linear 0.2 zoom 0.46

# --- КОВОРКИНГ ---
transform centerchar_coworking:
    xalign 0.5
    yalign 1.0
    yoffset -200
    zoom 0.6

transform rightchar_coworking:
    xalign 0.1
    yalign 1.0
    yoffset -200
    zoom 0.65

transform focus_center_coworking:
    xalign 0.5
    yalign 1.0
    yoffset -200
    zoom 0.7
    linear 0.2 zoom 0.6

# --- МАЛЕНЬКАЯ АУДИТОРИЯ ---
transform centerchar_classroom_small:
    xalign 0.5
    yalign 1.0
    yoffset -200
    zoom 0.6

transform rightchar_classroom_small:
    xalign 0.1
    yalign 1.0
    yoffset -200
    zoom 0.65

transform focus_center_classroom_small:
    xalign 0.5
    yalign 1.0
    yoffset -200
    zoom 0.7
    linear 0.2 zoom 0.6

# --- ВЕЧЕРНИЙ КОРИДОР ---
transform centerchar_evening_corridor:
    xalign 0.5
    yalign 1.0
    yoffset -120
    zoom 0.6

transform focus_center_evening_corridor:
    xalign 0.5
    yalign 1.0
    yoffset -200
    zoom 0.7
    linear 0.2 zoom 0.6

# --- БИБЛИОТЕКА ---
transform leftchar_library:
    xalign 0.18
    yalign 1.0
    yoffset -120
    zoom 0.38

transform rightchar_library:
    xalign 0.82
    yalign 1.0
    yoffset -200
    zoom 0.6

transform focus_left_library:
    xalign 0.25
    yalign 1.0
    yoffset -200
    zoom 0.7

transform focus_center_library:
    xalign 0.65
    yalign 1.0
    yoffset -200
    zoom 0.65
    

# --- КЛУБ ---
transform centerchar_club:
    xalign 0.5
    yalign 1.0
    yoffset -200
    zoom 0.6

transform rightchar_club:
    xalign -0.1
    yalign 1.0
    yoffset -200
    zoom 0.7

transform focus_center_club:
    xalign 0.5
    yalign 1.0
    yoffset -200
    zoom 0.65
    linear 0.2 zoom 0.6

# --- ЧАЙНАЯ ---
transform centerchar_tea:
    xalign 0.5
    yalign 1.0
    yoffset -200
    zoom 0.6

transform rightchar_tea:
    xalign -0.1
    yalign 1.0
    yoffset -200
    zoom 0.7

transform focus_center_tea:
    xalign 0.5
    yalign 1.0
    yoffset -200
    zoom 0.7
    linear 0.2 zoom 0.6

# --- СПАЛЬНЯ НОЧЬЮ ---
transform centerchar_bedroom:
    xalign 0.5
    yalign 1.0
    yoffset -200
    zoom 0.6

transform focus_center_bedroom:
    xalign 0.5
    yalign 1.0
    yoffset -200
    zoom 0.7
    linear 0.2 zoom 0.6

# =========================================================
# КАСТОМНЫЕ ПОЗИЦИИ
# =========================================================

transform custom_char(x=0.5, y=1.0, z=0.38):
    xalign x
    yalign y
    yoffset -120
    zoom z

# =========================================================
# ПЕРСОНАЖИ
# =========================================================

define k = Character("Кирилл", color="#7aa2ff")
define ka = Character("Карина", color="#ffb3d9")
define vi = Character("Вика", color="#ff77aa")
define az = Character("Азалия", color="#b28cff")
define so = Character("Софья", color="#a5ff9d")
define mi = Character("Милана", color="#ffd27a")
define sa = Character("Самира", color="#9ed0ff")
define n = Character(None)

# --- ПЕРСОНАЖИ ДЛЯ ТЕЛЕФОНА ---
default pc_kirill = phone.character.Character("Кирилл", phone.asset("default_icon.png"), "kirill", 30, "#7aa2ff")
default pc_karina = phone.character.Character("Карина", phone.asset("default_icon.png"), "karina", 25, "#ffb3d9")
default pc_vika   = phone.character.Character("Вика", phone.asset("default_icon.png"), "vika", 35, "#ff77aa")
default pc_azalia = phone.character.Character("Азалия", phone.asset("default_icon.png"), "azalia", 20, "#b28cff")

# --- ПЕРСОНАЖИ ДЛЯ ЗВОНКОВ ---
define phone_kirill = Character("Кирилл", screen="phone_say", who_style="phone_say_label", what_style="phone_say_dialogue")
define phone_karina = Character("Карина", screen="phone_say", who_style="phone_say_label", what_style="phone_say_dialogue")

# =========================================================
# START
# =========================================================

label start:

    $ _window_auto = False
    window show

    scene black
    with fade

    n "Лето закончилось."

    # =====================================================
    # СЦЕНА 1 — УНИВЕРСИТЕТ
    # =====================================================

    scene bg university_day
    with dissolve
    window show

    play music "ytro.mp3"

    show kirill shy at focus_center_university
    with dissolve

    n "Университет. Утро."

    k "Первый день. Я всю ночь думал, что скажу при знакомстве, и в итоге не придумал ничего. Ладно, как-нибудь."
    play music "tolpa.mp3" fadeout 1.0 fadein 1.0

    # =====================================================
    # ЛЕСТНИЦА
    # =====================================================

    scene bg stairs
    with dissolve
    window show

    show kirill shy at focus_center_stairs
    with dissolve

    k "Триста седьмая. Где триста седьмая? Я уже второй раз мимо неё прохожу. Может, спросить у кого-нибудь? Нет, сначала попробую сам."

    play audio "ydar.mp3"
    play audio "<from 1 to 2.0>bymaga.mp3"

    hide kirill shy

    show karina normal at rightchar_stairs
    show kirill shy at leftchar_stairs
    with hpunch

    n "Листы разлетаются по ступенькам."

    ka "Ой! Прости! Я не смотрела под ноги."

    ka "Сейчас соберу. Так, это твоё? «Кирилл». Меня зовут Карина. И я, как ты уже понял, хожу по лестницам с закрытыми глазами."

    show karina normal at focus_right_stairs
    show kirill shy at focus_left_stairs

    k "Ничего страшного. Я сам тут заблудился."

    show karina normal at focus_right_stairs

    ka "Заблудился — это временно. Ты на IT-факультет?"

    k "Да, первый курс."

    ka "Я тоже. Пойдём, покажу, где наша аудитория. Я вчера тут всё обошла, пока ждала."

    # =====================================================
    # КОРИДОР
    # =====================================================

    scene bg corridor_normal
    with dissolve
    window show

    show karina normal at rightchar_corridor
    show kirill shy at leftchar_corridor
    with dissolve

    ka "Смотри, вот здесь лаборатория. Там коворкинг, там можно сидеть между парами. А вот эта дверь ведёт в нашу аудиторию."

    k "Ты всё это за один день выучила?"

    ka "Я не люблю чувствовать себя потерянной. Если я знаю, где что, мне спокойнее."

    # =====================================================
    # АУДИТОРИЯ
    # =====================================================

    scene bg classroom
    with dissolve
    window show

    show kirill shy at centerchar_classroom
    with dissolve

    n "Аудитория."

    hide kirill shy

    show sofya normal at leftchar_classroom
    show sofya normal at character_attention
    show vika smile at centerchar_classroom
    show azalia normal at rightchar_classroom
    with dissolve

    so "Привет. Я Софья. Если что-то будет непонятно по коду, спрашивай. Я тоже не всё понимаю с первого раза."

    show vika smile at character_attention

    vi "Вика. Я тут почти никого не знаю, так что давай знакомиться. Ты откуда?"

    k "Из другого города. Приехал учиться."

    vi "О, значит, ты тут совсем один. Тогда держись нас, мы не кусаемся. Ну, почти."
    show azalia normal at character_attention

    az "Азалия. Я обычно сижу в углу, так что если увидишь меня с книгой — это не значит, что я не хочу общаться."

    hide sofya normal
    hide vika smile
    hide azalia normal

    show milana smile at leftchar_classroom
    show milana smile at character_attention
    show samira normal at rightchar_classroom
    with dissolve

    mi "Милана. Я запоминаю лица быстрее, чем имена, так что не удивляйся, если завтра я тебя уже узнаю."

    show samira normal at character_attention

    sa "Самира. Если нужна помощь с математикой — обращайся. Я объясняю медленно, пока не станет понятно."

    hide milana smile
    hide samira normal

    show karina normal at rightchar_classroom
    show kirill shy at leftchar_classroom
    with dissolve

    ka "Ну что, Кирилл, познакомился?"

    k "Познакомился. Пока запомнил троих."

    show karina normal at focus_center_classroom
    with dissolve

    ka "Запомнишь остальных. Слушайте все! Учёба начинается через два дня, и я предлагаю не сидеть дома, а собраться вместе. Например, в субботу."

    vi "Я за. Только не в библиотеке."

    mi "Я за что угодно, где можно фотографировать."

    ka "Тогда я создам чат, и там решим."

    # =====================================================
    # ГЛАВА 2
    # =====================================================

    call chapter_card("ГЛАВА 2") from _call_chapter_card

    # =====================================================
    # СПУСТЯ 2 НЕДЕЛИ
    # =====================================================

    scene bg corridor_night  
    with dissolve
    window show

    play music "normal.mp3" fadeout 1.0 fadein 1.0

    show kirill shy at focus_center_evening_corridor
    with dissolve

    n "Спустя две недели."

    k "Две недели прошло, а я всё ещё не привык. В школе было проще: пришёл, отсидел, ушёл. Здесь надо с кем-то разговаривать, а я не всегда знаю, что сказать. Ладно, сейчас к Карине. Она сказала, у неё что-то с сервером, и попросила зайти."

    # =====================================================
    # КАРИНА
    # =====================================================

    scene bg classroom_evening
    with dissolve
    window show

    show karina glasses at rightchar_classroom_evening
    show kirill shy at focus_left_classroom_evening
    with dissolve

    n "Аудитория вечером."

    k "Ты выглядишь уставшей."

    ka "Потому что я уставшая. Сервер упал, я его поднимаю. Это уже третий раз за месяц."

    k "А кто ещё этим занимается?"

    ka "Никто. Я сказала, что разберусь, и разбираюсь."

    k "Почему ты не попросишь помощи?"

    ka "Потому что не хочу, чтобы кто-то думал, что я не справляюсь. Глупо, да?"

    k "Не глупо. Просто жалко, что ты одна."

    n "Карина смотрит на него."

    ka "Ты сейчас что, жалеешь меня?"

    k "Нет. Просто говорю, что вижу."

    ka "Ладно. Спасибо, наверное. В субботу я иду в библиотеку, надо разобрать методички. Можешь пойти со мной, если хочешь. Только это будет скучно, я предупреждаю."

    menu:
        "А если я опоздаю?":
            ka "Тогда я начну без тебя. Но не рассержусь. Наверное."

        "А кофе там будет?":
            ka "Будет. Из автомата, но будет. Я не обещаю романтику, я обещаю, что мы разберём методички."

    # =====================================================
    # ВИКА
    # =====================================================
    play music "kovorking.mp3" fadeout 1.0 fadein 1.0
    scene bg coworking
    with dissolve
    window show

    show vika smile at focus_center_coworking
    with dissolve

    vi "Кирилл, иди сюда. У меня к тебе разговор."

    show kirill shy at rightchar_coworking

    k "Такой, что мне стоит сесть?"

    vi "Такой, что тебе стоит сесть и не перебивать."

    n "Кирилл садится."

    vi "Слушай. Мы знакомы две недели, а я уже заметила, что ты не такой, как остальные парни в группе. Те не пытаются произвести впечатление, но и не молчат. А ты просто сидишь и слушаешь. Это пока непривычно, но приятно."

    k "Я не специально. Просто не всегда знаю, что сказать."

    vi "Вот это и есть «не такой». Обычно все знают. Даже когда нечего сказать."

    k "А ты?"

    vi "А я знаю. И иногда это утомляет. Ладно, проехали. В субботу у нас вечеринка, клуб «Космос». Приходи. Будет весело. Ну, или не будет, но хотя бы попробуем."

    k "Хорошо, я подумаю."

    menu:
        "Будет шумно и странно?":
            vi "Будет шумно. Странно — это уже моя задача."

        "Ладно, я приду.":
            vi "Вот и славно. Только не наряжайся, там всё равно темно."

    vi "И ещё. Я это говорю не всем, так что не думай, что я такая со всеми. Просто с тобой проще."

    # =====================================================
    # АЗАЛИЯ
    # =====================================================
    play music "azalya.mp3" fadeout 1.0 fadein 1.0
    scene bg classroom_small
    with dissolve
    window show

    show azalia normal at focus_center_classroom_small
    with dissolve

    az "Ты тоже ушёл от шума?"

    show kirill shy at rightchar_classroom_small

    k "В коворкинге сегодня слишком громко."

    az "Садись. Тут тихо. Только я и мой кактус."

    k "У кактуса есть имя?"

    az "Цици. Это значит «маленькое сокровище». Я дала ему имя, потому что так проще о нём заботиться."

    k "Ты часто здесь сидишь?"

    az "Часто. Здесь никто не спрашивает, почему я молчу. А ты почему ушёл?"

    k "Устал от людей. В смысле, не от людей, а от того, что надо всё время что-то говорить."

    az "Понимаю. Я тоже устаю. Иногда хочется просто сидеть и ничего не объяснять."

    n "Она смотрит на него."

    az "Ты когда-нибудь чувствовал, что мир вокруг — не совсем настоящий?"

    k "Иногда. А ты?"

    az "Я спрашиваю первой."

    k "Тогда да, иногда чувствовал."

    az "Значит, мы оба странные. В субботу я иду в чайную. Там тихо. Если хочешь, пойдём вместе."

    menu:
        "Ты поэтому сидишь в тишине? Чтобы не думать?":
            az "Поэтому. В тишине меньше поводов думать о том, что не даёт покоя."

        "А о чём ты думаешь, когда не сидишь в тишине?":
            az "О разном. О том, что было бы, если бы я выбрала другой факультет. О том, что я мало кому говорю."

    # =====================================================
    # ВЫБОР
    # =====================================================
    play music "normal.mp3"
    scene bg corridor_night  at bg_creep
    with dissolve
    window show

    show kirill shy at focus_center_evening_corridor
    with dissolve

    k "Карина зовёт в библиотеку, Вика — в клуб, Азалия — в чайную. Все в субботу. И я не могу пойти ко всем сразу. Надо выбирать."

    stop music

    call lights_flicker(1.2) from _call_lights_flicker

    play sound "glitch1.mp3"
    show layer master at my_strong_glitch
    with vpunch
    pause 0.6
    show screen fx_noise
    show screen fx_vignette(0.8)
    with hpunch
    pause 1.2
    show layer master
    hide screen fx_noise
    stop sound

    scene black

    broken "{cps=30}{color=#ff0000}Что{/color} {cps=5}это...{/cps}{w=0.4} {cps=40}{color=#ffffff}было?{/color}{w=0.2} {cps=10}Свет{/cps} {shake}{color=#ff0000}{size=+15}МИГНУЛ?!{/size}{/color}{/shake}{w=0.3} {cps=5}{color=#ffffff}Или...{/color}{/cps}{w=0.2} {shake}{color=#ff0000}У МЕНЯ В ГЛАЗАХ...{/color}{/shake}"
    play music "normal.mp3"

    window show
    hide screen fx_vignette

    menu:
        "Карина — библиотека":
            $ last_date = "Карина"
            jump karina_route

        "Вика — клуб":
            $ last_date = "Вика"
            jump vika_route

        "Азалия — чайная":
            $ last_date = "Азалия"
            jump azalia_route

# =========================================================
# ВЕТКА КАРИНЫ
# =========================================================

label karina_route:

    scene bg library
    with fade
    window show

    play music "bibl.mp3"

    show karina glasses at rightchar_library
    show kirill shy at focus_left_library
    with dissolve

    ka "Ты опоздал на три минуты."

    k "Ты засекала?"

    ka "Конечно. Я всегда засекаю. Держи кофе."

    k "Ты помнишь, какой я пью?"

    ka "Без сахара. Ты морщишься, когда пьёшь сладкий. Я запомнила."

    n "Некоторое время слышен только сканер."

    ka "Знаешь, почему я люблю порядок?"

    k "Почему?"

    ka "Потому что в порядке всё предсказуемо. Ты знаешь, что будет дальше. А когда всё предсказуемо, не так страшно."

    k "А чего ты боишься?"

    ka "Что однажды всё пойдёт не по плану. И я не справлюсь."

    k "А если справишься?"

    ka "Тогда я впервые в жизни удивлюсь."

    n "Она откладывает сканер."

    show karina glasses at focus_center_library

    ka "Ты не пытаешься меня впечатлить. Это необычно. Обычно рядом со мной люди стараются показать, какие они хорошие. А ты просто сидишь. Мне это нравится."
    
    n "Свет коротко мигает"

    scene bg library_light 
    show karina glasses at focus_center_library
    show kirill shy at focus_left_library
    call lights_flicker(1.0) from _call_lights_flicker_1
    pause 0.1
    hide bg library_light
    scene bg library
    show karina glasses at focus_center_library
    show kirill shy at focus_left_library
    call lights_flicker(0.2) from _call_lights_flicker_2
    show karina glasses at focus_center_library
    show kirill shy at focus_left_library

    ka "Ты видел?"

    k "Видел."

    ka "Хорошо. Я не сошла с ума."

    n "Она долго молчит."

    ka "Слушай. Я устала всё держать. И я хотела сказать тебе это раньше, но не знала, как. А теперь сказала. И мне не стыдно. Это странно."

    k "Почему странно?"

    ka "Потому что обычно мне стыдно за такие слова. А с тобой — нет."

    n "Она смотрит в сторону."

    ka "Я сказала, что это не свидание. Я соврала."

    jump ending_scene

# =========================================================
# ВЕТКА ВИКИ
# =========================================================

label vika_route:

    scene bg club
    with fade
    window show

    play music "<from 30>klub.mp3"

    show vika party at focus_center_club
    with dissolve

    n "Клуб."

    vi "Правило первое: делай вид, что умеешь танцевать. Правило второе: не смотри на ноги, смотри на меня."

    show kirill shy at rightchar_club

    k "А если я наступлю тебе на ногу?"

    vi "Тогда я скажу «ой», и мы продолжим. Всё."

    n "Они танцуют. Вика улыбается, но потом улыбка гаснет."

    show vika club at focus_center_club
    with Dissolve(0.5)

    vi "Можно я скажу одну вещь, а ты не будешь смеяться?"

    k "Не буду."

    vi "Я устала быть весёлой. Все думают, что я всегда такая, что мне всегда хорошо. А мне не всегда хорошо. Мне иногда хочется сидеть дома и никого не видеть. Но если я так сделаю, все решат, что я сломалась."

    stop music

    call glitch_fx(1.2, False, 2) from _call_glitch_fx_1

    vi "Ты замечал, что здесь всё как будто ненастоящее? Как декорация в театре. Вот она есть, а вот её нет."

    call glitch_fx(1.2, False, 3) from _call_glitch_fx_2
    play music "<from 40>klub.mp3"

    vi "Я хочу, чтобы ты был рядом. Не потому что я так привыкла, а потому что с тобой я не играю роль."

    k "А если я не смогу быть рядом?"

    vi "Тогда я снова надену улыбку и пойду танцевать. Но я буду помнить, что кто-то видел меня настоящую."

    jump ending_scene

# =========================================================
# ВЕТКА АЗАЛИИ
# =========================================================

label azalia_route:

    scene bg tea_shop
    with fade
    window show

    play music "azalya.mp3"

    show azalia smile at focus_center_tea
    with dissolve

    n "Чайная."

    az "Здесь нельзя спешить. Чай не любит спешки. И мысли тоже."

    show kirill shy at rightchar_tea

    k "Я не спешу."

    az "Хорошо. Тогда начнём."

    n "Она наливает. Некоторое время они просто сидят."

    az "Я позвала тебя, потому что мне нужно было с кем-то поговорить. Не с кактусом. С человеком."

    k "А кактус не обидится?"

    az "Он привык. Он вообще очень терпеливый."

    n "Она улыбается, потом снова становится серьёзной."

    az "Иногда мне кажется, что мы внутри истории. Что кто-то пишет нас, а мы просто живём по написанному."

    call glitch_fx(0.8) from _call_glitch_fx_3

    az "И если это правда... мне не страшно. Пока рядом есть кто-то, кто тоже это замечает. Цици был прав."

    k "Кактус?"

    az "Он мудрый. Он молчит и слушает. Это больше, чем умеют некоторые люди."

    k "Ты странная."

    az "Может быть. Но тебе же не скучно со мной."

    k "Не скучно."

    az "Тогда давай пить чай и не спешить. У нас ещё есть время."

    jump ending_scene

# =========================================================
# ФИНАЛ С ИНТЕГРАЦИЕЙ ТЕЛЕФОНА
# =========================================================
label ending_scene:
    stop sound
    stop music
    play music "vecherdom.mp3"

    scene bg bedroom_night
    with fade
    window show

    show kirill shy at focus_center_bedroom
    with dissolve

    n "Спальня. Ночь."

    call lights_flicker(1.4) from _call_lights_flicker_3

    n "Телефон сам включается."
    k "Что происходит? Я его выключил. Я точно его выключил. Он не должен включаться сам."

    # =====================================================
    # ИНТЕГРАЦИЯ ТЕЛЕФОНА
    # =====================================================

    $ gc_karina = phone.group_chat.GroupChat("Карина", phone.asset("default_icon.png"), "karina_chat")
    $ gc_karina.add_character("karina").add_character("kirill")
    
    $ gc_unknown = phone.group_chat.GroupChat("Неизвестный", phone.asset("default_icon.png"), "unknown_chat")
    $ gc_unknown.add_character("unknown").add_character("kirill")

    show screen phone with dissolve
    play sound "block.mp3"
    call phone_vibrate(0.6) from _call_phone_vibrate
    pause 1.8

    $ phone.discussion.discussion(gc_karina)

    $ phone.discussion.message(pc_karina, "Кирилл? Ты ещё не спишь?")
    pause 2.0
    
    k "..."
    
    $ phone.discussion.message(pc_karina, "Слушай... Я знаю, это странно. Но мне кажется, что за нами кто-то наблюдает.")
    pause 2.5
    
    menu:
        "Ответить Карине":
            $ phone.discussion.message(pc_kirill, "Я тоже это чувствую. Свет мигал не просто так.")
            pause 2.0
            $ phone.discussion.message(pc_karina, "Значит, я не сошла с ума. Спасибо.")
            pause 2.0
        
        "Ничего не отвечать (просто смотреть на экран)":
            k "Я просто смотрю на экран. Печатает..."
            pause 1.0
            $ phone.discussion.message(pc_karina, "Ты здесь? Я вижу, что ты прочитал...")
            pause 2.0

    $ phone.discussion.end_discussion()

    show layer master at my_strong_glitch
    call glitch_fx(1.2, True, 3) from _call_glitch_fx_4
    show layer master

    $ phone.discussion.discussion(gc_unknown)
    call phone_vibrate(0.5) from _call_phone_vibrate_1

    $ phone.discussion.message(pc_unknown, "Оно пишет мне...")
    pause 1.5
    $ phone.discussion.message(pc_unknown, "...")
    call glitch_fx(0.5, True, 1) from _call_glitch_fx_5
    pause 0.6
    $ phone.discussion.label("%#@& ## &@%#", 0.5)
    $ phone.discussion.message(pc_unknown, "Пожалуйста, ответь...")
    pause 2.0
    
    k "Я нажимаю на кнопку блокировки... Экран не гаснет. Он не гаснет!"

    $ phone.discussion.end_discussion()

    call glitch_fx(1.4, True, 3) from _call_glitch_fx_6

    hide screen phone
    with dissolve
    window show

    n "Экран телефона погас. Но я всё ещё вижу эти буквы перед глазами."
    jump chapter3


# =========================================================
#                    ГЛАВА 3 — НОЧЬ ПОСЛЕ ФИНАЛА
# =========================================================

default last_date = ""
default choice_3_1 = ""
default choice_3_2a = ""
default choice_3_2b = ""
default choice_3_3 = ""
default h = None
default others = ""

define pb1 = Character("Парень 1", color="#cccccc")
define pb2 = Character("Парень 2", color="#cccccc")

transform altered_room:
    xalign 0.5
    yalign 0.5
    xzoom -1.0

default pc_unknown = phone.character.Character("Неизвестный", phone.asset("default_icon.png"), "unknown", 30, "#ff3b3b")

init python in phone.config:
    def _ping_incoming(gc, event, p):
        try:
            if event == "end" and p.type == renpy.store.phone.discussion.TEXT and p.source is not None:
                if not renpy.store.phone.character.character(p.source).is_pov:
                    renpy.sound.play("yved.mp3", channel="sound")
        except Exception:
            pass

    discussion_callbacks.append(_ping_incoming)

transform phone_notify_in:
    yoffset -90 alpha 0.0
    easein 0.25 yoffset 0 alpha 1.0
    block:
        linear 0.04 xoffset 4
        linear 0.04 xoffset -4
        repeat 6
    xoffset 0

transform phone_notify_scary:
    yoffset -90 alpha 0.0
    easein 0.2 yoffset 0 alpha 1.0
    block:
        linear 0.03 xoffset 6
        linear 0.03 xoffset -6
        repeat 10
    xoffset 0
    block:
        linear 0.7 alpha 0.55
        linear 0.7 alpha 1.0
        repeat

screen phone_notify(title="", body="", scary=False):
    zorder 300
    frame:
        at (phone_notify_scary if scary else phone_notify_in)
        xalign 0.5
        ypos 150
        xsize 280
        padding (14, 10)
        background RoundedCorners(("#2a1014" if scary else "#26262c"), radius=16)
        vbox:
            spacing 3
            if title:
                text title size 13 color ("#ff5a5a" if scary else "#9a9aa6") font phone.asset("Aller_Rg.ttf")
            if scary:
                text body size 17 color "#ffdddd" font phone.asset("Aller_Rg.ttf") at text_shake
            else:
                text body size 17 color "#ffffff" font phone.asset("Aller_Rg.ttf")

transform pixel_fall(x, y0, d, delay):
    xpos x
    ypos y0
    alpha 1.0
    pause delay
    linear d ypos (y0 + 350) alpha 0.0

screen pixel_rain():
    zorder 150
    $ pix_colors = ["#ff2a6d", "#05d9e8", "#d1f7ff", "#f9c80e", "#7b2cbf", "#39ff14"]
    for i in range(45):
        add Solid(pix_colors[i % 6], xysize=(22, 22)) at pixel_fall(
            300 + (i * 263) % 1300,
            250 + (i * 71) % 350,
            0.5 + (i % 5) * 0.12,
            (i % 9) * 0.07)

label phone_wake(title="", body="", t=2.0, keep=False):
    show screen phone with dissolve
    pause 0.5
    play sound "yved.mp3"
    show screen phone_notify(title, body, (title in ("", "Неизвестный")))
    call phone_vibrate(0.6) from _call_phone_vibrate_2
    call glitch_fx(0.8, True, 2) from _call_glitch_fx_7
    pause t
    hide screen phone_notify
    with dissolve
    if not keep:
        pause 1.2
        hide screen phone
        with dissolve
        window show
    return

label phone_vibrate(t=0.8):
    show layer screens at phone_buzz
    pause t
    show layer screens
    return

label ch3_phone_setup:
    python:
        icon_default = phone.asset("default_icon.png")

        if not phone.group_chat.has_group_chat("unknown_chat"):
            gc_unknown = phone.group_chat.GroupChat("Неизвестный", icon_default, "unknown_chat")
            gc_unknown.add_character("unknown").add_character("kirill")

        if not phone.group_chat.has_group_chat("group_chat"):
            gc_group = phone.group_chat.GroupChat("Группа", icon_default, "group_chat")
            gc_group.add_character(["karina", "vika", "azalia", "kirill"])
            phone.discussion.register_message(gc_group, pc_karina, "Всем привет! Я создала чат. В субботу собираемся?")
            phone.discussion.register_message(gc_group, pc_vika, "Я за. Только не в библиотеке.")
            phone.discussion.register_message(gc_group, pc_azalia, "Я приду, если будет тихо.")
            phone.discussion.register_message(gc_group, pc_kirill, "Я тоже буду.")
    return

# =========================================================
# ГЛАВА 3 — НАЧАЛО
# =========================================================

label chapter3:

    stop music
    call chapter_card("ГЛАВА 3") from _call_chapter_card_1

    call ch3_phone_setup from _call_ch3_phone_setup

    scene bg bedroom_night
    with fade

    play music "vecherdom.mp3" fadein 1.0

    show kirill shy at focus_center_bedroom
    with dissolve

    n "Спальня. Ночь."

    n "Кирилл сидит на кровати. Телефон лежит рядом, экран погас, но две надписи всё ещё стоят перед глазами. «Ты уверен, что сделал правильный выбор?» и «Они начинают понимать, что не должны понимать». Он повторяет вторую про себя и не может понять, было ли это предупреждением или угрозой."

    k "Это был сон. Просто сон. Завтра всё будет как обычно."

    n "Он ложится, но не засыпает. Лежит и смотрит в потолок. Потом всё-таки закрывает глаза."

    scene black
    with fade

    n "Утро."

    scene bg bedroom_night
    with fade

    show kirill shy at focus_center_bedroom
    with dissolve

    stop music
    n "Кирилл просыпается от того, что в комнате слишком тихо. За окном не шумят машины, соседи за стеной не включают музыку, даже часы не тикают. Он смотрит на телефон. Половина восьмого."

    n "Кирилл берёт телефон. Экран загорается сам."

    call phone_wake("", "Ты не должен был это увидеть. Пока.", 1.2, False) from _call_phone_wake

    n "Кирилл открывает журнал уведомлений. Там пусто."

    k "Ладно. Может, это вирус. Может, телефон глючит. Надо просто выйти из дома и проверить, как мир."

    n "Он одевается и выходит."

    scene bg street at bg_drift
    with fade

    play music "ytro.mp3" fadein 1.0

    show kirill shy at focus_center_university
    with dissolve

    n "Улица. Утро."

    n "По дороге в университет Кирилл замечает, что люди двигаются слишком ровно. Студент впереди него идёт по прямой линии, не сворачивая, и не смотрит по сторонам. Женщина на остановке трижды поправляет шарф одним и тем же движением. Кирилл останавливается и смотрит на неё. Она поправляет шарф четвёртый раз, точно так же, и идёт дальше."

    play sound "glitch1.mp3"
    scene bg street_glitch
    show layer master at my_strong_glitch
    with hpunch
    pause 1.0
    scene bg street at bg_drift
    show kirill shy at focus_center_university
    show layer master
    with Dissolve(0.2)
    stop sound

    k "Так. Значит, мне не показалось. Или показалось, но не только мне."

    scene bg corridor
    with dissolve

    play music "normal.mp3" fadeout 1.0 fadein 1.0

    show kirill shy at leftchar_corridor
    with dissolve

    n "Университет. Коридор."

    n "Кирилл останавливается у окна. Двое парней разговаривают."

    show paren1 at leftchar_corridor
    show paren2 at rightchar_corridor

    pb1 "Ну ты понял, да?"
    pb2 "Понял."

    call glitch_fx(0.4) from _call_glitch_fx_8

    pb1 "Ну ты понял, да?"
    pb2 "Понял."

    n "После второго повтора парни замолкают, одновременно поворачиваются и уходят в разные стороны."

    k "Это уже не вирус. Вирусы так не делают."


    if last_date == "Карина":
        jump ch3_karina
    elif last_date == "Вика":
        jump ch3_vika
    else:
        jump ch3_azalia

# =========================================================
# ВЕТКА КАРИНЫ (ГЛАВА 3)
# =========================================================

label ch3_karina:

    $ h = ka
    $ others = "Вика и Азалия"

    scene bg corridor
    with dissolve

    show kirill shy at leftchar_corridor
    show karina normal at rightchar_corridor
    with dissolve

    n "Коридор. Утро."

    n "Карина стоит у стены с папкой в руках. Она выглядит так, будто не спала."

    k "Ты в порядке?"

    ka "Не очень. Я всю ночь думала."

    k "О чём?"

    ka "О том, что я тебе сказала. Что это не свидание, а потом сказала, что соврала. Я обычно так не делаю. Я обычно сначала думаю, потом говорю. А тут наоборот."

    k "И что ты решила?"

    ka "Что мне не стыдно. И это меня пугает."

    n "Она смотрит на него."

    ka "Слушай, у меня сегодня дел на полдня. Хочешь, пойдём вместе? Мне надо в библиотеку, потом в серверную. Будет скучно, но зато мы сможем поговорить нормально, а не в коридоре между парами."

    menu:
        "Согласиться":
            $ choice_3_1 = "Согласиться"

            k "Пойдём. Мне всё равно нечем заняться."

            ka "Вот и отлично. Только предупреждаю: я буду молчать, когда работаю. Это не значит, что я злюсь. Это значит, что я думаю."

            k "Я запомню."

    n "Они идут в библиотеку. По дороге Карина молчит, но не напряжённо, а спокойно. Кирилл тоже молчит. Это молчание не давит."

    ka "Знаешь, что странно? С тобой можно молчать, и это не неловко. Обычно я заполняю паузы, потому что думаю, что если я молчу, люди решат, что мне с ними скучно."

    k "А сейчас?"

    ka "А сейчас я не думаю. Просто иду."

    scene bg library_dim
    with fade

    play music "bibl.mp3" fadeout 1.0 fadein 1.0

    show karina glasses at rightchar_library
    show kirill shy at focus_left_library
    with dissolve

    n "Библиотека. День."

    n "Они садятся за стол. Карина раскладывает методички, Кирилл садится напротив."

    ka "Ты можешь просто сидеть. Правда. Если хочешь, возьми какую-нибудь книгу."

    k "Я лучше посмотрю, как ты работаешь."

    ka "Это скучно."

    k "Мне не скучно."

    n "Карина поднимает на него глаза, но ничего не говорит. Она улыбается и возвращается к методичкам."

    n "Некоторое время слышен только шелест страниц. Потом Карина откладывает ручку."

    ka "Слушай, я хочу тебе кое-что рассказать. Только это будет странно."

    k "Рассказывай."

    ka "Я иногда вижу вещи, которых нет. Ну, не так, как в кино. Просто вот я смотрю на человека, а он на секунду как будто исчезает. Или свет мигает. Или я делаю что-то, а потом понимаю, что не помню, как начала."

    k "И давно это?"

    ka "С первого дня. Я думала, это от недосыпа. Потом думала, что схожу с ума. Потом решила, что если я буду всё держать под контролем, это пройдёт. Но не проходит."

    k "Я тоже это вижу."

    n "Карина поднимает на него глаза."

    ka "Ты серьёзно?"

    k "Серьёзно. Сегодня утром я видел, как двое парней разговаривали, а потом разговор повторился слово в слово. Как будто кто-то нажал перемотку."

    ka "И ты не думаешь, что мы оба сошли с ума?"

    k "Думаю. Но вдвоём это уже не так страшно."

    n "Она улыбается впервые за день."

    ka "Знаешь, я всегда думала, что если я расскажу кому-то про это, меня отправят к врачу. А ты просто сказал, что тоже видишь. И всё."

    k "А что ещё сказать?"

    ka "Ничего. Просто спасибо."

    call fx_freeze_start from _call_fx_freeze_start
    n "Внезапно все, кто был в библиотеке, одновременно замирают. Девушка за соседним столом застывает с поднятой рукой. Парень у стеллажа застывает с книгой в руках. Звуки обрываются."

    pause 1.5
    call fx_freeze_end(0.9) from _call_fx_freeze_end
    play music "bibl.mp3" fadein 1.0

    n "На секунду становится абсолютно тихо. Потом всё возвращается: люди продолжают двигаться, звуки возвращаются. Карина тоже это замечает."

    k "Карина."

    ka "Что?"

    k "Все замерли. Одновременно. Девушка за столом, парень у стеллажа, все."

    ka "Я видела. И ты видел. Значит, мы оба не сошли с ума."

    k "Или сошли оба."

    ka "Это было как будто кто-то нажал паузу. И забыл нажать ещё раз."

    k "И это страшнее."

    ka "Да. Это страшнее."

    k "Может, пойдём отсюда?"

    ka "Пойдём. Мне надо ещё в серверную заглянуть, проверить логи. Ты со мной?"

    k "Конечно."

    n "Они собирают вещи и выходят из библиотеки. По дороге Карина молчит, но не напряжённо. Она иногда смотрит на Кирилла, потом отводит глаза."

    ka "Знаешь, я рада, что ты со мной. Не потому что мне страшно. А потому что с тобой проще."

    k "Я тоже рад."

    scene bg server
    with dissolve

    play music "normal.mp3" fadeout 1.0 fadein 1.0

    show karina normal at karina_server
    show kirill shy at kirill_server
    with dissolve

    n "Серверная."

    n "Они заходят в серверную. Карина садится за стол, открывает ноутбук."

    ka "Слушай. Я хочу тебе кое-что сказать, но не знаю, как."

    k "Как есть, так и скажи."

    ka "Я не хочу быть одна в этом. Я не хочу быть единственной, кто всё держит. Я устала. И ты единственный, кому я могу это сказать."

    k "Ты не одна."

    ka "Пока. А что будет завтра?"

    k "Не знаю. Но я не собираюсь исчезать."

    n "Она долго молчит."

    ka "Хорошо. Тогда давай договоримся: если что-то случится, ты мне скажешь. Даже если это будет странно. Даже если я не поверю."

    k "Договорились."

    play sound "glitch1.mp3"
    scene bg server_cracked
    show karina normal at karina_server
    show kirill shy at kirill_server
    with hpunch

    n "Внезапно стена за спиной Карины идёт трещинами. Текстуры проваливаются, как будто кто-то стёр часть картинки. Из образовавшейся дыры сыпятся пиксели — квадратики разных цветов, которые падают вниз и исчезают, не долетая до пола."

    show screen pixel_rain
    call glitch_fx(1.2, False, 3) from _call_glitch_fx_9
    hide screen pixel_rain

    scene bg server
    show karina normal at karina_server
    show kirill shy at kirill_server
    with Dissolve(0.25)

    n "Через секунду стена возвращается на место. Карина этого не замечает. Кирилл замечает."

    k "Карина."

    ka "Что?"

    k "Твоя стена. Она только что..."

    ka "Что она?"

    k "Она рассыпалась. Пикселями. Я видел."

    n "Карина оборачивается и смотрит на стену. Стена как стена."

    ka "Я ничего не вижу."

    k "Я знаю. Но я видел."

    ka "Ты уверен?"

    k "Уверен. Она рассыпалась, и из неё сыпались квадратики. А потом всё вернулось."

    n "Карина долго молчит."

    ka "Знаешь, что самое странное? Я тебе верю. Хотя должна думать, что ты сошёл с ума."

    k "Я тоже думал, что сошёл. Но это происходит не только со мной."

    ka "Тогда что это?"

    k "Не знаю. Но, кажется, кто-то хочет, чтобы мы это заметили."

    n "Карина смотрит на стену, потом на Кирилла, и в её глазах впервые за вечер появляется страх."

    ka "Мне это не нравится."

    menu:
        "Искать ответы вместе":
            $ choice_3_2a = "Вместе"

            k "Нам нужно понять, что происходит. И я думаю, начать надо с того, что мы видели."

            ka "Согласна. Тогда давай начнём с того, кто мог это сделать. Я могу проверить, кто заходил сюда. Ты можешь проверить коридор. Вместе мы найдём больше, чем поодиночке."

            k "Хорошо."

            ka "Знаешь, что странно? Я не боюсь. Ну, то есть боюсь, но не так, как должна. Мне кажется, что если мы начнём искать, мы найдём что-то, что всё объяснит."

            k "А если не найдём?"

            ka "Тогда хотя бы попробуем."

        "Быть осторожнее":
            $ choice_3_2a = "Осторожно"

            k "Может, не стоит лезть. Пока мы не поймём, что происходит, лучше быть осторожнее."

            ka "Ты прав. Давай не будем торопиться."

            n "Она кивает, но в её голосе слышно разочарование. Она хотела действовать."

            k "Ты расстроилась."

            ka "Немного. Я привыкла решать проблемы, а не ждать, пока они решатся сами."

            k "Иногда ждать — тоже решение."

            ka "Иногда. Но не всегда."

            n "Она смотрит на стену в трещинах."

            ka "Ладно. Тогда я хотя бы посмотрю, что смогу. Просто на всякий случай."

        "Ничего не говорить, разобраться самому":
            $ choice_3_2a = "Сам"

            k "Ничего. Просто подожди здесь."

            ka "Ты куда?"

            k "Проверю коридор. Может, кто-то был рядом."

            ka "Хорошо. Только осторожно."

            hide kirill
            with dissolve

            n "Кирилл выходит в коридор. Там пусто. Он идёт до конца, заглядывает в каждую дверь, но ничего не находит."

            scene bg server_cracked at altered_room
            show karina normal at karina_server
            show kirill shy at kirill_server
            with dissolve

            n "Когда он возвращается, серверная выглядит иначе: столы стоят не там, где стояли, стулья перевёрнуты, часть стены в трещинах."

            k "Карина."

            ka "Что?"

            k "Комната. Она изменилась. Пока меня не было."

            n "Карина оборачивается и смотрит по сторонам."

            ka "Я ничего не замечала. Я сидела и смотрела в монитор."

            k "А теперь посмотри."

            n "Она смотрит. Столы не там. Стулья перевёрнуты. Стена в трещинах."

            ka "Это было не так."

            k "Знаю."

            ka "Кто-то был здесь, пока ты выходил."

            k "Значит, был."

    jump ch3_finale

# =========================================================
# ВЕТКА ВИКИ (ГЛАВА 3)
# =========================================================

label ch3_vika:

    $ h = vi
    $ others = "Карина и Азалия"

    scene bg corridor
    with dissolve

    show kirill shy at leftchar_corridor
    show vika smile at rightchar_corridor
    with dissolve

    n "Коридор. Утро."

    n "Вика стоит у стены, смотрит в телефон, но не листает. Просто держит."

    k "Ты в порядке?"

    vi "Не знаю. Я всю ночь не спала."

    k "Из-за вечеринки?"

    vi "Из-за того, что я тебе сказала. Про то, что устала быть весёлой. Я обычно такое не говорю. Я обычно шучу и перевожу всё в шутку. А тут не перевела."

    k "И как?"

    vi "Странно. Как будто я сняла маску, а под ней ещё одна маска. И я не знаю, какая из них настоящая."

    n "Она смотрит на него."

    vi "Слушай, у меня сегодня дела. Хочешь, пойдём вместе? Мне надо зайти в коворкинг, потом в одно место. Будет не скучно. Ну, или скучно, но по-другому."

    menu:
        "Согласиться":
            $ choice_3_1 = "Согласиться"

            k "Пойдём."

            vi "Отлично. Только не удивляйся, если я буду странной. Я сегодня сама не своя."

            k "Я тоже."

            vi "Вот и договорились. Два странных человека идут по коридору."

    n "Они идут в коворкинг. По дороге Вика молчит, но не напряжённо. Она иногда смотрит на Кирилла, потом отводит глаза."

    scene bg coworking_crowd
    with fade

    play music "kovorking.mp3" fadeout 1.0 fadein 1.0

    show vika smile at vika_crowd
    show kirill shy at kirill_crowd
    with dissolve

    n "Коворкинг. День."

    n "Они сидят в коворкинге. Вика что-то печатает в телефоне, потом откладывает его."

    vi "Слушай, я хочу тебе кое-что рассказать. Только не смейся."

    k "Не буду."

    vi "Я иногда вижу вещи, которых нет. Ну, не вещи. Людей. Вот я смотрю на человека, а он на секунду как будто замирает. Или улыбается слишком долго. Или говорит одно и то же два раза."

    k "И давно это?"

    vi "С первого дня. Я думала, это от недосыпа. Потом думала, что это от стресса. Потом решила, что если я буду всё время шутить и улыбаться, это пройдёт. Но не проходит."

    k "Я тоже это вижу."

    n "Вика смотрит на него."

    vi "Ты серьёзно?"

    k "Серьёзно. Сегодня утром я видел, как двое парней разговаривали, а потом разговор повторился слово в слово."

    vi "И ты не думаешь, что мы оба сошли с ума?"

    k "Думаю. Но вдвоём это уже не так страшно."

    n "Вика улыбается, но не той улыбкой, что обычно."

    vi "Знаешь, я всегда думала, что если я расскажу кому-то про это, меня отправят к врачу. А ты просто сказал, что тоже видишь. И всё."

    k "А что ещё сказать?"

    vi "Ничего. Просто спасибо."

    stop music
    hide vika
    hide kirill
    show bg coworking_frozen
    with Dissolve(0.15)

    n "Внезапно все, кто был в коворкинге, одновременно замирают. Музыка, которая играла фоном, обрывается."

    pause 1.5
    call glitch_fx(0.9, False, 3) from _call_glitch_fx_10

    show bg coworking_crowd
    show vika smile at vika_crowd
    show kirill shy at kirill_crowd
    with Dissolve(0.3)
    play music "kovorking.mp3" fadein 1.0

    n "На секунду становится абсолютно тихо. Потом всё возвращается: люди продолжают двигаться, музыка возвращается. Вика этого не замечает. Кирилл замечает."

    k "Ты видела?"

    vi "Что?"

    k "Все замерли. Одновременно."

    vi "Я не заметила. Наверное, я тоже замерла."

    n "Она смотрит на него."

    vi "А почему ты не замер?"

    k "Не знаю."

    vi "Значит, ты не такой, как они. И я, наверное, тоже. Потому что я сейчас говорю с тобой, а не смотрю в никуда."

    k "Что теперь?"

    vi "Теперь у меня ещё одно место. Клуб «Космос». Мне надо туда зайти, проверить, как всё готово к вечеринке. Пойдём вместе? Будет не скучно."

    k "Пойдём."

    n "Они выходят из коворкинга и идут в клуб. По дороге Вика молчит, но не напряжённо."

    vi "Знаешь, я редко кого зову с собой. Но с тобой проще."

    k "Я тоже рад."

    scene bg club
    with fade

    play music "<from 30>klub.mp3" fadeout 1.0 fadein 1.0

    show vika smile at centerchar_club
    show kirill shy at rightchar_club
    with dissolve

    n "Клуб «Космос»."

    n "Они заходят в клуб. Вика садится за столик в углу."

    vi "Слушай. Я хочу тебе кое-что сказать, но не знаю, как."

    k "Как есть, так и скажи."

    vi "Я не хочу быть одна в этом. Я не хочу быть единственной, кто всё время шутит, чтобы никто не заметил, что ей страшно. И ты единственный, кому я могу это сказать."

    k "Ты не одна."

    vi "Пока. А что будет завтра?"

    k "Не знаю. Но я не собираюсь исчезать."

    n "Она долго молчит."

    vi "Хорошо. Тогда давай договоримся: если что-то случится, ты мне скажешь. Даже если это будет странно. Даже если я не поверю."

    k "Договорились."

    stop music
    n "Музыка в клубе обрывается на середине. Полная тишина. Все, кто танцевал, на миг пропали."

    pause 1.5
    call glitch_fx(0.9, False, 3) from _call_glitch_fx_11
    play music "<from 40>klub.mp3" fadein 1.0

    n "Потом музыка возвращается. Вика смотрит на Кирилла."

    vi "Ты видел это?"

    k "Да, и слышал."

    vi "Музыка не должна обрываться. И куда все делись?"

    k "Я не знаю."

    vi "Что происходит?"

    k "Не знаю. Но, кажется, кто-то хочет, чтобы мы это заметили."

    menu:
        "Искать ответы вместе":
            $ choice_3_2a = "Вместе"

            k "Нам нужно понять, что происходит. И я думаю, начать надо с того, что мы видели."

            vi "Согласна. Тогда давай начнём с того, кто мог это сделать. Я могу проверить, кто был здесь вечером. Ты можешь проверить коридор. Вместе мы найдём больше, чем поодиночке."

            k "Хорошо."

            vi "Знаешь, что странно? Я не боюсь. Ну, то есть боюсь, но не так, как должна. Мне кажется, что если мы начнём искать, мы найдём что-то, что всё объяснит."

            k "А если не найдём?"

            vi "Тогда хотя бы попробуем."

        "Быть осторожнее":
            $ choice_3_2a = "Осторожно"

            k "Может, не стоит лезть. Пока мы не поймём, что происходит, лучше быть осторожнее."

            vi "Ты прав. Давай не будем торопиться."

            n "Она кивает, но в её голосе слышно разочарование."

            k "Ты расстроилась."

            vi "Немного. Я привыкла шутить и не думать о плохом. А тут не получается не думать."

            k "Иногда лучше не думать."

            vi "Иногда. Но не всегда."

        "Ничего не говорить, разобраться самому":
            $ choice_3_2a = "Сам"

            k "Ничего. Просто подожди здесь."

            vi "Ты куда?"

            k "Проверю коридор. Может, кто-то был рядом."

            vi "Хорошо. Только осторожно."

            hide kirill
            with dissolve

            n "Кирилл выходит в коридор. Там пусто. Он идёт до конца, заглядывает в каждую дверь, но ничего не находит."

            scene bg club at altered_room
            show vika smile at centerchar_club
            show kirill shy at rightchar_club
            with dissolve

            n "Когда он возвращается, клуб выглядит иначе: столики стоят не там, где стояли, стулья перевёрнуты, часть стены в трещинах."

            k "Вика."

            vi "Что?"

            k "Комната. Она изменилась. Пока меня не было."

            n "Вика оборачивается и смотрит по сторонам."

            vi "Я ничего не замечала. Я сидела и смотрела в телефон."

            k "А теперь посмотри."

            n "Она смотрит. Столики не там. Стулья перевёрнуты. Стена в трещинах."

            vi "Это было не так."

            k "Знаю."

            vi "Кто-то был здесь, пока ты выходил."

            k "Значит, был."

    jump ch3_finale

# =========================================================
# ВЕТКА АЗАЛИИ (ГЛАВА 3)
# =========================================================

label ch3_azalia:

    $ h = az
    $ others = "Карина и Вика"

    scene bg corridor
    with dissolve

    show kirill shy at leftchar_corridor
    show azalia normal at rightchar_corridor
    with dissolve

    n "Коридор. Утро."

    n "Азалия стоит у окна с книгой, но не читает."

    k "Ты в порядке?"

    az "Не знаю. Я всю ночь думала."

    k "О чём?"

    az "О том, что я тебе сказала. Про то, что мы внутри истории. Я обычно такое не говорю. Я обычно держу это при себе. А тут сказала."

    k "И как?"

    az "Странно. Как будто я открыла дверь, которую до этого держала закрытой. И не знаю, что за ней."

    n "Она смотрит на него."

    az "Слушай, у меня сегодня дела. Хочешь, пойдём вместе? Мне надо зайти в библиотеку, потом в чайную. Будет тихо. Ну, или не тихо, но по-другому."

    menu:
        "Согласиться":
            $ choice_3_1 = "Согласиться"

            k "Пойдём."

            az "Хорошо. Только предупреждаю: я буду молчать. Это не значит, что я злюсь. Это значит, что я думаю."

            k "Я запомню."

    n "Они идут в библиотеку. По дороге Азалия молчит, но не напряжённо. Она иногда смотрит на Кирилла, потом отводит глаза."

    scene bg library_dim
    with fade

    play music "bibl.mp3" fadeout 1.0 fadein 1.0

    show azalia normal at rightchar_library
    show kirill shy at focus_left_library
    with dissolve

    n "Библиотека. День."

    n "Они сидят в библиотеке. Азалия листает книгу, но не читает."

    az "Слушай, я хочу тебе кое-что рассказать. Только это будет странно."

    k "Рассказывай."

    az "Я иногда вижу вещи, которых нет. Ну, не так, как в кино. Просто вот я смотрю на человека, а он на секунду как будто исчезает. Или свет мигает. Или я делаю что-то, а потом понимаю, что не помню, как начала."

    k "И давно это?"

    az "С первого дня. Я думала, это от недосыпа. Потом думала, что схожу с ума. Потом решила, что если я буду сидеть в тишине, это пройдёт. Но не проходит."

    k "Я тоже это вижу."

    n "Азалия поднимает на него глаза."

    az "Ты серьёзно?"

    k "Серьёзно. Сегодня утром я видел, как двое парней разговаривали, а потом разговор повторился слово в слово. Как будто кто-то нажал перемотку."

    az "И ты не думаешь, что мы оба сошли с ума?"

    k "Думаю. Но вдвоём это уже не так страшно."

    n "Она улыбается впервые за день."

    az "Знаешь, я всегда думала, что если я расскажу кому-то про это, меня отправят к врачу. А ты просто сказал, что тоже видишь. И всё."

    k "А что ещё сказать?"

    az "Ничего. Просто спасибо."

    call fx_freeze_start from _call_fx_freeze_start_1
    n "Внезапно все, кто был в библиотеке, одновременно замирают. Девушка за соседним столом застывает с поднятой рукой. Парень у стеллажа застывает с книгой в руках. Звуки обрываются."

    pause 1.5
    call fx_freeze_end(0.9) from _call_fx_freeze_end_1
    play music "bibl.mp3" fadein 1.0

    n "На секунду становится абсолютно тихо. Потом всё возвращается: люди продолжают двигаться, звуки возвращаются. Азалия этого не замечает. Кирилл замечает."

    k "Азалия."

    az "Что?"

    k "Все замерли. Одновременно. Девушка за столом, парень у стеллажа, все."

    az "Я не заметила. Наверное, я тоже замерла."

    n "Она смотрит на него."

    az "А почему ты не замер?"

    k "Не знаю. Это было страшно. Может, пойдём отсюда?"

    az "Пойдём. Мне надо ещё в чайную зайти, проверить, как там дела. Ты со мной?"

    k "Конечно."

    n "Они собирают вещи и выходят из библиотеки. По дороге Азалия молчит, но не напряжённо."

    az "Знаешь, я редко кого зову с собой. Но с тобой проще."

    k "Я тоже рад."

    scene bg tea_shop
    with fade

    play music "azalya.mp3" fadeout 1.0 fadein 1.0

    show azalia smile at centerchar_tea
    show kirill shy at rightchar_tea
    with dissolve

    n "Чайная."

    n "Они заходят в чайную. Азалия садится за столик."

    az "Слушай. Я хочу тебе кое-что сказать, но не знаю, как."

    k "Как есть, так и скажи."

    az "Я не хочу быть одна в этом. Я не хочу быть единственной, кто всё время молчит, чтобы никто не заметил, что ей страшно. И ты единственный, кому я могу это сказать."

    k "Ты не одна."

    az "Пока. А что будет завтра?"

    k "Не знаю. Но я не собираюсь исчезать."

    n "Она долго молчит."

    az "Хорошо. Тогда давай договоримся: если что-то случится, ты мне скажешь. Даже если это будет странно. Даже если я не поверю."

    k "Договорились."

    stop music
    call lights_flicker(0.9) from _call_lights_flicker_4
    play sound "kniga_bistro_listat.mp3"
    scene black
    with vpunch
    n "Свет в чайной гаснет. Экран полностью чёрный. В темноте слышен звук, как будто кто-то листает страницы."
    pause 1.5
    stop sound

    scene bg tea_shop at altered_room
    show azalia normal at centerchar_tea
    show kirill shy at rightchar_tea
    with dissolve

    call glitch_fx(0.6) from _call_glitch_fx_12
    play music "azalya.mp3" fadein 1.0

    n "Свет возвращается. И чайная выглядит иначе: столы стоят не там, где стояли. Стулья перевёрнуты. На стенах нет картин, которые были раньше. Азалия сидит за тем же столом, но вокруг всё изменилось."

    az "Что это?"

    k "Ты видишь?"

    az "Вижу. Столы не там. Стулья перевёрнуты. Картин нет."

    k "Значит, это не только у меня."

    az "Это было не так. Когда мы входили, всё стояло на своих местах."

    k "Знаю. А теперь нет."

    n "Азалия медленно встаёт."

    az "Мне это не нравится."

    menu:
        "Искать ответы вместе":
            $ choice_3_2b = "Вместе"

            k "Нам нужно понять, что происходит. И я думаю, начать надо с того, что мы видели."

            az "Согласна. Тогда давай начнём с того, кто мог это сделать. Я могу проверить, кто заходил сюда. Ты можешь проверить коридор. Вместе мы найдём больше, чем поодиночке."

            k "Хорошо."

            az "Знаешь, что странно? Я не боюсь. Ну, то есть боюсь, но не так, как должна. Мне кажется, что если мы начнём искать, мы найдём что-то, что всё объяснит."

            k "А если не найдём?"

            az "Тогда хотя бы попробуем."

        "Быть осторожнее":
            $ choice_3_2b = "Осторожно"

            k "Может, не стоит лезть. Пока мы не поймём, что происходит, лучше быть осторожнее."

            az "Ты прав. Давай не будем торопиться."

            n "Она кивает, но в её голосе слышно разочарование."

            k "Ты расстроилась."

            az "Немного. Я привыкла молчать и не думать о плохом. А тут не получается не думать."

            k "Иногда лучше не думать."

            az "Иногда. Но не всегда."

        "Остаться и наблюдать":
            $ choice_3_2b = "Сам"

            k "Давай просто посидим и посмотрим. Может, оно вернётся."

            az "Думаешь, это поможет?"

            k "Не знаю. Но уходить не хочется."

            n "Они сидят в тишине. Ничего не происходит. Через некоторое время Азалия встаёт."

            az "Ладно. Тогда я хотя бы посмотрю, что смогу. Просто на всякий случай."

    jump ch3_finale

# =========================================================
# ФИНАЛ ГЛАВЫ 3 (ДЛЯ ВСЕХ ВЕТОК)
# =========================================================

label ch3_finale:

    stop music
    scene bg bedroom_night
    with fade

    play music "vecherdom.mp3" fadein 1.0

    show kirill shy at focus_center_bedroom
    with dissolve

    n "Ночь. Комната Кирилла."

    n "Кирилл возвращается домой. Он садится на кровать и смотрит на телефон."

    n "Телефон включается сам."

    call phone_wake("Неизвестный", "Ты сделал шаг. Теперь они знают, что ты знаешь.", 1.0, True) from _call_phone_wake_1

    $ phone.discussion.discussion("unknown_chat")
    $ phone.discussion.message(pc_unknown, "Ты сделал шаг. Теперь они знают, что ты знаешь.")
    $ phone.discussion.message(pc_unknown, "Завтра один из вас исчезнет.")
    $ phone.discussion.message(pc_unknown, "Выбери, кого спасти. Остальные забудут.")
    pause 2.5
    $ phone.discussion.end_discussion()
    hide screen phone
    with dissolve

    n "Сообщение держится на экране, пока Кирилл его не прочитает, и только потом исчезает."

    k "Один из нас. Значит, либо я, либо она."

    if last_date == "Карина":
        n "Он смотрит на имя Карины в контактах. Вспоминает: «Я не хочу быть единственной, кто всё держит. Я устала.»"
        k "Она всегда всё тянет одна. Даже когда уже нет сил. Пусть хотя бы раз кто-то спасёт её."
    elif last_date == "Вика":
        n "Он смотрит на имя Вики в контактах. Вспоминает: «Я буду помнить, что кто-то видел меня настоящую.»"
        k "Она всегда улыбается, даже когда ей страшно. Пусть хотя бы раз кто-то спасёт её."
    else:
        n "Он смотрит на имя Азалии в контактах. Вспоминает: «Я не хочу быть единственной, кто всё время молчит, чтобы никто не заметил, что ей страшно.»"
        k "Она всегда молчит, даже когда ей страшно. Пусть хотя бы раз кто-то спасёт её."

    n "Кирилл берёт телефон и открывает чат. Курсор мигает в пустой строке."

    show screen phone with dissolve
    $ phone.discussion.discussion("unknown_chat")

    $ ch3_pick = phone.discussion.choice(["Спасти " + h.name, "Отказаться выбирать"])

    if ch3_pick == 0:
        $ choice_3_3 = "Спасти"

        $ phone.discussion.message(pc_kirill, h.name + ".")
        pause 1.5
        $ phone.discussion.end_discussion()
        hide screen phone
        with dissolve

        n "Сообщение исчезает. Экран гаснет. Кирилл ложится, но не спит до утра."

        scene black
        with fade

        n "Утро."

        scene bg corridor
        with fade

        play music "normal.mp3" fadeout 1.0 fadein 1.0

        show kirill shy at leftchar_corridor
        if last_date == "Карина":
            show karina normal at rightchar_corridor
        elif last_date == "Вика":
            show vika smile at rightchar_corridor
        else:
            show azalia normal at rightchar_corridor
        with dissolve

        n "Кирилл приходит в университет. [h.name] стоит у стены, как вчера. Она выглядит так, будто не спала."

        k "Ты в порядке?"

        h "Не очень. Я всю ночь думала."

        k "О чём?"

        h "О том, что я тебе сказала. И о том, что ты не сказал."

        k "Что я не сказал?"

        h "Что ты выбрал меня."

        n "Кирилл замирает."

        k "Откуда ты знаешь?"

        h "Не знаю. Просто знаю. Как будто кто-то сказал мне это во сне."

        n "Она смотрит на него."

        h "Где [others]?"

        n "Кирилл оборачивается. В коридоре никого нет. Только они вдвоём."

        k "Я не знаю."

        h "Я тоже не знаю. Но я помню их. А они, кажется, не помнят меня."

    else:
        $ choice_3_3 = "Отказаться"

        $ phone.discussion.message(pc_kirill, "Я не буду выбирать.")
        pause 1.5
        $ phone.discussion.end_discussion()
        hide screen phone
        with dissolve

        n "Он кладёт телефон на стол. Сообщение остаётся на экране."

        scene black
        with fade

        n "Ночь."

        scene bg bedroom_night
        with fade

        show kirill shy at focus_center_bedroom
        with dissolve

        n "Кирилл лежит и смотрит в потолок. Телефон снова включается сам."

        call phone_wake("Неизвестный", "Тогда исчезнут все.", 1.0, True) from _call_phone_wake_2

        $ phone.discussion.discussion("unknown_chat")
        $ phone.discussion.message(pc_unknown, "Тогда исчезнут все.")
        $ phone.discussion.message(pc_unknown, "И ты будешь помнить их один.")
        pause 2.0

        stop music
        $ phone.discussion.end_discussion()
        call glitch_fx(0.6, True) from _call_glitch_fx_13
        hide screen phone
        with Dissolve(1.5)

        n "Потом экран гаснет и больше не включается."

        k "Нет. Нет, подожди."

        n "Он пытается включить телефон, но он не реагирует."

        scene black
        with fade

        n "Утро."

        scene bg corridor
        with fade

        play music "normal.mp3" fadein 1.0

        show kirill shy at centerchar_evening_corridor
        with dissolve

        n "Кирилл приходит в университет. Коридор пуст. Ни Карины, ни Вики, ни Азалии."

        n "Он достаёт телефон и открывает чат группы."

        show screen phone with dissolve
        $ phone.discussion.discussion("group_chat")
        $ phone.discussion.label("Новых сообщений нет", 0.5)
        pause 2.5
        $ phone.discussion.end_discussion()
        hide screen phone
        with dissolve

        n "В чате группы ни одного сообщения от них."

        k "Они исчезли. И я помню их один."

        n "Он садится на подоконник и смотрит в окно."

    jump chapter4

# =========================================================
# ГЛАВА 4 — ЯДРО (диспетчер веток)
# =========================================================

label chapter4:

    stop music
    call chapter_card("ГЛАВА 4", "Ядро") from _call_chapter_card_2
    call core_intro from _call_core_intro

    if choice_3_3 == "Спасти":
        if last_date == "Карина":
            jump ch4_karina
        elif last_date == "Вика":
            jump ch4_vika
        else:
            jump ch4_azalia
    else:
        jump ch4_alone

label ch4_karina:
    centered "{size=50}Продолжение следует...{/size}"
    return

label ch4_vika:
    centered "{size=50}Продолжение следует...{/size}"
    return

label ch4_azalia:
    centered "{size=50}Продолжение следует...{/size}"
    return

label ch4_alone:
    centered "{size=50}Продолжение следует...{/size}"
    return

# =========================================================
# ЗАСТАВКА «ЯДРО» (атмосферная, без реплик)
# =========================================================
label core_intro:

    scene bg core_dark
    show screen fx_vignette(0.8)
    with Dissolve(1.2)
    pause 2.0

    play sound "glitch1.mp3"
    scene bg core_glow
    show layer master at my_strong_glitch
    with hpunch
    pause 0.7
    show layer master
    stop sound
    pause 1.2

    play sound "ydar.mp3"
    scene bg core_breach
    show screen fx_flash("#ffd9a0", 0.5)
    with vpunch
    pause 2.2

    play sound "block.mp3"
    scene bg core_online
    show screen fx_flash("#cfe0ff", 0.8)
    hide screen fx_vignette
    with Dissolve(0.3)
    pause 3.0

    scene black
    with Dissolve(1.0)
    window show
    return