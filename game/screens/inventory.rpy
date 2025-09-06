# for the inventory (should really go in its own file i think)

default item_name = "Inventory"
default item_info = "Select an item to view information about it"
default item_info_shown = False

init python:

    class InventoryItem:
        def __init__(self, name=str, image=str, description=str, script=[str], is_locked=bool):
            self.name = name
            self.image = image
            self.description = description
            self.script = script
            self.is_locked = is_locked

        def add_script(*args: [str]):
            pass

default rites_of_cruelty = InventoryItem("Rites of Cruelty", "", '''an old world encyclopedia on religious practices and ceremonies.

{i}rites{/i} is considered a bit of a cult classic. you have it memorized, cover to cover. it’s a favorite from the restricted section, but you think you had it read to you, at bedtime. a lullaby for the damned, you can almost hear the words against your ear.

{i}and the adaamyr family, on the sixth day, brought light.{/i}

{i}ON THE SEVENTH DAY, IT DEVOURED THEM.{/i}''', [""], True)

default calling_card = InventoryItem("Calling Card", "", "a calling card, of the old world sort. you can dial the number and call upon a lady of the night’s services.", ['amara swears that the card says 666, and moira will not budge that it says 777. faust kind of shrugged when asked about it. she says it depends on her mood, but last time she checked, it said 000. it’s a faded photograph of a scantily dressed woman. there are no numbers on it.', 
"MOIRA: rather than obsess over a printed beauty, would it kill you to finish laundry?",
'SYRETIA: i was not obsessing. (only a little bit.) it’s on the drying line. god.'], True)

default shard_of_glass = InventoryItem("Shard of Glass", "", "it’s a shard of glass. you think you can make it something pretty if you think hard enough. you wonder if you should ask the party for suggestions.", ['SYRETIA: hey.',
'SYRETIA: what should we do with this?',
'AMARA: huh? isn’t that trash?',
'MOIRA: throw it away before you get hurt.',
'FAUST: ummm. did you like go through a trash can or something?',
'despite being asked at different times, all of their answers were the same.',
'AMARA: although.',
'amara takes it from your pouch, doesn’t ask for permission nor do you rebuke him for doing so. this is a comfortable distance, or lack thereof. he takes the piece of glass and pricks his index on a sharp edge.',
'AMARA: it’d be good for blood pacts.',
'SYRETIA: i shouldn’t have asked you for your take.'], True)

default lighter = InventoryItem("Lighter", "", "a lighter. it’s out of everything, probably.", 
['you flip the lighter around your fingers. there’s nothing left to create fire with it.', 
'faust takes it from your hands. her fingers are feather light, you only see her afterimage from when she takes it. a bonafide thief.',
'FAUST: ohhh. this is nice.',
'she gives it another twirl. she flips it open.',
'FAUST: it just needs a bit of a push.',
'she clicks on the ignitor. nothing happens.',
'she presses the once upon a time stainless steel cap against her lips.',
'you forget how to breathe.',
'FAUST: that should do it.',
'the flame flickers.'], True)

default jade_bracelet = InventoryItem("Jade Bracelet", "", "a jade bracelet. it looks like someone forced their hand through it. the gemstone is chipped and uneven.", ['MOIRA: it’s bad luck to gift yourself one of these, you know.',
'SYRETIA: yes.', 
'SYRETIA: although its previous owner probably had other things to worry about.',
'SYRETIA: it’s still a lovely piece, though.',
'SYRETIA: i wonder if i could…',
'MOIRA: wait.',
'moira takes the bracelet and breaks it in half. she does so effortlessly. she hands syretia the other half.', 
'MOIRA: there. it won’t be too bad now.',
'SYRETIA: my hero.'], True)

default old_cellphone = InventoryItem("Old Cellphone", "", "a blocky cellphone.", ['it’s an old model, something closer to a pager. an old world favorite. you try to power it on, but it is a total blackbox. how sad.',
'AMARA: oh? that’s pretty gross.',
'AMARA: did you try messing with the internal system?',
'SYRETIA: yeah, idiot. are you going to ask if i tried to turn it off and on again, next?',
'AMARA: no.',
'he sticks his hand out. he doesn’t immediately grab the phone like you expect him to do.',
'you gently place it on his palm.',
'he pockets it. and sticks out his tongue for good measure.',
'SYRETIA: jerk.'], True)

default broken_pendant = InventoryItem("Broken Pendant", 
"", 
"a broken pendant. it’s a small little flower, missing a few petals. the chain is still intact.", 
['the pendant looks expensive. faust found it in an out of the way box, in between empty cans in a cupboard.',
'FAUST: whoever owned it obviously didn’t want people to find it.',
'FAUST: which i don’t get. if you’re hiding a necklace, the best place to put it would be around your neck.',
'SYRETIA: the necklace you wear is pretty interesting.',
'faust smiles brightly. the sparkles radiate off of her. one gets caught on your jacket.',
'FAUST: aww, thanks!! i stole it off my last target.',
'FAUST: it’s soo nice. i love the detailing on this.',
'“this” in question was the nondescript skull she was waving around.',
'did you say interesting? you meant downright weird.',
'SYRETIA: it’s…nice. i guess.',
'she gives you a wry smile. something half lidded and secretive. it’s a new look on her.',
'FAUST: aww, you don’t have to lie. that’s worse than saying you dislike it.',
'SYRETIA: i-it’s not like that.'], True)

define default_item = InventoryItem("", "", "View information about the items you've gathered here.", [""], False)
default inventory_list = [rites_of_cruelty, calling_card, shard_of_glass, lighter, jade_bracelet, old_cellphone, broken_pendant]

default current_item = default_item
default item_label = default_item.name
default item_text = default_item.description
default item_script = default_item.script
default can_show_script = default_item.is_locked

screen inventory(item_to_display, show_script):

    tag menu
    use game_menu(_("Inventory"))

    $ current_item = item_to_display
    $ item_label = current_item.name
    $ item_text = current_item.description
    $ item_script = current_item.script
    $ can_show_script = show_script
    
    style_prefix "inventory"

    hbox:

        ypos 150
        xpos 470
        xsize 1.0
        vbox:
            xsize 300

            for item in inventory_list:
                if item.is_locked != True:
                    textbutton _(get_item_name(item)): 
                        if current_item is not item:
                            selected False 
                        action ShowMenu('inventory', item, False)
               

        frame:
            xsize 900
            ysize 870
            xalign 1.0

            label get_item_name(current_item)
            frame:
                yoffset 90
                ysize 735
                background None
                padding (30,0)
                xsize 900
                

                viewport:
                    mousewheel True draggable True pagekeys True
                    scrollbars "vertical"
                    has vbox
                    spacing 20
                    align (0.0,0.0)

                    text get_item_description(current_item) xsize 800

                    if current_item is not rites_of_cruelty and current_item is not default_item:
                        textbutton _("Recollect").upper() selected False xsize 300 action ShowMenu('inventory', current_item, True)

                    if can_show_script == True:
                        image "gui/divider.png" ysize 2 xsize 790 xalign 0.5 
                        # viewport:
                        #     mousewheel True draggable True pagekeys True
                        #     scrollbars "vertical"
                        #     ymaximum 500
                        #     style_prefix "viewport"
                            
                        text get_readable_script(current_item) xsize 800

init python:

    def get_item_name(item):
        if item.is_locked == True:
            return "???"
        if item.is_locked == False:
            return item.name.upper()
    def get_item_description(item):
        if item.is_locked == True:
            return "???"
        if item.is_locked == False:
            return item.description

    def get_readable_script(item):
        item_script = ""
        for entry in item.script:

            #style speaker names
            entry = entry.replace('MOIRA:', '{color=[name_color_moira]}MOIRA:{/color}')
            entry = entry.replace('SYRETIA:', '{color=[name_color_syretia]}SYRETIA:{/color}')
            entry = entry.replace('FAUST:', '{color=[name_color_faust]}FAUST:{/color}')
            entry = entry.replace('AMARA:', '{color=[name_color_amara]}AMARA:{/color}')

            #add spacing between lines
            item_script = item_script + entry + '\n{vspace=20}'

        #remove the last blank line
        item_script = item_script[:len(item_script)-12]
        return item_script

    def show_item_script(item):
        show_item = True
        ShowMenu('inventory', current_item, True)

style inventory_button:
    xsize 1.0
    color gui.accent_color

style inventory_button_text:
    text_align 0.5

style inventory_label:
    background Frame("gui/map_header_bg.png", 0, 0)
    xfill True
    xpadding 30
    ypadding 10

style inventory_text:
    xfill True
