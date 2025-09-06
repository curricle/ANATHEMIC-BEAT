init python:
    class Location:
        def __init__(self, name, description, label_name, visited):
            self.name = name
            self.description = description
            self.label_name = label_name
            self.visited = visited

default warehouse = Location("Abandoned Warehouse", "an old world relic. it’s become a bit of a lovers’ haunt.", "warehouse", False)
default bridge = Location("Half Moon Bridge", "it used to connect the city with the sea…but…the architecture leaves much to be desired.", "bridge", False)
default city = Location("Rusted City", "another once upon a time sprawling metropolis. it’s overrun with greenery and technology old world fanatics go crazy for.", "city", False)

default towers = Location("Grave of Cell Phone Towers", "each tower feels like a gravemarker for a time long gone.", "grave_of_towers", False)
default shopping = Location("Empty Shopping Center", "an old world classic “mall”; you’ve never been one before, but the glittering ceiling entrances you.", "shopping_center", False)
default highrise = Location("High-Rise Apartment Complex", "an old world living area. there used to be a city here, you think.", "high_rise", False)

default lighthouse = Location("The Lighthouse", "???", "", False)

define default_location = Location("", "", "", True)

screen map(day, location):

    style_prefix "map"

    python:
        _window_hide()

    #HUD text
    text "ERROR: Could not connect to the satellite. Satellite data unavailable.":
        xalign 1.0
        ypos 125
        xoffset -130
        xsize 550
        size 9
        textalign 1.0
        color gui.accent_color

    #available day 1
    imagebutton: 
        auto "images/warehouse_%s.png" 
        insensitive "images/warehouse_insensitive.png"
        focus_mask True 
        hovered Show("map", day = day, location = warehouse)
        if day != 1 or warehouse.visited == True:
            sensitive False
        action NullAction() 
    imagebutton: 
        auto "images/bridge_%s.png" 
        insensitive "images/city_insensitive.png"
        focus_mask True 
        hovered Show("map", day = day, location = bridge)
        if day != 1 or bridge.visited == True:
            sensitive False
        action NullAction()
    imagebutton: 
        auto "images/city_%s.png" 
        insensitive "images/city_insensitive.png"
        focus_mask True 
        hovered Show("map", day = day, location = city)
        if day != 1 or warehouse.visited == False or bridge.visited == False:
            sensitive False
        action NullAction()

    #available day 2
    imagebutton: 
        auto "images/shopping_%s.png" 
        insensitive "images/shopping_insensitive.png"
        focus_mask True 
        hovered Show("map", day = day, location = shopping)
        if day != 2 or highrise.visited == False or shopping.visited == True:
            sensitive False
        action NullAction()
    imagebutton: 
        auto "images/towers_%s.png" 
        insensitive "images/towers_insensitive.png"
        focus_mask True 
        hovered Show("map", day = day, location = towers)
        if day != 2 or highrise.visited == False or towers.visited == True:
            sensitive False
        action NullAction()
    imagebutton: 
        auto "images/highrise_%s.png"
        insensitive "images/highrise_insensitive.png"
        focus_mask True 
        hovered Show("map", day = day, location = highrise)
        if day != 2 or highrise.visited == True:
            sensitive False
        action NullAction()

    #not available
    #imagebutton auto "images/lighthouse_%s.png" focus_mask True action NullAction()

    if location is not default_location:
        frame:
            xsize 500
            ysize 350
            xalign 0.9
            yalign 0.5
            if location is not highrise and location is not towers:
                image "gui/map_header_bg.png" xoffset -6 yoffset -6 xsize 500 ysize 80
            elif location is highrise or location is towers:
                image "gui/map_header_bg.png" xoffset -6 yoffset -6 xsize 500 ysize 120

            frame:
                background None
                has vbox
                frame:
                    xsize 435
                    ysize 75
                    background None
                    has hbox
                    label location.name.upper()
                    image "gui/button/idle_triangle.png" yalign 0.5

                frame:
                    background None
                    has vbox
                    if location is not highrise and location is not towers:
                        text location.description
                    elif location is highrise or location is towers:
                        text location.description yoffset 40

            textbutton _("GO") action Jump(location.label_name) yalign 1.0 xsize 150 xoffset 10 yoffset -10
    
    #for map and satellite button which will eventually allow you to pick between the flat view and the 3d rendered view
    frame:
        style_prefix "view"
        background None
        xsize 1720
        xalign 0.5
        yalign 1.0
        yoffset -100
        has hbox
        textbutton _("Map").upper() action Show("map", day=day, location=default_location)
        textbutton _("Satellite").upper() sensitive False action NullAction() xalign 1.0

python:
    def get_location_name(location):
        return

style map_label:
    # background Frame("gui/map_header_bg.png", 1, 1)
    # xsize 500
    # xoffset -10
    # yoffset -10
    xfill True

style map_label_text:
    size 32
    yalign 0.5

style map_text:
    size 24
    padding (10,10)

style map_button_text:
    size 24

style view_hbox:
    xfill True

style view_button:
    xsize 150
    ysize 50

style view_button_text:
    size 24