# =========================================================
# ФАЙЛ: night_terror_lite.rpy (ИСПРАВЛЕННЫЙ)
# =========================================================

################################################################################
## Night Terror Lite – free Ren'Py GUI theme 1.0.0
################################################################################

init offset = 1


################################################################################
## Colours and fonts (change them here)
################################################################################

define ntl_void_color = "#0B0A0C"
define ntl_ash_color = "#1B1719"
define ntl_bone_color = "#DCD3C4"
define ntl_fog_color = "#8C827A"
define ntl_crack_color = "#5C4F4B"
define ntl_blood_color = "#A8101A"
define ntl_ember_color = "#E8353D"

define ntl_font = "gui/night_terror_lite/fonts/SourceSerif4-Regular.ttf"
define ntl_italic_font = "gui/night_terror_lite/fonts/SourceSerif4-It.ttf"
define ntl_bold_font = "gui/night_terror_lite/fonts/SourceSerif4-Semibold.ttf"
define ntl_mono_font = "gui/night_terror_lite/fonts/IBMPlexMono-Regular.ttf"

define ntl_effects = True


################################################################################
## Helpers
################################################################################

init -1 python:

    if getattr(gui, "night_terror_kit", None):
        raise Exception("Night Terror Lite and the full Night Terror kit are both installed. "
            "Remove night_terror_lite.rpy and the folder gui/night_terror_lite/.")

    def ntl_S(n):
        return int(n * config.screen_width / 1920.0 + 0.5)

    def ntl_B(n):
        return max(1, int(n * (1.0 if config.screen_width >= 1600 else 1280.0 / 1920.0) + 0.5))

    def ntl_art(name, color, alpha=1.0):
        res = "1080" if config.screen_width >= 1600 else "720"
        path = "gui/night_terror_lite/%s/%s.png" % (res, name)
        if not renpy.loadable(path):
            raise Exception("Night Terror Lite: the image %s is missing." % path)
        return Transform(path, matrixcolor=TintMatrix(color), alpha=alpha)

    def ntl_frame(name, color, border, alpha=1.0, tile=False):
        b = [ntl_B(v) for v in border]
        return Frame(ntl_art(name, color, alpha), b[0], b[1], b[2], b[3], tile=tile)

    def ntl_panel(fill, line, big=False, fill_alpha=0.94):
        art, b = (("frame_fill", "frame_crack"), (60, 60, 60, 60)) if big else (("panel_fill", "panel_crack"), (40, 40, 40, 40))
        return Fixed(ntl_frame(art[0], fill, b, fill_alpha), ntl_frame(art[1], line, b))


init 3 python:
    for _f in (ntl_font, ntl_italic_font, ntl_bold_font, ntl_mono_font):
        if not renpy.loadable(_f):
            raise Exception("Night Terror Lite: the font %s is missing." % _f)


transform ntl_flicker:
    alpha 1.0
    block:
        alpha (0.35 if ntl_effects else 1.0)
        pause 0.05
        alpha 1.0
        pause 0.07
        alpha (0.6 if ntl_effects else 1.0)
        pause 0.04
        alpha 1.0
        pause 1.7
        repeat

transform ntl_title_fx:
    alpha 1.0 xoffset 0
    block:
        pause 2.6
        alpha (0.25 if ntl_effects else 1.0) xoffset (ntl_S(3) if ntl_effects else 0)
        pause 0.06
        alpha 1.0 xoffset 0
        pause 0.1
        alpha (0.5 if ntl_effects else 1.0)
        pause 0.05
        alpha 1.0
        pause 3.4
        repeat

transform ntl_grain:
    alpha (0.11 if ntl_effects else 0.0)
    block:
        xoffset 0 yoffset 0
        pause 0.07
        xoffset -ntl_S(97) yoffset -ntl_S(41)
        pause 0.07
        xoffset -ntl_S(23) yoffset -ntl_S(133)
        pause 0.07
        xoffset -ntl_S(151) yoffset -ntl_S(77)
        pause 0.07
        repeat

transform ntl_scratch_fx:
    alpha 0.0
    block:
        pause 1.9
        alpha (0.35 if ntl_effects else 0.0)
        pause 0.08
        alpha 0.0
        pause 3.3
        repeat


################################################################################
## Main menu
################################################################################

transform ntl_menu_bg_anim:
    "gui/main_menu.png"
    pause 12.0
    "gui/main_menu_creepy.png"
    pause 2.0
    "gui/main_menu.png"
    pause 6.0
    "gui/main_menu_creepy.png"
    pause 2.0
    "gui/main_menu.png"
    pause 6.0
    "gui/main_menu_creepy.png"
    pause 2.0
    "gui/main_menu.png"
    pause 5.8
    "gui/main_menu_creepy.png"
    pause 2.0
    "gui/main_menu.png"
    pause 14.0
    "gui/main_menu_creepy.png"
    pause 2.0
    repeat

screen main_menu():

    tag menu

    on "show" action Play("music", "<from 20>menu.mp3", loop=True)
    on "hide" action Stop("music", fadeout=1.0)

    add ntl_menu_bg_anim
    
    add Transform(Frame(ntl_art("noise", ntl_bone_color), 0, 0, tile=True), xysize=(config.screen_width + ntl_S(160), config.screen_height + ntl_S(160))) at ntl_grain

    vbox:
        xpos ntl_S(150)
        ypos ntl_S(150)
        spacing ntl_S(6)
        text "LOVExe" style "ntl_title" at ntl_title_fx
        add ntl_art("title_scar", ntl_blood_color) xoffset -ntl_S(40)
        text "[config.version]" style "ntl_version"

    vbox:
        style_prefix "ntl_nav"
        xpos ntl_S(160)
        ypos ntl_S(540)
        spacing ntl_S(4)

        textbutton _("Начать") action Start()
        textbutton _("Загрузить") action ShowMenu("load")
        textbutton _("Настройки") action ShowMenu("preferences")
        textbutton _("Об игре") action ShowMenu("about")
        if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):
            textbutton _("Помощь") action ShowMenu("help")
        if renpy.variant("pc"):
            textbutton _("Выход") action Quit(confirm=not main_menu)

style ntl_title is default:
    font ntl_bold_font
    size ntl_S(150)
    color ntl_ember_color

style ntl_version is default:
    font ntl_mono_font
    size ntl_S(22)
    color ntl_fog_color
    left_padding ntl_S(8)

style ntl_nav_button is default:
    xminimum ntl_S(320)
    ysize ntl_S(56)
    padding (ntl_S(28), ntl_S(2), ntl_S(28), ntl_S(4))
    hover_background At(ntl_frame("slash", ntl_blood_color, (40, 0, 40, 0), 0.9), ntl_flicker)

style ntl_nav_button_text is default:
    font ntl_font
    size ntl_S(36)
    idle_color ntl_fog_color
    hover_color ntl_ember_color
    insensitive_color Color(ntl_fog_color, alpha=0.45)
    yalign 0.5


################################################################################
## Say screen (Диалоговое окно)
################################################################################

## Высота текстового окна уменьшена с 380 до 300 пикселей
define ntl_textbox_height = 300

screen say(who, what):

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "ntl_namebox"
                text who id "who"

        text what id "what"

    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0


style window:
    xfill True
    xalign 0.5
    yalign 1.0
    ysize ntl_S(ntl_textbox_height)
    background Fixed(
        Solid(ntl_ash_color),
        ntl_frame("frame_crack", ntl_crack_color, (60, 60, 60, 60)),
        Solid(ntl_blood_color, ysize=ntl_B(3)))

style ntl_namebox is default:
    xpos ntl_S(150)
    ypos ntl_S(-34)
    padding (ntl_S(30), ntl_S(8), ntl_S(64), ntl_S(12))
    background ntl_frame("tag", ntl_blood_color, (24, 12, 48, 12))

style say_label:
    font ntl_bold_font
    size ntl_S(32)
    color ntl_bone_color
    yalign 0.5

style say_dialogue:
    font ntl_font
    size ntl_S(34)
    color ntl_bone_color
    xpos ntl_S(150)
    xsize ntl_S(1620)
    ypos ntl_S(70)
    line_spacing ntl_S(6)
    adjust_spacing False


################################################################################
## Choice screen
################################################################################

screen choice(items):
    style_prefix "ntl_choice"

    vbox:
        for i in items:
            textbutton i.caption action i.action

style ntl_choice_vbox is vbox:
    xalign 0.5
    ypos ntl_S(430)
    yanchor 0.5
    spacing ntl_S(22)

style ntl_choice_button is default:
    xsize ntl_S(1040)
    padding (ntl_S(48), ntl_S(26), ntl_S(48), ntl_S(26))
    background ntl_panel(ntl_ash_color, ntl_crack_color, False, 0.92)
    hover_background At(Fixed(ntl_frame("panel_fill", ntl_blood_color, (40, 40, 40, 40), 0.32), ntl_frame("panel_crack", ntl_ember_color, (40, 40, 40, 40))), ntl_flicker)

style ntl_choice_button_text is default:
    font ntl_font
    size ntl_S(34)
    idle_color ntl_bone_color
    hover_color ntl_ember_color
    insensitive_color Color(ntl_fog_color, alpha=0.45)
    xalign 0.5
    textalign 0.5
    layout "subtitle"


################################################################################
## Quick menu
################################################################################

screen quick_menu():

    zorder 100

    if quick_menu:

        hbox:
            style_prefix "ntl_quick"
            xalign 0.5
            yalign 1.0
            yoffset -ntl_S(16)
            spacing ntl_S(30)

            textbutton _("Back") action Rollback()
            textbutton _("History") action ShowMenu('history')
            textbutton _("Skip") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Auto") action Preference("auto-forward", "toggle")
            textbutton _("Save") action ShowMenu('save')
            textbutton _("Q.Save") action QuickSave()
            textbutton _("Q.Load") action QuickLoad()
            textbutton _("Prefs") action ShowMenu('preferences')

style ntl_quick_button is default:
    padding (ntl_S(8), ntl_S(4), ntl_S(8), ntl_S(10))
    hover_background At(ntl_frame("underline", ntl_ember_color, (12, 0, 12, 0)), ntl_flicker)

style ntl_quick_button_text is default:
    font ntl_mono_font
    size ntl_S(22)
    idle_color ntl_fog_color
    hover_color ntl_ember_color
    selected_color ntl_ember_color
    insensitive_color Color(ntl_fog_color, alpha=0.45)