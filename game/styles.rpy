################################################################################
## Initialization
################################################################################

## The init offset statement causes the initialization statements in this file
## to run before init statements in any other file.
init offset = -2

## Calling gui.init resets the styles to sensible default values, and sets the
## width and height of the game.
init python:
    gui.init(1920, 1080)

define config.check_conflicting_properties = True

################################################################################
## GUI Configuration Variables
################################################################################

# The text font for dialogue and choice menus
define gui.text_font = gui.preference("font", "Exo-VariableFont_wght.ttf")
# The text font for buttons
define gui.interface_text_font = gui.preference("interface_font", "Exo-VariableFont_wght.ttf")
define gui.text_size = gui.preference("size", 33)
define gui.name_text_font = gui.preference("name_font", "Exo-VariableFont_wght.ttf")
define gui.name_text_size = gui.preference("name_size", 45)

define gui.accent_color = gui.preference("accent_color", "#d0d0b4")

## Localization ################################################################

## This controls where a line break is permitted. The default is suitable
## for most languages. A list of available values can be found at
## https://www.renpy.org/doc/html/style_properties.html#style-property-language

define gui.language = "unicode"


################################################################################
## Style Initialization
################################################################################

init offset = -1

################################################################################
## Styles
################################################################################

style default:
    font gui.text_font
    size gui.text_size
    language gui.language

style input:
    adjust_spacing False

style hyperlink_text:
    hover_underline True
    color gui.accent_color

style gui_text:
    color '#ffffff'
    size gui.text_size
    font gui.interface_text_font

style button:
    xysize (None, None)
    background Frame("gui/frame.png", 2, 2)
    hover_background Solid(gui.accent_color)
    hover_sound "audio/sfx/click-low.wav"
    activate_sound "audio/sfx/click-high.wav"
    selected_background Solid(gui.accent_color)
    padding (10, 10)

style button_text:
    is gui_text
    yalign 0.5
    xalign 0.5
    idle_color gui.accent_color
    hover_color '#000000'
    selected_color '#000000'
    insensitive_color '#554e3b'

style image_button:
    hover_sound "audio/sfx/click-low.wav"
    activate_sound "audio/sfx/click-high.wav"

style label_text:
    is gui_text
    size 36
    color gui.accent_color


style bar:
    ysize 38
    left_bar Frame("gui/bar/left.png", 6, 6, 6, 6, tile=False)
    right_bar Frame("gui/bar/right.png", 6, 6, 6, 6, tile=False)

style vbar:
    xsize 38
    top_bar Frame("gui/bar/top.png", 6, 6, 6, 6, tile=False)
    bottom_bar Frame("gui/bar/bottom.png", 6, 6, 6, 6, tile=False)

style scrollbar:
    ysize 18
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", 6, 6, 6, 6, tile=False)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", 6, 6, 6, 6, tile=False)
    unscrollable 'hide'

style vscrollbar:
    xsize 18
    base_bar Frame("gui/scrollbar/vertical_[prefix_]bar.png", 6, 6, 6, 6, tile=False)
    thumb Frame("gui/scrollbar/vertical_[prefix_]thumb.png", 6, 6, 6, 6, tile=False)
    unscrollable 'hide'

style slider:
    ysize 38
    base_bar Frame("gui/slider/horizontal_[prefix_]bar.png", 6, 6, 6, 6, tile=False)
    left_bar Frame("gui/slider/horizontal_bar_left.png", 6, 6, 6, 6, tile=False)
    right_bar Frame("gui/slider/horizontal_bar_right.png", 6, 6, 6, 6, tile=False)
    thumb "gui/slider/horizontal_[prefix_]thumb.png"

style vslider:
    xsize 38
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", 6, 6, 6, 6, tile=False)
    left_bar Frame("gui/slider/vertical_bar_left.png", 6, 6, 6, 6, tile=False)
    right_bar Frame("gui/slider/vertical_bar_right.png", 6, 6, 6, 6, tile=False)
    thumb "gui/slider/vertical_[prefix_]thumb.png"


style frame:
    padding (6, 6, 6, 6)
    background Frame("gui/frame.png", 6, 6, 6, 6, tile=False)
