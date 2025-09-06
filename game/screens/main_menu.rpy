
## Main Menu screen ############################################################
##
## Used to display the main menu when Ren'Py starts.
##
## https://www.renpy.org/doc/html/screen_special.html#main-menu

## Replace this with your background image, if you like
#image main_menu_background = "main_menu_title.png"
#image main_meu_background = Movie(play="images/mainmenu_wiggle.webm")

screen main_menu():

    ## This ensures that any other menu screen is replaced.
    tag menu
    style_prefix "main_menu"

    #add "main_menu_background"
    add Movie(play="images/mainmenu_wiggle_loop.webm", image="main_menu_title.png")

    frame:
        xsize 435
        ysize 640
        xpos 150
        yalign 0.6
        padding (30,0,30,30)
        has vbox

        vbox:
            yalign 0.5
            spacing 20
            xfill True
            frame:
                background Frame("gui/map_header_bg.png", 2, 2)
                xoffset -30 yoffset 0
                xsize 435
                ysize 72
                padding (30,15,30,10)
                has hbox
                
                xfill True
                label "Startup.exe".upper()
                image "gui/button/idle_triangle.png" yalign 0.5 xalign 1.0

            null height 3

            textbutton _("Start").upper() action Start()

            textbutton _("Load").upper() action ShowMenu("load")

            textbutton _("Preferences").upper() action ShowMenu("preferences")

            textbutton _("About").upper() action ShowMenu("about")

            if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):

                ## Help isn't necessary or relevant to mobile devices.
                textbutton _("Help").upper() action ShowMenu("help")

            if renpy.variant("pc"):

                ## The quit button is banned on iOS and unnecessary on Android and
                ## Web.
                textbutton _("Quit").upper() action Quit(confirm=not main_menu)

style main_menu_button:
    xsize 376
    ysize 66

style main_menu_button_text:
    size 26

style main_menu_label_text:
    size 30