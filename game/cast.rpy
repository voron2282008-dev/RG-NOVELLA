# Координаты глаз и рта на оригинальных спрайтах, фаза дыхания.
define yar_faces = {
    "danya":   (418, 174, 416, 229, .4),
    "dima":    (429, 230, 430, 281, 1.6),
    "ilya":    (419, 173, 418, 229, 2.4),
    "kobelev": (415, 184, 415, 230, 1.1),
    "kolya":   (415, 165, 412, 213, 1.8),
    "sasha":   (350, 206, 370, 257, 2.8),
    "tanya":   (497, 205, 495, 254, .7),
}

default yar_speaker = None
default yar_pan = 0
default yar_close = False
define expression_change = Dissolve(.18)

transform yar_blink(phase):
    alpha 0.0
    pause (1.5 + phase)
    block:
        linear .055 alpha 1.0
        pause .055
        linear .075 alpha 0.0
        pause (3.4 + phase * .27)
        repeat

transform yar_exhale(phase, direction):
    subpixel True
    alpha 0.0
    anchor (.5, .5)
    pause phase
    block:
        offset (direction * 8, 0) zoom .08
        easeout .42 offset (direction * 35, -7) zoom .37 alpha .56
        easein 1.04 offset (direction * 82, -50) zoom .78 alpha 0.0
        pause (2.1 + phase * .22)
        repeat

init python:
    import math

    # В Git каталог называется Persons, у части локальных копий — persons.
    yar_portraits = {path.rsplit("/", 1)[1]: path for path in renpy.list_files()
                     if path.lower().startswith("images/persons/")}

    def yar_portrait(actor):
        return yar_portraits[actor + "neutral.png"]

    def yar_dialogue(event, actor=None, **kwargs):
        global yar_speaker, yar_pan
        if event != "begin":
            return
        if yar_chat and actor and actor != "kolya":
            phone_alert()
        positions = renpy.get_at_list(actor + "neutral") if actor else None
        yar_speaker = actor if positions else None
        yar_pan = 0
        if positions:
            if left_no_legs in positions:
                yar_pan = 16
            elif right_no_legs in positions:
                yar_pan = -16

    config.all_character_callbacks.append(yar_dialogue)

    def yar_presence(actor, phase, trans, st, at):
        # Один плавный коэффициент управляет и приближением, и светом.
        motion = _preferences.transitions and not renpy.is_skipping()
        target = 1 if actor == yar_speaker else (-1 if yar_speaker else 0)
        previous = ((trans.zoom or 1.0) - 1.0) / .018
        amount = previous + (target - previous) * (.22 if motion else 1.0)
        trans.zoom = 1.0 + .018 * amount
        trans.yzoom = 1.0 + (.0023 * math.sin(at * 1.65 + phase) if motion else 0)
        trans.matrixcolor = BrightnessMatrix(amount * (.035 if amount > 0 else .115))
        return 1.0 / 30

    def yar_actor(actor, mood):
        x, y, mouth_x, mouth_y, phase = yar_faces[actor]
        width = 960 if actor == "tanya" else 853
        folder = "gui/cast/" + actor + "/"
        parts = [yar_portrait(actor)]
        if actor == "kolya" and mood in ("smile", "angry"):
            # Два рисованных варианта Коли имеют собственную обрезку.
            origin, scale = ((260, 68), 1.19) if mood == "smile" else ((267, 42), 1.28)
            parts = [Transform("kolya " + mood, pos=origin, zoom=scale)]
        elif mood:
            parts.append(Transform(folder + mood + ".png", pos=(x-84, y-62)))
        parts.append(Transform(At(folder + "blink.png", yar_blink(phase)), pos=(x-84, y-62)))
        breath = At("gui/mist.png", yar_exhale(phase, -1 if actor == "sasha" else 1))
        parts.append(ConditionSwitch(
            "renpy.showing('winter') and _preferences.transitions",
            Transform(breath, pos=(mouth_x, mouth_y), anchor=(.5, .5)),
            "True", Null()))
        return Transform(Fixed(*parts, xysize=(width, 1280)), subpixel=True,
                         function=renpy.curry(yar_presence)(actor, phase))

    def yar_register_cast():
        for actor in yar_faces:
            for mood in ("", "smile", "tense", "sad", "angry", "scared", "surprise"):
                name = (actor + "neutral " + mood).strip()
                renpy.image(name, yar_actor(actor, mood))

init 5 python:
    yar_register_cast()

transform yar_push:
    align (.5, .32)
    subpixel True
    zoom 1.0
    ease (.76 if _preferences.transitions else 0) zoom 1.60

transform yar_pull:
    align (.5, .32)
    subpixel True
    ease (.48 if _preferences.transitions else 0) zoom 1.0

transform yar_shock:
    align (.5, .42)
    subpixel True
    easeout (.16 if _preferences.transitions else 0) blur 9.0 zoom 1.055
    easein (.70 if _preferences.transitions else 0) blur 0.0 zoom 1.0

transform yar_letterbox(edge):
    on show:
        yoffset edge
        easeout (.36 if _preferences.transitions else 0) yoffset 0
    on hide:
        easein (.26 if _preferences.transitions else 0) yoffset edge

screen yar_cinema():
    zorder -2
    add Solid("#030507", ysize=74) at yar_letterbox(-74)
    add Solid("#030507", ysize=74) yalign 1.0 at yar_letterbox(74)
