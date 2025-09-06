
## Choice screen ###############################################################
##
## This screen is used to display the in-game choices presented by the menu
## statement. The one parameter, items, is a list of objects, each with caption
## and action fields.
##
## https://www.renpy.org/doc/html/screen_special.html#choice

screen choice(items):
    zorder 1
    style_prefix "choice"

    window:
        image "columbine_framed.png" xpos 60 ypos 23
        vbox:
            for i in items:
                hbox:
                    image "gui/dialogue_prefix.png"
                    image "gui/dialogue_prefix.png"
                    textbutton i.caption action i.action

style choice_vbox:
    xpos 363
    yalign 0.5
    spacing 15

style choice_button:
    is default
    background None
    xoffset 5
    

style choice_button_text:
    is button_text # This means it doesn't use the usual button text styling
    #xalign 0.5 yalign 0.5
    idle_color "#ffffff"
    hover_color name_color_default
    insensitive_color "#444"
