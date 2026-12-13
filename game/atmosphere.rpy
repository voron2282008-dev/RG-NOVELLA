# Улица и разовые звуки используют один регулятор, но не прерывают друг друга.
init python:
    renpy.music.register_channel("ambience", mixer="sfx", loop=True)
    renpy.music.register_channel("pulse", mixer="sfx", loop=True)
    renpy.music.register_channel("foley", mixer="sfx", loop=False)
    renpy.music.register_channel("alerts", mixer="sfx", loop=False)
    config.main_menu_stop_channels.extend(["ambience", "pulse", "foley", "alerts"])

define audio.winter_wind = "audio/sfx/winter_gusts.wav"
define audio.railway = "audio/sfx/rail_rhythm.wav"
define audio.footsteps = "audio/sfx/snow_steps.wav"
define audio.dacha_song = "audio/music/dachamusic.mp3"
define audio.wood_creak = "audio/sfx/timber.wav"
define audio.distant_bark = "audio/sfx/yard_distance.wav"
define audio.train_pass = "audio/sfx/passing_train.wav"
define audio.heartbeat = "audio/sfx/pulse.wav"

# Меняется громкость канала, а не пользовательская настройка микшера.
init python:
    # Старые сохранения могут восстановить зацикленный фоновый трек.
    def stop_legacy_score():
        if renpy.music.get_playing(channel="music") == "audio/music/Music.mp3":
            renpy.music.stop(channel="music", fadeout=0)

    config.after_load_callbacks.append(stop_legacy_score)

    def jar_tension(active):
        renpy.music.set_volume(.24 if active else 1.0, delay=.65 if active else 1.8, channel="music")
        if not active:
            renpy.music.stop(channel="pulse", fadeout=.75)

    def yar_lens(trans, st, at):
        if not _preferences.transitions or renpy.is_skipping():
            trans.zoom, trans.xoffset, trans.blur = 1.0, 0, 0.0
            return .1
        # Небольшой запас по краям позволяет панорамировать без чёрных полос.
        trans.zoom = 1.026 + .035 * (1 - math.cos(st * .16)) / 2
        trans.xoffset += (yar_pan - trans.xoffset) * .115
        depth = 4.5 if yar_close else (1.25 if yar_speaker else 0.0)
        delta = depth - (trans.blur or 0)
        trans.blur = depth if abs(delta) < .04 else (trans.blur or 0) + delta * .18
        return 1.0 / 30

transform jar_camera:
    align (.5, .5)
    subpixel True
    function yar_lens

transform yar_lamp(x, y, diameter):
    pos (x, y)
    anchor (.5, .5)
    xysize (diameter, diameter)
    blend "add"
    alpha .11
    block:
        ease 1.8 alpha .17
        ease .14 alpha .10
        ease .28 alpha .15
        ease 2.4 alpha .09
        ease 1.6 alpha .14
        repeat

# Оба слоя снега остаются за персонажами и исчезают вместе с фоном.
init python:
    def lit_view(background, *lights):
        parts = [background]
        for x, y, diameter in lights:
            parts.append(At("gui/glow.png", yar_lamp(x, y, diameter)))
        return At(Fixed(*parts), jar_camera)

    def winter_view(background, *lights):
        flake = "gui/snowflake.png"
        return Fixed(
            lit_view(background, *lights),
            SnowBlossom(Transform(flake, zoom=.40, alpha=.62), count=125,
                        xspeed=(-32, -10), yspeed=(46, 86), fast=True),
            SnowBlossom(Transform(flake, zoom=.78, alpha=.78), count=38,
                        xspeed=(-65, -28), yspeed=(92, 152), fast=True))

image winter station = winter_view("stat1", (1027, 237, 320), (1600, 509, 175))
image winter road = winter_view("stat2", (1732, 307, 310))
image winter forest = winter_view("forestmt")
image winter dacha = winter_view("dacha_outside", (234, 368, 410), (600, 579, 155))
image winter home = winter_view("my_house")
image winter night = winter_view("dom_yanka_night_noleg")
image winter night_detail = winter_view("dom_yanka_night_withleg")
image winter police = winter_view("dom_yanka_day_withpolice")
image interior kitchen = lit_view("eat_with_tetya", (948, 221, 495), (918, 780, 295))
image interior dacha = lit_view("dacha_inside", (1460, 618, 640))

transform day_arrival:
    alpha 0.0
    yoffset 18
    easeout (.65 if _preferences.transitions else 0) alpha 1.0 yoffset 0

screen jar_day(title):
    add Solid("#040b16a8")
    add Solid("#04070c", ysize=110)
    add Solid("#04070c", ysize=110) yalign 1.0
    vbox:
        at day_arrival
        align (.5, .5)
        spacing 26
        text _("ПОСЁЛОК ЯР") size 26 kerning 9 xalign .5 color "#d7e3ef"
        text title size 84 bold True kerning 5 color gui.paper xalign .5
        add jar_highlight xysize (215, 15) xalign .5

label jar_morning(title):
    $ renpy.dynamic("quick_menu")
    $ quick_menu = False
    $ jar_tension(False)
    play ambience winter_wind fadein .8 volume .34 if_changed
    scene winter road
    show screen jar_day(title)
    with Dissolve(.48)
    pause 1.85
    hide screen jar_day
    stop ambience fadeout 1.0
    return
