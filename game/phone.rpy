# Реплики остаются обычными say: история, откат, пропуск и автопереход
# работают так же, как при разговоре вне телефона.
default yar_chat = None
default yar_messages = []

define yar_contacts = {"Саша": "sasha", "Дима": "dima", "Даня": "danya", "Коля": "kolya"}

init python:
    def open_chat(title):
        global yar_chat, yar_messages
        yar_chat = title
        yar_messages = []

    def remember_message(entry):
        if yar_chat and entry.kind == "adv":
            yar_messages.append((entry.who, entry.what))

    config.history_callbacks.append(remember_message)

    def phone_alert():
        if not renpy.is_skipping() and not renpy.in_rollback():
            renpy.music.play("audio/sfx/message.wav", channel="alerts", relative_volume=.24)
            if renpy.android:
                renpy.vibrate(.055)

    def contact_avatar(title):
        if title not in yar_contacts:
            return "gui/title/emblem.png"
        actor = yar_contacts[title]
        x, y = yar_faces[actor][:2]
        return Crop((x-114, y-112, 228, 228), yar_portrait(actor))

transform chat_arrive:
    alpha 0.0 yoffset 10
    pause (.32 if _preferences.transitions and not renpy.is_skipping() else 0)
    easeout (.14 if _preferences.transitions else 0) alpha 1.0 yoffset 0

transform chat_typing:
    alpha 1.0
    pause (.31 if _preferences.transitions and not renpy.is_skipping() else 0)
    alpha 0.0

screen phone_avatar(title, diameter):
    $ portrait = Composite((228, 228), (0, 0), Solid("#465266"), (0, 0), Transform(contact_avatar(title), xysize=(228, 228)))
    add AlphaMask(portrait, "gui/chat_circle.png") xysize (diameter, diameter)

screen message_bubble(sender, body, latest=False):
    $ mine = sender == "Коля"
    hbox:
        xalign (1.0 if mine else (0.0 if sender else 0.5))
        spacing 14
        if not mine and sender:
            use phone_avatar(sender, 58)
        frame:
            xmaximum 630
            background (Frame("gui/chat_out.png" if mine else "gui/chat_in.png", 22, 22) if sender else None)
            padding (24, 16)
            vbox:
                spacing 6
                if yar_chat == "РГ" and not mine and sender:
                    text sender size 24 bold True color "#ff8590"
                if latest:
                    # Character передаёт стиль say_dialogue через id "what".
                    text body id "what":
                        pos (0, 0)
                        anchor (0, 0)
                        xminimum 0
                        xmaximum 582
                        size 31
                        color gui.paper
                        outlines []
                        layout "subtitle"
                        slow_cps False
                else:
                    text body style "chat_text" slow_cps False substitute False

style chat_text is default:
    font gui.interface_text_font
    color gui.paper
    size 31
    line_spacing 2
    layout "subtitle"

screen phone_conversation(who=None, what=None, replies=None):
    add "phone_bed" blur 12.0 zoom 1.06 align (.5, .5)
    add Solid("#030711a8")
    frame:
        id "window"
        style "empty"
        background Frame("gui/chat_shell.png", 38, 38)
        xysize (842, 932)
        xalign .5
        ypos 31
        yanchor 0.0
        padding (38, 31)
        fixed:
            hbox:
                spacing 22
                use phone_avatar(yar_chat, 82)
                vbox:
                    spacing 4
                    text yar_chat size 36 bold True color gui.paper
                    text (_("Групповой чат") if yar_chat == "РГ" else _("Личные сообщения")) size 24 color gui.slate
            add Solid("#ffffff25", xysize=(766, 2)) ypos 103
            if replies:
                vbox:
                    align (.5, .32)
                    spacing 22
                    hbox:
                        xalign .5
                        spacing -12
                        for friend in ("Саша", "Дима", "Даня"):
                            use phone_avatar(friend, 106)
                    text _("Что написать в общий чат?") xalign .5 color gui.paper size 32
                vbox:
                    yalign 1.0
                    spacing 16
                    text _("Черновик") size 26 color gui.slate
                    frame:
                        background Frame("gui/chat_in.png", 22, 22)
                        xfill True
                        padding (24, 18)
                        hbox:
                            text _("Ребят…") size 34 color gui.paper
                            add Solid(gui.accent_color, xysize=(3, 37)) at delayed_blink(0, 1.0)
                    null height 20
                    for item in replies:
                        textbutton item.caption action item.action style "chat_reply"
            else:
                viewport:
                    ypos 117
                    ysize 680
                    yinitial 1.0
                    draggable True
                    mousewheel True
                    vbox:
                        xfill True
                        spacing 17
                        for sender, body in yar_messages:
                            use message_bubble(sender, body)
                        fixed:
                            yfit True
                            if who and who != "Коля":
                                text _("[who] печатает…") size 26 color gui.slate at chat_typing
                            vbox:
                                xfill True
                                at chat_arrive
                                use message_bubble(who, what, True)
                add Solid("#ffffff25", xysize=(766, 2)) ypos 816
                text _("Дальше") size 25 color gui.slate align (0.94, 1.0)
                add "gui/title/play.png" align (1.0, .996) xysize (24, 24)

style chat_reply is button:
    xsize 766
    yminimum 90
    padding (28, 18)
    background Frame("gui/chat_in.png", 22, 22)
    hover_background Frame("gui/chat_out.png", 22, 22)

style chat_reply_text is chat_text:
    align (.5, .5)
    textalign .5

screen phone_call():
    zorder -2
    add Solid("#040712c9")
    vbox:
        at jar_reveal
        xalign .5
        ypos 145
        spacing 22
        use phone_avatar("Саша", 228)
        text _("Саша") xalign .5 size 46 bold True
        text _("Разговор") xalign .5 size 28 color gui.slate
        hbox:
            xalign .5
            spacing 7
            for i in range(13):
                add Solid(gui.accent_color, xysize=(6, 12 + (i*19 % 37))) yalign .5 at delayed_blink(i*.05, .95)
