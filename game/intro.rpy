# Единая временная шкала: нажатие пропускает весь пролог, а не один кадр.
label splashscreen:
    scene black
    if _preferences.transitions and not renpy.is_skipping():
        play ambience winter_wind fadein .8 volume .22
        play foley "<from 1.8 to 7.0>audio/sfx/passing_train.wav" fadein .9 volume .20
        show screen yar_intro
        pause 5.2
        hide screen yar_intro
        stop ambience fadeout .28
        stop foley fadeout .28
    return

transform intro_studio:
    align (.5, 1.0)
    subpixel True
    matrixcolor SaturationMatrix(.27) * TintMatrix("#dce8ff")
    parallel:
        zoom 1.07
        easeout 2.45 zoom 1.0
    parallel:
        alpha 0.0
        easeout .50 alpha 1.0
        pause 1.38
        easein .57 alpha 0.0

transform intro_station:
    align (.5, .5)
    subpixel True
    alpha 0.0
    zoom 1.04
    pause 1.94
    parallel:
        ease .76 alpha 1.0
    parallel:
        easeout 3.26 zoom 1.115

transform intro_train_light:
    anchor (.5, .5)
    ypos .52
    xpos -.25
    xysize (1460, 660)
    blend "add"
    alpha 0.0
    pause 1.72
    parallel:
        linear 1.08 xpos 1.25
    parallel:
        easein .53 alpha .44
        easeout .55 alpha 0.0

transform intro_mark:
    align (.5, .5)
    subpixel True
    alpha 0.0
    zoom .61
    pause 2.37
    parallel:
        easeout .55 alpha 1.0
    parallel:
        easeout 2.83 zoom .69

transform intro_fade:
    alpha 0.0
    pause 4.68
    ease .52 alpha 1.0

screen yar_intro():
    zorder 150
    add "logo" at intro_studio
    fixed:
        at intro_station
        add "winter station"
        add Solid("#0309119c")
    add "gui/glow.png" at intro_train_light
    add "gui/title/shadows.png" at intro_mark
    add SnowBlossom(Transform("gui/snowflake.png", alpha=.52), count=46,
                    xspeed=(-130, -70), yspeed=(110, 190), fast=True)
    add Solid("#030507", ysize=74)
    add Solid("#030507", ysize=74) yalign 1.0
    add Solid("#000") at intro_fade

transform intro_carriage:
    align (.5, .5)
    subpixel True
    zoom 1.08
    alpha .28
    blur 7.0
    parallel:
        easeout (5.0 if _preferences.transitions else 0) blur 0.0 alpha .87
    parallel:
        easeout (16.0 if _preferences.transitions else 0) zoom 1.015
