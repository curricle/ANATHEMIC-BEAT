## Game Menu screen ############################################################
##
## This lays out the basic common structure of a game menu screen. It's called
## with the screen title, and displays the title and navigation.
##
## This screen no longer includes a background, and it no longer transcludes
## its contents. It is intended to be easily removable from any given menu
## screen and thus you are required to do some of the heavy lifting for
## setting up containers for the contents of your menu screens.
##

screen game_menu(title):

    style_prefix "game_menu"
    frame:

        background "gui/black_bg.png"

        # navigation
        frame:
            background Frame("gui/frame_outline.png", 2,2)
            xsize 365


            label "Navigation"

            vbox:
                xsize 270
                xalign 0.5 yalign 0.5
                spacing 6

                if main_menu:

                    textbutton _("Start").upper() action Start()

                else:

                    textbutton _("Inventory").upper() action ShowMenu("inventory", default_item, False)

                    textbutton _("Rites").upper() action ShowMenu("rites", rite__default)

                    #textbutton _("Trust").upper() action ShowMenu("trust")
                    
                    textbutton _("History").upper() action ShowMenu("history")

                    textbutton _("Save").upper() action ShowMenu("save")

                textbutton _("Load").upper() action ShowMenu("load")

                textbutton _("Preferences").upper() action ShowMenu("preferences")

                if _in_replay:

                    textbutton _("End Replay").upper() action EndReplay(confirm=True)

                elif not main_menu:

                    textbutton _("Main Menu").upper() action MainMenu()

                if main_menu:
                    textbutton _("About").upper() action ShowMenu("about")

                if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):

                    ## Help isn't necessary or relevant to mobile devices.
                    textbutton _("Help").upper() action ShowMenu("help")

                if renpy.variant("pc"):

                    ## The quit button is banned on iOS and
                    ## unnecessary on Android and Web.
                    textbutton _("Quit").upper() action Quit(confirm=not main_menu)

            textbutton _("Return").upper():
                style "return_button"
                action Return()

        ## Remove this line if you don't want to show the screen
        ## title text as a label (for example, if it's baked into
        ## the background image.)
        frame:
            background Frame("gui/frame_outline.png", 2, 2)
            xsize (1920-410)
            xpos 400
            yfill True
            style_prefix "title"
            label title
            image "gui/button/idle_triangle.png" xalign 1.0 ypos 25 xoffset -20

        if main_menu:
            key "game_menu" action ShowMenu("main_menu")

style game_menu_button:
    xsize 1.0

style return_button:
    is game_menu_button
    xsize 270
    xpos 40
    yalign 1.0
    yoffset -45

style game_menu_viewport:
    xsize config.screen_width-420
    ysize config.screen_height-200
    align (0.5, 0.5)

style game_menu_side:
    yfill True
    align (1.0, 0.5)

style game_menu_vscrollbar:
    unscrollable "hide"

style game_menu_label:
    padding (60, 10)
    background Frame('gui/map_header_bg.png', 50, 50)
    xsize 365
    xoffset -5
    yoffset -6

style game_menu_label_text:
    size 45

style title_label:
    background Frame('gui/map_header_bg.png', 1, 1)
    xoffset -5
    yoffset -6
    xsize (1920-411)
    padding (60,10)

style title_label_text:
    size 45
