# =========================================================
# ЭФФЕКТЫ: тряска текста, глитчи, вспышки, "замирание", заставки глав
# =========================================================

# ---------------------------------------------------------
# ТРЯСКА ТЕКСТА
# ---------------------------------------------------------

transform text_shake:
    linear 0.05 xoffset 2 yoffset -2
    linear 0.05 xoffset -2 yoffset 2
    linear 0.05 xoffset -1 yoffset 1
    linear 0.05 xoffset 1 yoffset -1
    repeat

transform char_shake(delay=0.0, amp=3):
    pause delay
    linear 0.04 xoffset amp yoffset (0 - amp)
    linear 0.04 xoffset (0 - amp) yoffset amp
    linear 0.04 xoffset (amp / 2) yoffset (amp / 2)
    linear 0.04 xoffset (0 - amp / 2) yoffset (0 - amp / 2)
    repeat

define broken = Character(None, what_transform=text_shake)

style shake_char:
    font "gui/night_terror_lite/fonts/SourceSerif4-Regular.ttf"
    size 34
    color "#DCD3C4"

init python:
    import random

    def shake_tag(tag, argument, contents):
        rv = []
        cur_color = None
        cur_size = 0

        for kind, text in contents:
            if kind == renpy.TEXT_TAG:
                if text.startswith("color="):
                    cur_color = text[len("color="):]
                elif text == "/color":
                    cur_color = None
                elif text.startswith("size="):
                    val = text[len("size="):]
                    try:
                        cur_size = int(val) if val[0] in "+-" else 0
                    except Exception:
                        cur_size = 0
                elif text == "/size":
                    cur_size = 0
                rv.append((kind, text))

            elif kind == renpy.TEXT_TEXT:
                for char in text:
                    if char == " ":
                        rv.append((renpy.TEXT_TEXT, char))
                    else:
                        props = {}
                        if cur_color:
                            props["color"] = cur_color
                        if cur_size:
                            props["size"] = 34 + cur_size
                        t = Text(char, style="shake_char", **props)
                        d = At(t, char_shake(random.uniform(0.0, 0.16), random.choice([2, 3, 4])))
                        rv.append((renpy.TEXT_DISPLAYABLE, d))
            else:
                rv.append((kind, text))
        return rv

    config.custom_text_tags["shake"] = shake_tag

    def _keep_window_after_load():
        renpy.store._window_auto = False

    config.after_load_callbacks.append(_keep_window_after_load)

transform shake_animation:
    linear 0.05 xoffset 3 yoffset -3
    linear 0.05 xoffset -3 yoffset 3
    linear 0.05 xoffset -2 yoffset 2
    linear 0.05 xoffset 2 yoffset -2
    repeat

# ---------------------------------------------------------
# ЭФФЕКТЫ НА СЛОЕ master
# ---------------------------------------------------------

transform bg_drift:
    zoom 1.0 xalign 0.5 yalign 0.5
    linear 22.0 zoom 1.045

transform bg_creep:
    zoom 1.0 xalign 0.5 yalign 0.5
    linear 9.0 zoom 1.09

transform fx_freeze:
    matrixcolor SaturationMatrix(1.0)
    linear 0.35 matrixcolor SaturationMatrix(0.0)

transform fx_invert:
    matrixcolor InvertMatrix(1.0)

transform fx_lights_flicker:
    matrixcolor BrightnessMatrix(0.0)
    block:
        linear 0.05 matrixcolor BrightnessMatrix(-0.45)
        linear 0.05 matrixcolor BrightnessMatrix(0.0)
        pause 0.12
        linear 0.04 matrixcolor BrightnessMatrix(-0.6)
        linear 0.07 matrixcolor BrightnessMatrix(0.0)
        pause 0.55
        repeat 3
    matrixcolor BrightnessMatrix(0.0)

transform fx_heartbeat:
    zoom 1.0 xalign 0.5 yalign 0.5
    block:
        easein 0.12 zoom 1.025
        easeout 0.2 zoom 1.0
        pause 0.15
        easein 0.12 zoom 1.018
        easeout 0.25 zoom 1.0
        pause 0.9
        repeat

transform phone_buzz:
    block:
        linear 0.04 xoffset 5 yoffset 2
        linear 0.04 xoffset -5 yoffset -2
        linear 0.04 xoffset 4 yoffset -1
        linear 0.04 xoffset -4 yoffset 1
        repeat 8
    xoffset 0 yoffset 0

# ---------------------------------------------------------
# ЭКРАНЫ-ЭФФЕКТЫ
# ---------------------------------------------------------

transform fx_flash_anim(t=0.3):
    alpha 1.0
    easeout t alpha 0.0

screen fx_flash(color="#ffffff", t=0.3):
    zorder 190
    add Solid(color) at fx_flash_anim(t)
    timer t action Hide("fx_flash")

transform fx_noise_anim:
    alpha 0.0
    linear 0.08 alpha 0.14
    linear 0.06 alpha 0.04
    linear 0.05 alpha 0.18
    linear 0.07 alpha 0.06
    repeat

screen fx_noise():
    zorder 180
    add Transform(Frame(ntl_art("noise", ntl_bone_color), 0, 0, tile=True), xysize=(1920 + 160, 1080 + 160)) at ntl_grain
    add Solid("#9fb4ff") at fx_noise_anim

screen fx_vignette(a=0.85):
    zorder 120
    add ntl_art("vignette", "#000000", a)

transform fx_tear_anim(y, d, w):
    xpos (0 - w) ypos y alpha 1.0
    linear d xpos (1920 + w) alpha 0.0

screen fx_tears():
    zorder 185
    $ tear_cols = ["#ff2a6d", "#05d9e8", "#ffffff", "#7b2cbf"]
    for i in range(9):
        add Solid(tear_cols[i % 4], xysize=(500 + (i * 137) % 700, 3 + (i % 3) * 4)) at fx_tear_anim((i * 197) % 1000, 0.18 + (i % 4) * 0.05, 900)
    timer 0.6 action Hide("fx_tears")

# ---------------------------------------------------------
# ОБЩИЕ ЛЕЙБЛЫ-ЭФФЕКТЫ
# ---------------------------------------------------------

label glitch_fx(t=1.0, on_phone=False, level=2):
    play audio "glitch1.mp3"
    if level >= 2:
        show screen fx_noise
    if level >= 3:
        show screen fx_tears
        show screen fx_flash("#ffffff", 0.25)
    if on_phone:
        show layer screens at my_strong_glitch
    else:
        show layer master at my_strong_glitch
    with vpunch
    pause (t * 0.5)
    if level >= 3:
        if on_phone:
            show layer screens at fx_invert
        else:
            show layer master at fx_invert
        pause 0.07
        if on_phone:
            show layer screens at my_strong_glitch
        else:
            show layer master at my_strong_glitch
    with hpunch
    pause (t * 0.5)
    hide screen fx_noise
    if on_phone:
        show layer screens
    else:
        show layer master
    stop audio
    return

label lights_flicker(t=1.6):
    show layer master at fx_lights_flicker
    pause t
    show layer master
    return

label fx_freeze_start:
    stop music fadeout 0.4
    show layer master at fx_freeze
    return

label fx_freeze_end(t=0.8):
    call glitch_fx(t, False, 3) from _call_glitch_fx
    show layer master
    return

# ---------------------------------------------------------
# ЗАСТАВКА ГЛАВЫ
# ---------------------------------------------------------

transform chapter_in:
    alpha 0.0 yoffset 24
    easein 0.9 alpha 1.0 yoffset 0

transform chapter_scar_in:
    xzoom 0.0 alpha 0.0
    pause 0.5
    easein 0.8 xzoom 1.0 alpha 1.0

screen chapter_title(title, sub=""):
    zorder 150
    vbox:
        xalign 0.5
        yalign 0.34
        spacing ntl_S(18)
        text title at chapter_in:
            font ntl_bold_font
            size ntl_S(110)
            color ntl_bone_color
            xalign 0.5
        add ntl_art("title_scar", ntl_blood_color) at chapter_scar_in xalign 0.5
        if sub:
            text sub at chapter_in:
                font ntl_italic_font
                size ntl_S(44)
                color ntl_fog_color
                xalign 0.5
                textalign 0.5

label chapter_card(title, sub="", t=3.2):
    scene black
    with fade
    window show
    show screen chapter_title(title, sub)
    pause t
    hide screen chapter_title
    with Dissolve(0.5)
    return