
## Preferences screen ##########################################################
##
## The preferences screen allows the player to configure the game to better suit
## themselves.
##
## https://www.renpy.org/doc/html/screen_special.html#preferences

screen preferences():

    tag menu

    add HBox(Transform("#292835", xsize=350), "#21212db2") # The background; can be whatever

    use game_menu(_("Preferences"))
    frame:
        background None
        xpos 400
        xsize 1545
        yoffset 50
        padding (75,75,75,75)
        viewport:
            style_prefix 'prefs'
            mousewheel True draggable True pagekeys True
            scrollbars "vertical"
            has vbox
            
            if renpy.variant("pc") or renpy.variant("web"):
                # Only need fullscreen/windowed on desktop and web builds
                frame:
                    has vbox
                    style_prefix "radio"
                    label _("Display")
                    frame:
                        background None
                        padding (40,0,40,0)
                        has vbox
                        ysize 125
                        textbutton _("Window"):
                            # Ensures this button is selected when
                            # not in fullscreen.
                            selected not preferences.fullscreen
                            action Preference("display", "window")
                        textbutton _("Fullscreen"):
                            action Preference("display", "fullscreen")

            ## Additional vboxes of type "radio_pref" or "check_pref" can be
            ## added here, to add additional creator-defined preferences.

            null height 50

            hbox:
                style_prefix "slider"
                ysize 625

                spacing 50               

                frame:
                    has vbox
                    label "Text"

                    style_prefix "check"
                    frame:
                        has vbox
                        text _("Skip")
                        textbutton _("Unseen Text"):
                            action Preference("skip", "toggle")
                        textbutton _("After Choices"):
                            action Preference("after choices", "toggle")
                        textbutton _("Transitions"):
                            action InvertSelected(Preference("transitions", "toggle"))

                        text _("Text Speed")
                        bar value Preference("text speed")

                        text _("Auto-Forward Time")
                        bar value Preference("auto-forward time")

                frame:
                    has vbox
                    label "Audio"
                

                    frame:
                        style_prefix "audio"
                        has vbox
                        spacing 30
                        ypos 10
                        if config.has_music:
                            vbox:
                                text _("Music Volume")
                                hbox:
                                    bar value Preference("music volume")

                        if config.has_sound:
                            vbox:
                                text _("Sound Volume")
                                hbox:
                                    bar value Preference("sound volume")
                                    if config.sample_sound:
                                        textbutton _("Test") action Play("sound", config.sample_sound)

                        if config.has_voice:
                            vbox:
                                text _("Voice Volume")
                                hbox:
                                    bar value Preference("voice volume")
                                    if config.sample_voice:
                                        textbutton _("Test") action Play("voice", config.sample_voice)

                        if config.has_music or config.has_sound or config.has_voice:
                            textbutton _("Mute All"):
                                style_prefix "check"
                                action Preference("all mute", "toggle")


style prefs_frame_vbox:
    padding (40,20,20,20)
    
style slider_frame:
    is prefs_frame
    ysize 1.0
    xsize 663
style check_frame:
    is prefs_frame

### PREF
style pref_label:
    top_margin 0
    left_margin 0
    bottom_margin 3
    background Frame("gui/map_header_bg.png", 2, 2)
    padding (40,10,40,10)
    xfill True

style pref_label_text:
    yalign 1.0

style pref_vbox:
    xfill True
    padding (40, 40, 40, 40)

## RADIO
style radio_label:
    is pref_label

style radio_label_text:
    is pref_label_text

style radio_vbox:
    is pref_vbox
    spacing 10

style radio_button:
    background None
    yalign 0.5
    foreground "gui/button/radio_[prefix_]foreground.png"
    padding (40, -9, 6, 6)

style radio_button_text:
    selected_color name_color_default
    hover_color name_color_default

## CHECK
style check_label:
    is pref_label
    xsize 651
style check_label_text:
    is pref_label_text

style check_vbox:
    is pref_vbox
    spacing 10

style check_frame:
    background None
    padding (40,0,40,0)

style check_button:
    background None
    yalign 0.5
    foreground "gui/button/check_[prefix_]foreground.png"
    padding (40, -9, 6, 6)

style check_button_text:
    selected_color name_color_default
    hover_color name_color_default

## SLIDER
style slider_label:
    is pref_label
    xsize 651
style slider_label_text:
    is pref_label_text

style slider_slider:
    xsize 525

style slider_button:
    yalign 0.5
    left_margin 15

style slider_vbox:
    is pref_vbox

style audio_frame:
    is check_frame


