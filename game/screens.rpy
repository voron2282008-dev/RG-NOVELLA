################################################################################
## Инициализация
################################################################################

init offset = -1

define jar_brush = Transform("gui/title/stroke.png", matrixcolor=TintMatrix(gui.crimson))
define jar_highlight = Transform("gui/title/stroke.png", matrixcolor=TintMatrix("#eb3042"))
define jar_notice = Frame(Composite((12, 12), (0, 0), Solid(gui.ink), (0, 0), Solid(gui.crimson, xysize=(5, 12))), 6, 0, 1, 0)


################################################################################
## Стили
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    ysize gui.slider_size
    base_bar Frame("gui/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/slider/horizontal_[prefix_]thumb.png"

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/slider/vertical_[prefix_]thumb.png"


style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.png", gui.frame_borders, tile=gui.frame_tile)



################################################################################
## Внутриигровые экраны
################################################################################


## Экран разговора #############################################################
##
## Экран разговора используется для показа диалога игроку. Он использует два
## параметра — who и what — что, соответственно, имя говорящего персонажа и
## показываемый текст. (Параметр who может быть None, если имя не задано.)
##
## Этот экран должен создать displayable-элемент text с id "what", чтобы
## Ren'Py использовал его для отображения текста. Также здесь можно создать
## displayable-элементы с id "who" и id "window", чтобы применить к ним свойства
## стилей.
##
## https://www.renpy.org/doc/html/screen_special.html#say

transform notifi_anim:
    alpha 0.0
    xoffset 70
    on show:
        easein 0.4 alpha 1.0 xoffset 0
    on hide:
        easeout 0.35 alpha 0.0 xoffset 70

screen notifi(notifi):
    zorder 100

    frame at notifi_anim:
        xpos 0.98
        xanchor 1.0
        ypos 42
        background jar_notice
        padding (32, 19)

        hbox:
            spacing 18

            add "gui/title/play.png" xysize (24, 24) yalign 0.5

            text "[notifi]" style "notifi_text"

    timer 3.5 action Hide("notifi")

style notifi_text:
    font gui.interface_text_font
    size 34
    color gui.paper
    yalign 0.5

screen say(who, what):
    if yar_chat:
        use phone_conversation(who, what)
    else:
        use story_dialogue(who, what)

screen story_dialogue(who, what):

    window:
        id "window"

        add "gui/dialogue_fade.png" xysize (1920, gui.textbox_height + 160) yalign 1.0
        if who is not None:

            window:
                id "namebox"
                style "namebox"
                vbox:
                    spacing 5
                    text who.upper() id "who" style "say_label"
                    add jar_highlight xysize (104, 10)
        else:
            add jar_brush xpos gui.dialogue_xpos ypos 40 xysize (120, 12)

        text what id "what"

        add "gui/title/play.png":
            xysize (26, 26)
            xpos (gui.dialogue_xpos + gui.dialogue_width + 20)
            yalign 0.64
            at delayed_blink(0, 1.6)


    ## Если есть боковое изображение, показывает его поверх текста. Не
    ## показывается на варианте для мобильных устройств — мало места.
    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0


## Делает namebox доступным для стилизации через объект Character.
init python:
    config.character_id_prefixes.append('namebox')

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label


style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height

    background None

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ypos gui.name_ypos
    ysize gui.namebox_height

    background None
    padding (0, 0)

style say_label:
    properties gui.text_properties("name")
    color gui.paper
    bold True
    kerning 3
    outlines [(2, "#06090f99", 0, 2)]
    xalign gui.name_xalign
    yalign 0.5

style say_dialogue:
    properties gui.text_properties("dialogue")
    color gui.paper
    line_spacing 2
    outlines [(1, "#06090d88", 0, 1)]

    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos

    adjust_spacing False

## Экран ввода #################################################################
##
## Экран ввода используется, чтобы показывать renpy.input. Параметр prompt
## используется как заголовок окна.
##
## Этот экран должен создать displayable-элемент input с id "input", чтобы
## принимать различные параметры ввода.
##
## https://www.renpy.org/doc/html/screen_special.html#input

screen input(prompt):
    style_prefix "input"

    window:
        add "gui/dialogue_fade.png" xysize (1920, gui.textbox_height + 160) yalign 1.0

        vbox:
            xanchor gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos

            text prompt style "input_prompt"
            input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


## Экран выбора ################################################################
##
## Экран выбора используется, чтобы показывать внутриигровые выборы, создаваемые
## оператором menu. Единственный параметр items это список объектов, каждый с
## полями заголовка (caption) и действия (action).
##
## https://www.renpy.org/doc/html/screen_special.html#choice

screen choice(items):
    if yar_chat:
        use phone_conversation(replies=items)
    else:
        style_prefix "choice"
        add Solid("#03081166")
        vbox:
            at jar_reveal
            for i in items:
                textbutton i.caption action i.action at title_focus

transform jar_reveal:
    alpha 0.0
    yoffset 14
    easeout (.18 if _preferences.transitions else 0) alpha 1.0 yoffset 0

transform menu_arrive(distance, duration):
    subpixel True
    xoffset distance
    easeout (duration if _preferences.transitions else 0) xoffset 0


style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 0.5
    ypos 405
    yanchor 0.5

    spacing gui.choice_spacing

style choice_button is default:
    properties gui.button_properties("choice_button")
    background jar_notice
    hover_background Solid(gui.crimson)
    yminimum 104

style choice_button_text is default:
    properties gui.text_properties("choice_button")
    textalign 0.5
    yalign 0.5


## Экран быстрого меню #########################################################
##
## Быстрое меню показывается внутри игры, чтобы обеспечить лёгкий доступ к
## внеигровым меню.

screen quick_menu():

    ## Гарантирует, что оно появляется поверх других экранов.
    zorder 100

    if quick_menu:

        hbox:
            style_prefix "quick"
            style "quick_menu"

            textbutton _("Назад") action Rollback()
            textbutton _("Авто") action Preference("auto-forward", "toggle")
            textbutton _("Меню") action ShowMenu()


## Данный код гарантирует, что экран быстрого меню будет показан в игре в любое
## время, если только игрок не скроет интерфейс.
define config.overlay_screens += [ "quick_menu" ]

default quick_menu = True

style quick_menu is hbox
style quick_button is default
style quick_button_text is button_text

style quick_menu:
    xalign 0.5
    yalign 1.0
    yoffset -6
    spacing 4

style quick_button:
    properties gui.button_properties("quick_button")
    background Solid("#06090fbb")
    hover_background Solid(gui.crimson)
    padding (24, 11)

style quick_button_text:
    properties gui.text_properties("quick_button")
    idle_color gui.slate
    hover_color gui.paper
    selected_idle_color gui.accent_color


################################################################################
## Экраны главного и игрового меню
################################################################################

## Экран навигации #############################################################
##
## Этот экран включает в себя главное и игровое меню, и обеспечивает навигацию к
## другим меню и к началу игры.

screen navigation():
    if renpy.get_screen("main_menu"):
        fixed:
            at menu_arrive(-42, .38)
            if gui.show_name:
                add "gui/title/shadows.png":
                    pos (68, 32)
                    xysize (534, 534)
                    alt config.name

            vbox:
                pos (98, 584)
                spacing 4
                use title_action(_("Начать"), "play", Start())
                use title_action(_("Загрузить"), "load", ShowMenu("load"))
                use title_action(_("Настройки"), "settings", ShowMenu("preferences"))
                use title_action(_("Выход"), "exit", Quit(confirm=not main_menu))

            text _("Версия [config.version]"):
                pos (136, 997)
                font gui.interface_text_font
                size 23
                color "#969faa"

    else:
        add "gui/title/wordmark.png":
            pos (48, 77)
            xysize (360, 100)
            alt config.name
        vbox:
            style_prefix "navigation"
            xpos gui.navigation_xpos
            yalign 0.5
            spacing gui.navigation_spacing

            if not main_menu:
                textbutton _("История") action ShowMenu("history")
                textbutton _("Сохранить") action ShowMenu("save")
            textbutton _("Загрузить") action ShowMenu("load")
            textbutton _("Настройки") action ShowMenu("preferences")
            textbutton _("Помощь") action ShowMenu("help")
            textbutton _("Об игре") action ShowMenu("about")

            if _in_replay:
                textbutton _("Завершить повтор") action EndReplay(confirm=True)
            elif not main_menu:
                textbutton _("Главное меню") action MainMenu()

style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    properties gui.button_properties("navigation_button")
    background None
    hover_background Transform(jar_highlight, xysize=(372, 80))
    selected_background Transform(jar_brush, xysize=(372, 80))
    xysize (372, 80)
    padding (32, 12)

style navigation_button_text:
    properties gui.text_properties("navigation_button")
    font gui.interface_text_font
    size 32
    color gui.slate
    hover_color "#ffffff"
    selected_color "#ffffff"
    xalign 0.0

transform title_focus:
    on hover:
        easeout 0.14 xoffset 16
    on idle:
        easein 0.14 xoffset 0

screen title_action(caption, icon, target):
    $ primary = icon == "play"
    $ height = 108 if primary else 82
    button:
        at title_focus
        action target
        padding (0, 0)
        xysize (480, height)
        background (jar_brush if primary else None)
        hover_background Transform(jar_highlight, ysize=height)

        hbox:
            xpos 38
            yalign 0.5
            spacing 26
            add ("gui/title/%s.png" % icon) xysize (38, 38) yalign 0.5
            text caption:
                font gui.interface_text_font
                size (42 if primary else 38)
                color "#ffffff"
                yalign 0.5


## Экран главного меню #########################################################
##
## Используется, чтобы показать главное меню после запуска игры.
##
## https://www.renpy.org/doc/html/screen_special.html#main-menu

screen main_menu():

    ## Этот тег гарантирует, что любой другой экран меню будет заменён.
    tag menu

    add gui.main_menu_background
    add "gui/title/shade.png" ysize config.screen_height
    use navigation


## Экран игрового меню #########################################################
##
## Всё это показывает основную, обобщённую структуру экрана игрового меню. Он
## вызывается с экраном заголовка и показывает фон, заголовок и навигацию.
##
## Параметр scroll может быть None или "viewport" или "vpgrid". Этот экран
## предназначен для использования с одним или несколькими дочерними элементами,
## которые помещаются внутрь него.

screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):

    style_prefix "game_menu"

    add gui.main_menu_background
    add Solid("#070c15df")
    add Solid("#04070bc2", xsize=456)
    add Solid("#ffffff1a", xsize=2) xpos 456

    frame:
        style "game_menu_outer_frame"

        hbox:

            ## Резервирует пространство для навигации.
            frame:
                style "game_menu_navigation_frame"


            frame:
                style "game_menu_content_frame"
                at menu_arrive(24, .22)

                if scroll == "viewport":

                    viewport:
                        yinitial yinitial
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        vbox:
                            spacing spacing

                            transclude

                elif scroll == "vpgrid":

                    vpgrid:
                        cols 1
                        yinitial yinitial

                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        spacing spacing

                        transclude

                else:

                    transclude

    use navigation

    textbutton _("Назад"):
        style "return_button"

        action Return()

    hbox:
        pos (546, 64)
        spacing 24
        add jar_brush xysize (94, 14) yalign 0.5
        text title style "game_menu_label_text"

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_outer_frame:
    bottom_padding 52
    top_padding 170
    xfill True
    yfill True
    background None

style game_menu_navigation_frame:
    xsize 510
    yfill True
    background Solid("#00000000")

style game_menu_content_frame:
    xsize 1356
    yfill True
    background None
    padding (20, 8)

style game_menu_viewport:
    xfill True
    xmaximum 1380

style game_menu_vscrollbar:
    unscrollable gui.unscrollable
    xsize 10
    base_bar Solid(gui.panel)
    thumb Solid("#8b99ae")
    hover_thumb Solid(gui.accent_color)

style game_menu_side:
    spacing 15

style game_menu_label:
    xpos 75
    ysize 180

style game_menu_label_text:
    font gui.interface_text_font
    size 66
    color gui.paper
    yalign 0.5

style return_button:
    xpos gui.navigation_xpos
    yalign 1.0
    yoffset -45
    background Solid(gui.panel)


## Экран Об игре ###############################################################
##
## Этот экран показывает авторскую информацию об игре и Ren'Py.
##
## В этом экране нет ничего особенного, он также служит примером того, каким
## можно сделать свой экран.

screen about():

    tag menu

    ## Этот оператор use вставляет игровое меню внутрь этого экрана. Затем
    ## вложенный vbox вставляется во viewport внутри экрана game_menu.
    use game_menu(_("Об игре"), scroll="viewport"):

        style_prefix "about"

        vbox:

            label "[config.name!t]"
            text _("Версия [config.version!t]\n")

            ## gui.about обычно определено в options.rpy.
            if gui.about:
                text "[gui.about!t]\n"

            text _("Создано с помощью {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n\n[renpy.license!t]")


style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    size gui.label_text_size


## Экраны загрузки и сохранения ################################################
##
## Эти экраны ответственны за возможность сохранять и загружать игру. Так
## как они почти одинаковые, оба реализованы по правилам третьего экрана —
## file_slots.
##
## https://www.renpy.org/doc/html/screen_special.html#save https://
## www.renpy.org/doc/html/screen_special.html#load

screen save():

    tag menu

    use file_slots(_("Сохранить"))


screen load():

    tag menu

    use file_slots(_("Загрузить"))


screen file_slots(title):

    default page_name_value = FilePageNameInputValue(pattern=_("Страница {}"), auto=_("Автосохранения"), quick=_("Быстрые сохранения"))

    use game_menu(title):

        fixed:
            style "file_slots_fixed"

            ## Это гарантирует, что ввод будет принимать нажатие Enter перед
            ## остальными кнопками.
            order_reverse True

            ## Название страницы, которое можно изменить, кликнув на кнопку.
            button:
                style "page_label"

                key_events True
                xalign 0.5
                action page_name_value.Toggle()

                input:
                    style "page_label_text"
                    value page_name_value

            ## Таблица слотов.
            frame:
                style "slot_grid_frame"

                grid gui.file_slot_cols gui.file_slot_rows:
                    style_prefix "slot"

                    xalign 0.5
                    yalign 0.5
                    xspacing 24
                    yspacing 24

                    for i in range(gui.file_slot_cols * gui.file_slot_rows):

                        $ slot = i + 1

                        button:
                            action FileAction(slot)

                            fixed:
                                if FileLoadable(slot):
                                    add FileScreenshot(slot) xysize (384, 216) xalign 0.5
                                    text FileTime(slot, format=_("{#file_time}%d.%m.%Y   /   %H:%M")):
                                        style "slot_time_text"
                                        pos (0.5, 224)
                                        xanchor 0.5

                                    if FileSaveName(slot):
                                        text FileSaveName(slot) style "slot_name_text" pos (0.5, 259) xanchor 0.5
                                else:
                                    add Solid("#0409137a") ysize 216
                                    text "+" size 64 color gui.slate align (0.5, 0.36)
                                    text _("Пустой слот") style "slot_empty_text" align (0.5, 0.89)

                                frame:
                                    background Solid(gui.ink)
                                    padding (14, 6)
                                    text "[slot:02d]" font gui.interface_text_font size 26 color gui.paper

                            key "save_delete" action FileDelete(slot)

            ## Кнопки для доступа к другим страницам.
            frame:
                style "page_panel"

                vbox:
                    style_prefix "page"

                    xalign 0.5

                    hbox:
                        xalign 0.5

                        spacing 8

                        textbutton _("<") style "page_arrow_button" action FilePagePrevious()
                        key "save_page_prev" action FilePagePrevious()

                        if config.has_autosave:
                            textbutton _("{#auto_page}А") action FilePage("auto")

                        if config.has_quicksave:
                            textbutton _("{#quick_page}Б") action FilePage("quick")

                        ## range(1, 10) задаёт диапазон значений от 1 до 9.
                        for page in range(1, 10):
                            textbutton "[page]" action FilePage(page)

                        textbutton _(">") style "page_arrow_button" action FilePageNext()
                        key "save_page_next" action FilePageNext()

style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text
style page_vbox is vbox
style page_arrow_button is page_button
style slot_grid_frame is empty
style page_panel is empty

style slot_button is gui_button
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style file_slots_fixed:
    xfill True
    yfill True

style page_label:
    xpadding 75
    ypadding 5
    xalign 0.5

style page_vbox:
    bottom_margin 0

style slot_grid_frame:
    xalign 0.5
    yalign 0.0
    ypos 70
    xfill True
    ysize 648

style page_panel:
    xalign 0.5
    yalign 1.0
    bottom_margin 0
    padding (14, 6)

style page_label_text:
    font gui.interface_text_font
    size 34
    color gui.slate
    textalign 0.5
    layout "subtitle"
    hover_color "#ffffff"

style page_button:
    properties gui.button_properties("page_button")
    background Solid(gui.panel)
    hover_background Solid(gui.crimson)
    selected_background Solid(gui.crimson)
    xysize (70, 64)
    padding (8, 6)

style page_arrow_button:
    xmargin 8

style page_button_text:
    properties gui.text_properties("page_button")
    size 32
    align (0.5, 0.5)
    color "#ffffff"
    hover_color "#ffffff"
    selected_color "#ffffff"

style slot_button:
    properties gui.button_properties("slot_button")
    xysize (408, 312)
    background Solid(gui.panel)
    hover_background Solid(gui.crimson)
    selected_idle_background jar_notice
    padding (12, 12)

style slot_button_text:
    properties gui.text_properties("slot_button")
    color "#ffffff"
    hover_color "#ffffff"
    selected_color "#ffffff"

style slot_time_text:
    size 27
    color gui.paper

style slot_name_text:
    size 21
    color "#ffffff"

style slot_empty_text:
    font gui.interface_text_font
    size 28
    color gui.slate
    hover_color gui.paper
    textalign 0.5


## Экран настроек ##############################################################
##
## Экран настроек позволяет игроку настраивать игру под себя.
##
## https://www.renpy.org/doc/html/screen_special.html#preferences

screen preferences():

    tag menu

    use game_menu(_("Настройки"), scroll="viewport"):

        vbox:

            hbox:
                box_wrap True

                if renpy.variant("pc") or renpy.variant("web"):

                    vbox:
                        style_prefix "radio"
                        label _("Режим экрана")
                        textbutton _("Оконный") action Preference("display", "window")
                        textbutton _("На весь экран") action Preference("display", "fullscreen")

                vbox:
                    style_prefix "check"
                    label _("Пропуск")
                    textbutton _("Непрочитанного") action Preference("skip", "toggle")
                    textbutton _("После выборов") action Preference("after choices", "toggle")
                    textbutton _("Переходов") action InvertSelected(Preference("transitions", "toggle"))

                ## Дополнительные vbox'ы типа "radio_pref" или "check_pref"
                ## могут быть добавлены сюда для добавления новых настроек.

            null height 36
            add Solid("#ffffff21") xsize 1240 ysize 2
            null height 20

            hbox:
                style_prefix "slider"
                box_wrap True

                vbox:

                    label _("Скорость текста")

                    bar value Preference("text speed")

                    label _("Скорость авточтения")

                    bar value Preference("auto-forward time")

                vbox:

                    if config.has_music:
                        label _("Громкость музыки")

                        hbox:
                            bar value Preference("music volume")

                    if config.has_sound:

                        label _("Громкость звуков")

                        hbox:
                            bar value Preference("sound volume")

                            if config.sample_sound:
                                textbutton _("Тест") action Play("sound", config.sample_sound)


                    if config.has_voice:
                        label _("Громкость голоса")

                        hbox:
                            bar value Preference("voice volume")

                            if config.sample_voice:
                                textbutton _("Тест") action Play("voice", config.sample_voice)

                    if config.has_music or config.has_sound or config.has_voice:
                        null height gui.pref_spacing

                        textbutton _("Заглушить всё"):
                            action Preference("all mute", "toggle")
                            style "mute_all_button"


style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox

style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox

style check_label is pref_label
style check_label_text is pref_label_text
style check_button is radio_button
style check_button_text is radio_button_text
style check_vbox is pref_vbox

style slider_label is pref_label
style slider_label_text is pref_label_text
style slider_slider is gui_slider
style slider_button is gui_button
style slider_button_text is gui_button_text
style slider_pref_vbox is pref_vbox

style mute_all_button is check_button
style mute_all_button_text is check_button_text

style pref_label:
    top_margin 16
    bottom_margin 12

style pref_label_text:
    yalign 1.0
    size 35
    color gui.paper

style pref_vbox:
    xsize 640

style radio_vbox:
    spacing 8

style radio_button:
    background Solid(gui.panel)
    hover_background Solid("#ffffff28")
    selected_background jar_notice
    selected_hover_background Solid(gui.crimson)
    xsize 566
    yminimum 70
    padding (26, 12)

style radio_button_text:
    size 32
    color gui.slate
    hover_color "#ffffff"
    selected_color "#ffffff"

style check_vbox:
    spacing 8

style slider_slider:
    xsize 550
    ysize 38
    bar_vertical False
    left_bar Transform(Solid(gui.crimson), ysize=9, yoffset=14)
    right_bar Transform(Solid("#ffffff33"), ysize=9, yoffset=14)
    thumb Solid(gui.paper, xysize=(14, 38))
    hover_thumb Solid(gui.accent_color, xysize=(14, 38))
    thumb_offset 7

style slider_button:
    properties gui.button_properties("slider_button")
    yalign 0.5
    left_margin 15
    background Solid("#ffffff10")
    hover_background Solid(gui.crimson)
    padding (18, 10)

style slider_button_text:
    properties gui.text_properties("slider_button")
    color "#ffffff"
    hover_color "#ffffff"

style slider_vbox:
    xsize 640


## Экран истории ###############################################################
##
## Этот экран показывает игроку историю диалогов. Хотя в этом экране нет ничего
## особенного, он имеет доступ к истории диалогов, хранимом в _history_list.
##
## https://www.renpy.org/doc/html/history.html

screen history():

    tag menu

    ## Избегайте предсказывания этого экрана, так как он может быть очень
    ## массивным.
    predict False

    use game_menu(_("История"), scroll=("vpgrid" if gui.history_height else "viewport"), yinitial=1.0, spacing=gui.history_spacing):

        style_prefix "history"

        for h in _history_list:

            window:

                ## Это всё правильно уравняет, если history_height будет
                ## установлен на None.
                has fixed:
                    yfit True

                if h.who:

                    label h.who:
                        style "history_name"
                        substitute False

                $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                text what:
                    substitute False

        if not _history_list:
            label _("История диалогов пуста.")


## Это определяет, какие теги могут отображаться на экране истории.

define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }


style history_window is empty

style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text

style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    xfill True
    ysize gui.history_height
    background Solid(gui.panel)
    padding (8, 22)

style history_name:
    xpos gui.history_name_xpos
    xanchor gui.history_name_xalign
    ypos gui.history_name_ypos
    xsize gui.history_name_width

style history_name_text:
    size 26
    color gui.paper
    bold True
    min_width gui.history_name_width
    textalign gui.history_name_xalign

style history_text:
    size 33
    color gui.paper
    line_spacing 4
    xpos gui.history_text_xpos
    ypos gui.history_text_ypos
    xanchor gui.history_text_xalign
    xsize gui.history_text_width
    min_width gui.history_text_width
    textalign gui.history_text_xalign
    layout ("subtitle" if gui.history_text_xalign else "tex")

style history_label:
    xfill True

style history_label_text:
    xalign 0.5


## Экран помощи ################################################################
##
## Экран, дающий информацию о клавишах управления. Он использует другие экраны
## (keyboard_help, mouse_help, и gamepad_help), чтобы показывать актуальную
## помощь.

screen help():

    tag menu

    default device = "keyboard"

    use game_menu(_("Помощь"), scroll="viewport"):

        style_prefix "help"

        vbox:
            spacing 23

            hbox:

                textbutton _("Клавиатура") action SetScreenVariable("device", "keyboard")
                textbutton _("Мышь") action SetScreenVariable("device", "mouse")

                if GamepadExists():
                    textbutton _("Геймпад") action SetScreenVariable("device", "gamepad")

            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help


screen keyboard_help():

    hbox:
        label _("Enter")
        text _("Продвижение диалога, активация интерфейса.")

    hbox:
        label _("Пробел")
        text _("Продвижение диалога, без выбора ответов.")

    hbox:
        label _("Стрелки")
        text _("Навигация по интерфейсу.")

    hbox:
        label _("Esc")
        text _("Переход в игровое меню.")

    hbox:
        label _("Ctrl")
        text _("Пропуск диалога при зажатии.")

    hbox:
        label _("Tab")
        text _("Вкл/выкл пропуск диалога.")

    hbox:
        label _("Page Up")
        text _("Вернуться назад по диалогу.")

    hbox:
        label _("Page Down")
        text _("Вернуться вперёд по диалогу.")

    hbox:
        label "H"
        text _("Скрыть пользовательский интерфейс.")

    hbox:
        label "S"
        text _("Сделать снимок экрана.")

    hbox:
        label "V"
        text _("Вкл/выкл {a=https://www.renpy.org/l/voicing}синтезатор речи{/a}.")

    hbox:
        label "Shift+A"
        text _("Открыть меню специальных возможностей.")


screen mouse_help():

    hbox:
        label _("Левый клик")
        text _("Продвижение диалога, активация интерфейса.")

    hbox:
        label _("Клик колёсиком")
        text _("Скрыть пользовательский интерфейс.")

    hbox:
        label _("Правый клик")
        text _("Переход в игровое меню.")

    hbox:
        label _("Колёсико вверх")
        text _("Вернуться назад по диалогу.")

    hbox:
        label _("Колёсико вниз")
        text _("Вернуться вперёд по диалогу.")


screen gamepad_help():

    hbox:
        label _("Правый триггер\nA/Нижняя кнопка")
        text _("Продвижение диалога, активация интерфейса.")

    hbox:
        label _("Левый триггер\nЛевый бампер")
        text _("Вернуться назад по диалогу.")

    hbox:
        label _("Правый бампер")
        text _("Вернуться вперёд по диалогу.")

    hbox:
        label _("Крестовина, стики")
        text _("Навигация по интерфейсу.")

    hbox:
        label _("Start, Guide, B/Правая кнопка")
        text _("Переход в игровое меню.")

    hbox:
        label _("Y/Верхняя кнопка")
        text _("Скрыть пользовательский интерфейс.")

    textbutton _("Калибровка") action GamepadCalibrate()


style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_button:
    properties gui.button_properties("help_button")
    xmargin 12
    background Solid(gui.panel)
    selected_background Solid(gui.crimson)
    hover_background Solid(gui.crimson)
    padding (24, 14)

style help_button_text:
    properties gui.text_properties("help_button")
    hover_color gui.paper
    size 32

style help_label:
    xsize 375
    right_padding 30

style help_label_text:
    size 32
    color gui.slate
    xalign 1.0
    textalign 1.0



################################################################################
## Дополнительные экраны
################################################################################


## Экран подтверждения #########################################################
##
## Экран подтверждения вызывается, когда Ren'Py хочет спросить у игрока вопрос
## Да или Нет.
##
## https://www.renpy.org/doc/html/screen_special.html#confirm

screen confirm(message, yes_action, no_action):

    ## Гарантирует, что другие экраны будут недоступны, пока показан этот экран.
    modal True

    zorder 200

    style_prefix "confirm"

    add Solid("#040710c9")

    frame:
        style "confirm_frame"
        at jar_reveal

        vbox:
            xalign .5
            yalign .5
            spacing 32
            add jar_brush xysize (110, 12) xalign 0.5

            label _(message):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 24

                textbutton _("Да") action yes_action
                textbutton _("Нет") action no_action

    ## Правый клик и Esc, как ответ "Нет".
    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text

style confirm_frame:
    background Solid(gui.ink)
    padding (62, 48)
    xsize 840
    xalign .5
    yalign .5

style confirm_prompt_text:
    font gui.interface_text_font
    size 38
    color "#ffffff"
    textalign 0.5
    layout "subtitle"

style confirm_button:
    properties gui.button_properties("confirm_button")
    background Solid(gui.panel)
    hover_background Transform(jar_highlight, xysize=(230, 82))
    xysize (230, 82)
    padding (24, 12)

style confirm_button_text:
    properties gui.text_properties("confirm_button")
    font gui.interface_text_font
    size 35
    color "#ffffff"
    hover_color "#ffffff"
    selected_color "#ffffff"


## Экран индикатора пропуска ###################################################
##
## Экран индикатора пропуска появляется для того, чтобы показать, что идёт
## пропуск.
##
## https://www.renpy.org/doc/html/screen_special.html#skip-indicator

screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:

        hbox:
            spacing 9

            text _("Пропускаем")

            text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"


## Эта трансформация используется, чтобы мигать стрелками одна за другой.
transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    ypos gui.skip_ypos
    xpos 34
    background jar_notice
    padding (26, 14)

style skip_text:
    size gui.notify_text_size

style skip_triangle:
    color gui.accent_color
    ## Нам надо использовать шрифт, имеющий символ U+25B8 (BLACK RIGHT-POINTING
    ## SMALL TRIANGLE).
    font "DejaVuSans.ttf"


## Экран уведомлений ###########################################################
##
## Экран уведомлений используется, чтобы показать игроку оповещение. (Например,
## когда игра автосохранилась, или был сделан скриншот)
##
## https://www.renpy.org/doc/html/screen_special.html#notify-screen

screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        text "[message!tq]"

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    ypos gui.notify_ypos
    xpos 34
    background jar_notice
    padding (30, 18)

style notify_text:
    properties gui.text_properties("notify")


## Экран NVL ###################################################################
##
## Этот экран используется в режиме NVL для диалогов и меню.
##
## https://www.renpy.org/doc/html/screen_special.html#nvl


screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox:
            spacing gui.nvl_spacing

        ## Показывает диалог в vpgrid или vbox.
        if gui.nvl_height:

            vpgrid:
                cols 1
                yinitial 1.0

                use nvl_dialogue(dialogue)

        else:

            use nvl_dialogue(dialogue)

        ## Показывает меню, если есть. Меню может показываться некорректно, если
        ## config.narrator_menu установлено на True.
        for i in items:

            textbutton i.caption:
                action i.action
                style "nvl_button"

    add SideImage() xalign 0.0 yalign 1.0


screen nvl_dialogue(dialogue):

    for d in dialogue:

        window:
            id d.window_id

            fixed:
                yfit gui.nvl_height is None

                if d.who is not None:

                    text d.who:
                        id d.who_id

                text d.what:
                    id d.what_id


## Это контролирует максимальное число сообщений NVL, показывающихся за раз.
define config.nvl_list_length = gui.nvl_list_length

style nvl_window is default
style nvl_entry is default

style nvl_label is say_label
style nvl_dialogue is say_dialogue

style nvl_button is choice_button
style nvl_button_text is choice_button_text

style nvl_window:
    xfill True
    yfill True

    background Solid("#060911df")
    padding gui.nvl_borders.padding

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    textalign gui.nvl_name_xalign

style nvl_dialogue:
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    textalign gui.nvl_text_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    textalign gui.nvl_thought_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign


## Экран пузырьков речи ########################################################
##
## Экран пузырьков используется для отображения диалога игроку при использовании
## пузырьков речи. Экран пузырьков принимает те же параметры, что и экран
## разговора, должен иметь displayable-элемент с id "what", и может содержать
## displayable-элементы с id "namebox", "who" и "window".
##
## https://www.renpy.org/doc/html/bubble.html#bubble-screen

screen bubble(who, what):
    style_prefix "bubble"

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "bubble_namebox"

                text who:
                    id "who"

        text what:
            id "what"

        default ctc = None
        showif ctc:
            add ctc

style bubble_window is empty
style bubble_namebox is empty
style bubble_who is default
style bubble_what is default

style bubble_window:
    xpadding 30
    top_padding 5
    bottom_padding 5

style bubble_namebox:
    xalign 0.5

style bubble_who:
    xalign 0.5
    textalign 0.5
    color "#000"

style bubble_what:
    align (0.5, 0.5)
    text_align 0.5
    layout "subtitle"
    color "#000"

define bubble.frame = Frame("gui/bubble.png", 55, 55, 55, 95)
define bubble.thoughtframe = Frame("gui/thoughtbubble.png", 55, 55, 55, 55)

define bubble.properties = {
    "bottom_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "bottom_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "top_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "top_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "thought" : {
        "window_background" : bubble.thoughtframe,
    }
}

define bubble.expand_area = {
    "bottom_left" : (0, 0, 0, 22),
    "bottom_right" : (0, 0, 0, 22),
    "top_left" : (0, 22, 0, 0),
    "top_right" : (0, 22, 0, 0),
    "thought" : (0, 0, 0, 0),
}



################################################################################
## Мобильные варианты
################################################################################

style quick_button:
    variant "touch"
    padding (44, 18)

style slot_button:
    variant "small"
    xsize 556

style history_text:
    variant "small"
    size 40

style bar:
    variant "small"
    ysize gui.bar_size
    left_bar Frame("gui/phone/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/phone/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    variant "small"
    xsize gui.bar_size
    top_bar Frame("gui/phone/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/phone/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    variant "small"
    ysize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    variant "small"
    xsize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
style slider:
    variant "small"
    ysize gui.slider_size
    base_bar Frame("gui/phone/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/horizontal_[prefix_]thumb.png"

style vslider:
    variant "small"
    xsize gui.slider_size
    base_bar Frame("gui/phone/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/vertical_[prefix_]thumb.png"

style slider_slider:
    variant "small"
    ysize 54
