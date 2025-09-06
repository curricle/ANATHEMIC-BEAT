init python:
    class Rite:
        def __init__(self, name, description, description_2, is_locked, is_complete):
            self.name = name
            self.description = description
            self.description_2 = description_2
            self.is_locked = is_locked
            self.is_complete = is_complete

#define persistent.rites = rites_list
default persistent.rite__goethe_is_locked = True
default persistent.rite__library_is_locked = True
default persistent.rite__record_keepers_is_locked = True
default persistent.rite__old_world_is_locked = True
default persistent.rite__syretia_is_locked = True
default persistent.rite__amara_is_locked = True
default persistent.rite__faust_is_locked = True
default persistent.rite__moira_is_locked = True

default persistent.rite__goethe_is_complete = False
default persistent.rite__library_is_complete = False
default persistent.rite__record_keepers_is_complete = False
default persistent.rite__old_world_is_complete = False
default persistent.rite__syretia_is_complete = False
default persistent.rite__amara_is_complete = False
default persistent.rite__faust_is_complete = False
default persistent.rite__moira_is_complete = False

default rite__goethe = Rite("Goethe", "Amara and Syretia’s teacher. An old woman with a distant expression. She’s considered the greatest technician of the new era.", "She’s the greatest fount of Old World knowledge. She’s also Amara’s grandmother. Amara doesn’t get along with her at all, but Syretia enjoys every lesson. Syretia considers Goethe a mother-figure. She spends most of her time helping at the library.", persistent.rite__goethe_is_locked, persistent.rite__goethe_is_complete)
default rite__library = Rite("The Library", "Goethe’s resting place. A sprawling labyrinth. Syretia works here as a clerk. She’s well versed in all of the tomes here, but most especially, those in the restricted section.", "The Library is considered neutral ground. It’s seated in the middle of the city, and has its fair share of visitors. This is the only place where bounty hunters can collect their due, and the only place Recollection Officers can’t fine you for doing stupid shit. (Thank you for the vote of confidence, everyone.) (You know it’s true, Moira.)", persistent.rite__library_is_locked, persistent.rite__library_is_complete)
default rite__record_keepers = Rite("The Record Keepers", "The Record Keepers keep things orderly and in line. They have tasked themselves with the Herculean task of scrubbing the Old World from existence. Moira works for them. She says she’s just another foot soldier, but…those medals say otherwise.", 
'''The Record Keepers have an internal structure that is a nightmare to navigate. Moira says that at the end of the day, the biggest job distinction is whether or not you go out and collect. 

Recollection officers spend their days sifting through the ruins of the Old World for anything that could be useful. Or directly connected to something from the era. It’s a bit of a whatever, hand wave. After they bring it back and catalog it, the Keepers destroy it.''', persistent.rite__record_keepers_is_locked, persistent.rite__record_keepers_is_complete)
default rite__old_world = Rite("The Old World", "The Old World, the catch-all term for anything before Now. The New Era isn’t picky as to when it started, but it is awfully specific about how one should refer to anything before it did. The Old World is Syretia’s object of fascination. Her fever-pitch obsession is well known and well documented to everyone in the city. It doesn’t make her very popular, though.", 
'''The Old World is considered a source of magic. Magic doesn’t exist in the New Era, nor did it ever exist in the Old World, not like Amara makes it seem. His magic is based in medicine and in every precise stitch and knot. 

The New Era likes to think itself above the need for things like painkillers and tonics, with their new technology and all. But it still always comes crawling back to the old texts and the old material. Each member of the party has created their weapon of choice out of Old World ruins.''', persistent.rite__old_world_is_locked, persistent.rite__old_world_is_complete)
default rite__syretia = Rite("Syretia", "Goethe’s assistant. The protagonist of this cruel tale. (The protagonist? You’re always so dramatic, Amara.) A bit of a clumsy person, with a horrible obsessive streak. She’s the kind of person you would be uncomfortable bringing home because she will steal your emotional valuables. (You are also an asshole.)", "Her feelings do not match her words. She has a difficult time being totally honest with her emotions. It might stem from a desire to please others? If she doesn’t agree with what you’re saying, she has this tendency to tilt her head. It’s worse than actually being rejected. (It’s simply easier for me to convey myself through the written form, Faust. There’s no need to make it personal.)", persistent.rite__syretia_is_locked, persistent.rite__syretia_is_complete)
default rite__amara = Rite("Amara", '''Cool and uninterested in society, Amara shows a different face in the heat of battle. A complete blood knight with a modus operandi that doesn’t fit quite right. Childhood friends with Syretia.

Voted most likely to break a nail and cry about it.''', 
'''Amara and Syretia are childhood friends, Amara and Moira are adolescent enemies, and Amara and Faust are somewhere in between. He doesn’t think about people he doesn’t think are important. 

He will deny the assassination attempts, and he will deny the hookups behind rusting skylines. He cannot deny you, though. 

Despite his refusal to attend lessons and his less than stellar attitude about the Old World, he follows Syretia like a loyal hound. Call it guilt, call it love. Call it whatever you want. There’s something that Amara cannot compromise, and it is Syretia. 

Faust thinks his bad boy act is kind of cringe, and Moira would rather Amara stop getting in between the Record Keepers’ final objective for her, but whatever.''', persistent.rite__amara_is_locked, persistent.rite__amara_is_complete)
default rite__faust = Rite("Faust", '''A self-interested prima donna with a larger than life personality. Vivacious and bright, she acts like a sun to her less important moths, the humans in her gravitational field. A regular Library patron with quite the bounty hunter track record. She seems to have a finger in every pie.

Voted most likely to ghost you.''', 
'''Faust met Moira at a ball, one she was not invited to. Faust doesn’t need invitations to get access to high places. She’s a favorite bounty hunter, a princess of the silver screen. She’s got forums dedicated to her dramatic feats, and she’s considered a bit of a patron saint of weirdogirls. Everyone loves Faust! As they should! She’s their idol, their blinding light.

It’s a shame she doesn’t feel anything close back. It’s like, whatever, y’know? The world is so boring. It’s so plain. There’s nothing to do except be beautiful and perfect and wonderful, and that’s soooo hard, because she’s got that on lock. What a shame that no one else can be as beautiful and bright as her!

Mm. Or something like that.''', persistent.rite__faust_is_locked, persistent.rite__faust_is_complete)
default rite__moira = Rite("Moira", '''A Record Keeper with a proper head on her shoulders. She’s the quintessential guardian, always cleaning up New Era messes and people. It’s not that she does it out of love, though…there’s something about her that you can’t quite pinpoint. She’s serious and polite…but…. 

Voted most likely to hold your hair back over the toilet.''', 
'''Moira has met most of the party at different junctures of her life. She met Syretia at the Library, when she was a cadet. Syretia was younger then, Moira noted, and more withdrawn. It was difficult to get her to talk to anyone. Goethe chastised her regularly for her lack of customer service skills. 

She met Faust at a proper ball, falling all over herself down the stairs, drunk on bloodwine. Moira offered her arm, and since then Faust’s found it difficult to let go. 

She met Amara in her kitchen, his shadow leaving through the front door, a poisoned set of dinnerware in his wake. She caught him after the fact, every week, another unsuccessful attempt on her life. She let him come and go as he pleased.''', persistent.rite__moira_is_locked, persistent.rite__moira_is_complete)
define rite__default = Rite("Rite", "Select a rite to view its description.", "", False, True)

default rites_list = [rite__goethe, rite__library, rite__record_keepers, rite__old_world, rite__syretia, rite__amara, rite__faust, rite__moira]

screen rites(rite_to_display):

    tag menu
    use game_menu(_("Rites"))

    default current_rite = rite_to_display
    default rite_label = current_rite.name
    default rite_text = current_rite.description
    default rite_text_2 = current_rite.description_2
    
    style_prefix "rites"

    hbox:

        ypos 150
        xpos 470
        xsize 1.0
        vbox:
            xsize 300

            for rite in rites_list:
                textbutton _(get_rite_name(rite)): 
                    if current_rite is not rite:
                        selected False 
                    if rite.is_locked:
                        text_style "locked"
                    action ShowMenu('rites', rite)
               

        frame:
            xsize 900
            ysize 870
            xalign 1.0

            label get_rite_name(current_rite)
            frame:
                yoffset 90
                ysize 735
                background None
                padding (30,0)
                xsize 900

                viewport:
                    mousewheel True draggable True pagekeys True
                    scrollbars "vertical" yinitial 0.0
                    has vbox
                    spacing 20
                    align (0.0,0.0)
                
                    text get_rite_description(current_rite) xsize 800
                    
                    if current_rite.description_2 != "":
                        image "gui/divider.png" ysize 2 xsize 790 xalign 0.5
                        
                        text get_rite_description_2(current_rite) xsize 800

init python:

    def get_rite_name(rite):
        if rite.is_locked == True:
            return "???"
        if rite.is_locked == False:
            return rite.name.upper()
    def get_rite_description(rite):
        if rite.is_locked == True:
            return "???"
        if rite.is_locked == False:
            return rite.description
    def get_rite_description_2(rite):
        if rite.is_complete == True:
            return rite.description_2
        if rite.is_complete == False:
            return "???"

    def rite_tag(tag, argument, contents):
        color = dictionary_entry

        #TO DO: only have the coloring happen when the rite hasn't been previously unlocked. the way renpy does things sequentially is just making this slightly annoying bc it's EASY but the ping will say "rite unlocked!" and if you go to check without advancing the screen the rite will not be there on the first go round until you advance the screen
        # if argument == False:
        #     pass

        return[
    (renpy.TEXT_TAG, u"color={}".format(color))
    ] + contents + [
        (renpy.TEXT_TAG, u"/color"),
    ]
    config.custom_text_tags["rite"] = rite_tag

style rites_button:
    xsize 1.0
    color gui.accent_color

style rites_label:
    background Frame("gui/map_header_bg.png", 0, 0)
    xfill True
    xpadding 30
    ypadding 10

style rites_text:
    xfill True

style rites_button_text:
    text_align 0.5

style locked:
    is rites_button_text
    color name_color_default
    selected_color "#000"
    hover_color "#000"