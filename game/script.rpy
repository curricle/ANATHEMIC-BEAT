default system_status = "normal"

define name_color_default = "#b2a15b"
define name_color_generic = "#cccccc"
define name_color_syretia = "#7eed4a"
define name_color_moira = "#418bf7"
define name_color_amara = "#ff3939"
define name_color_faust = "#e5a93e"
define dictionary_entry = "#b2a15b"

define tone = "audio/sfx/tone.ogg"

define dialogue_prefix = "gui/dialogue_prefix.png"

init python:
    renpy.music.register_channel("boopvoice", "voice", loop=True)

    import functools
    def boop_voice(event, interact=True, boopfile=tone, **kwargs):
        if not interact:
            return
        if event == "show_done":
            renpy.sound.play(boopfile, channel='boopvoice', loop=True)
        elif event == "slow_done":
            renpy.sound.stop('boopvoice')

init:
    transform flip:
        xzoom -1.0

    transform closeup:
        zoom 1.4

    transform extremecloseup:
        zoom 1.6

define SYRETIA = Character("Syretia", who_color=name_color_syretia, namebox_background="gui/namebox_syretia.png", image="syretia", what_prefix="{image=gui/dialogue_prefix.png} ", callback=functools.partial(boop_voice, boopfile="audio/sfx/tone_alto.ogg"))
define AMARA = Character("Amara", who_color=name_color_amara, namebox_background="gui/namebox_amara.png", image="amara", what_prefix="{image=gui/dialogue_prefix.png} ", callback=functools.partial(boop_voice, boopfile="audio/sfx/tone_tenor.ogg"))
define MOIRA = Character("Moira", who_color=name_color_moira, namebox_background="gui/namebox_moira.png", image="moira", what_prefix="{image=gui/dialogue_prefix.png} ", callback=functools.partial(boop_voice, boopfile="audio/sfx/tone_baritone.ogg"))
define FAUST = Character("Faust", who_color=name_color_faust, namebox_background="gui/namebox_faust.png", image="faust", what_prefix="{image=gui/dialogue_prefix.png} ", callback=functools.partial(boop_voice, boopfile="audio/sfx/tone_soprano.ogg"))
define UNKNOWN = Character("???", who_color=name_color_generic, namebox_background="gui/namebox_generic.png", image="unknown", what_prefix="{image=gui/dialogue_prefix.png} ", callback=boop_voice)
define MOIRASBOSS = Character("Moira's Boss", who_color=name_color_generic, namebox_background="gui/namebox_generic.png", image="boss", what_prefix="{image=gui/dialogue_prefix.png} ", callback=boop_voice)
define REDACTED = Character("▮▮▮▮", who_color=name_color_generic, namebox_background="gui/namebox_generic.png", image="unknown", what_prefix="{image=gui/dialogue_prefix.png} ", callback=boop_voice)
define YOU = Character("You", who_color=name_color_generic, namebox_background="gui/namebox_generic.png", image="unknown", what_prefix="{image=gui/dialogue_prefix.png} ", callback=functools.partial(boop_voice, boopfile="audio/sfx/noise.ogg"))

default trust_moira = 0
default trust_faust = 0
default trust_amara = 0

default show_HUD = True


label start:

    $ quick_menu = False
    $ show_HUD = False

    scene black with fade

    label prologue:

        #"PROLOGUE"

        #[[background: black, staticy; white text]]
    
        $ system_status = "critical"
        play music "audio/music/02What do you hope to find(2024).wav"
        
        "you are dying." with pixellate

        $ show_HUD = True
        $ quick_menu = True

        scene black_bg with pixellate
        show screen hud()

        "it's a rather simple conclusion. almost feels a little pathetic, but here you are."

        #[[CG: syretia on the ceremonial slab, covered in overgrowth / plants / wires, more abstract the better. you can clearly see her chest, opened up and messy.]]"

        "heart out of your chest, {image=gui/name_unknown.png} holding it in {image=gui/name_unknown.png} hand and crying, all sad and weepy, like it wasn't {image=gui/name_unknown.png}’s fault and like you wouldn't even be here if it wasn't because of {image=gui/name_unknown.png}."

        "god. everything hurts. you put your hand to your lips. you actually can't move your hand. or your arm. or your anything."

        "you're all pieces, all severed at the joint, all mind and no body at all."

        REDACTED "this wasn't supposed to happen."

        #[[background: the lighthouse, inside. mess of a lab with broken windows and big machines and of course the slab. sprite is an amalgamation of all 3 party members with the face obscured by scribbles or something. just making it seem like this could be any of the 3 members AND you can’t see them clearly]]"
        scene bg slab corrupted with pixellate

        "i mean. yeah. it wasn't supposed to be you on the ceremonial slab, it wasn't supposed to be you powering an immaculate machine, a perfect machine, a forever and always machine."

        "it was supposed to be {image=gui/name_unknown.png}."

        "who's to say you were betrayed. who's to say you were entrapped."

        YOU "you could've cut my memory cord first, y'know."

        YOU "it would've been nicer."

        YOU "but you like playing with what you love."

        REDACTED "that's not...it."

        YOU "but i do too."

        REDACTED "wait."

        YOU "no."

        menu:

            "pick up the gun":
                pass

            "pick up the gun":
                pass

            "PICK UP THE GUN":
                pass

        REDACTED "shit."

        window hide
        $ show_HUD = False
        $ quick_menu = False

    label title_screen:

        scene black
        pause

        scene title screen
        pause    

        scene black
        pause 0.7

        stop music fadeout 3.0

    label day_01:

        scene day 1 with fade
        
        pause

        scene black

        $ system_status = "normal"
        $ show_HUD = True
        $ quick_menu = True

        window show fade

        SYRETIA "you know, there are better ways to catch my attention."

        #SFX: clang, clang, slice
        play sound "audio/sfx/clang light.mp3"
        queue sound "audio/sfx/clang light.mp3"
        queue sound "audio/sfx/clang heavy.mp3"

        #CG: a staff pressed against the barrel of a gun, SYRETIA is holding onto a ladder for dear life, one foot dangling precariously over a terrible fall. her assailant is the next level, ready to flee with his prize.
        #show cg gen 01 with vpunch
        scene black with vpunch


        AMARA "a gun? seriously?" 

        #SFX: gunshot, a thunk? like, something got hit
        play sound "audio/sfx/gunshot.wav"
        queue sound "audio/sfx/thud.ogg"

        pause

        SYRETIA "put the book down. i have it reserved."
        AMARA "listen, i know for a fact neither of us have a claim to this." 
        AMARA "isn’t that model for long range? "
        SYRETIA "mm. i suppose that’s right."
        SYRETIA "but i’m flexible."
        AMARA "hah! as if. you’ve been chasing me for much longer than more sensible people."

        
        #BACKGROUND: library, amara sprite. syretia icon in the text box
        scene bg library with dissolve
        show amara

        play music "audio/music/03Wandering Away(2024).wav"

        if persistent.rite__syretia_is_locked == True:
            $ renpy.notify("Rite unlocked!")
            play sound "audio/sfx/notify.ogg"
        $ persistent.rite__syretia_is_locked = False
        $ rite__syretia.is_locked = persistent.rite__syretia_is_locked
        
        SYRETIA "c’mon. it’s because you’re so cute."
        SYRETIA "and you have my book."

        if persistent.rite__amara_is_locked == True:
            $ renpy.notify("Rite unlocked!")
            play sound "audio/sfx/notify.ogg"
        $ persistent.rite__amara_is_locked = False
        $ rite__amara.is_locked = persistent.rite__amara_is_locked
        
        AMARA "you are so insufferable."
        AMARA "i didn’t want to do this, but."
        AMARA "don’t follow me." 
        SYRETIA "huh?" 

        #SPRITE CHANGE, amara holding a bomb activator thing. it has to look stupid.
        show amara detonator

        SYRETIA "SERIOUSLY?" 

        #SFX: shake shake shake, stuff falling
        play sound "audio/sfx/explosion 1.ogg"
        show bg library with vpunch
        pause 0.5
        play sound "audio/sfx/explosion 2.ogg"
        show bg library with vpunch
        pause 0.5
        play sound "audio/sfx/explosion 3.ogg"
        show bg library with vpunch
        pause 0.5

        AMARA "i’m taking this whole place down with me. "
        AMARA "so. what’s it going to be, syretia? "
        SYRETIA "i’ve always thought dying together was the pinnacle of romance."
        MOIRA "too bad i’ll have to cut this love affair short."

        #SFX: a body falling. 
        #SPRITE CHANGE, amara sinking to the floor, replaced with moira sprite
        show amara detonator with vpunch
        pause 0.5
        hide amara with easeoutbottom
        play sound "audio/sfx/body_fall.wav"
        pause 0.5
        show moira with easeinbottom

        if persistent.rite__moira_is_locked == True:
            $ renpy.notify("Rite unlocked!")
            play sound "audio/sfx/notify.ogg"
        $ persistent.rite__moira_is_locked = False
        $ rite__moira.is_locked = persistent.rite__moira_is_locked
        
        MOIRA "are you going to come along quietly?"

        show moira with easeoutright:
            xalign -0.2
            flip
        show amara with easeinbottom
        show amara with easeoutleft:
            xalign 1.1

        AMARA "no……….."
        
        SYRETIA "also no…thank you for the book, amara."

        #[[ITEM GET: rites of cruelty]]
        $ renpy.notify("Inventory updated!")
        play sound "audio/sfx/notify.ogg"
        $ rites_of_cruelty.is_locked = False

        if persistent.rite__faust_is_locked == True:
            $ renpy.notify("Rite unlocked!")
            play sound "audio/sfx/notify.ogg"
        $ persistent.rite__faust_is_locked = False
        $ rite__faust.is_locked = False
        
        FAUST "seriously! that wasn’t fair, moira. i already called dibs on him!"
        MOIRA "the law does not honor “dibs”, sojourner. "

        show faust with easeinbottom:
            xalign 0.5
        FAUST "ugh, gross. sooo lame. this is why you should’ve just stuck with me, amara."
        AMARA "and get traded off for a shitty bounty?"
        AMARA "no thanks."
        SYRETIA "you guys are so loud."

        if persistent.rite__library_is_locked == True:
            $ renpy.notify("Rite unlocked!")
            play sound "audio/sfx/notify.ogg"
        $ persistent.rite__library_is_locked = False
        $ rite__library.is_locked = False
        
        SYRETIA "did you forget you’re in a {rite=persistent.rite__library_is_locked}library{/rite}. :/ "
        SYRETIA "it’s bad manners to be so annoying in the quiet area."

        #SPRITE: all three characters with -_- faces . like the sillier the better

        SYRETIA "i got what i wanted at least."
        AMARA "can you give that back."
        SYRETIA "no."
        MOIRA "that’s contraband material, and i am requesting you return it to its proper section."
        SYRETIA "a request means i can still say no."
        MOIRA "i am demanding, then."
        FAUST "“rites of cruelty?” seems kinda hardcore."
        SYRETIA "!! how did you…"
        FAUST "on the sixth day, i found light, on the seventh day, it devoured me."
        FAUST "so…like…what’s it supposed to be? "
        FAUST "nonfic?"
        FAUST "hisrevi?" 
        MOIRA "what…are you saying? "
        FAUST "nonfiction, historical revision, etc. et al."
        FAUST "after skimming, looks kinda boring."
        SYRETIA "it’s not boring!" 

        if persistent.rite__old_world_is_locked == True:
            $ renpy.notify("Rite unlocked!")
            play sound "audio/sfx/notify.ogg"
        $ persistent.rite__old_world_is_locked = False
        $ rite__old_world.is_locked = False

        SYRETIA "this is peak understanding of {rite}old world{/rite} culture and its consequences on the modern era!"
        SYRETIA "it’s super important for the collector types (like me and idiot mcgee over there) so show it some more respect."
        FAUST "…"
        MOIRA "…"
        AMARA "idiot…mcgee…"
        FAUST "here you go."
        MOIRA "thank you."

        hide moira with moveoutright
        hide faust with moveoutright

        SYRETIA "waaaaaaait!!!!!!"
        AMARA "waaaaaaait!!!!!!"

        scene bg library exterior with fade

        MOIRASBOSS "i really think you should take all three of them in."
        MOIRASBOSS "when will you have another opportunity like this?"

        show faust at offscreenright
        show moira

        MOIRA "i understand…"

        show faust with easeinright:
            xalign 1.3

        MOIRA "but i feel that if i let them play a bit longer, i’ll get something more out of it."

        show faust with easeinright:
            xalign 1.2

        MOIRASBOSS "and if you do not?"

        show faust with easeinright:
            xalign 1.1

        MOIRA "then i will bring them all in."

        show faust with easeinright:
            xalign 0.85

        FAUST "haiiiiii."
        FAUST "already working on that exit strat?"

        show moira with easeoutright:
            xalign -0.2
            flip

        MOIRA "god."
        MOIRA "how long have you been out here?"
        FAUST "marmar and syrechi are fighting over the tablet. i’m letting them read it. " 
        MOIRA "so…"
        MOIRA "what do you think about their suggestion?"
        FAUST "to travel together? yawn."
        FAUST "seems like kinda of a pain."
        MOIRA "i’m surprised you’re not all for it."
        MOIRA "more opportunities to be a nuisance outside of the city."
        FAUST "i suppose."
        FAUST "but it’s not fun to not have an audience, y’know."
        FAUST "what’s out there?"
        FAUST "tumbleweeds? decrepit buildings? booooring."
        FAUST "i’m surprised you brought it up."
        MOIRA "you say that like i have an agenda."
        FAUST "you always have an agenda, moimoi." 
        FAUST "it’s the thing i like best about you."
        FAUST "you don’t like pretending to be human."
        FAUST "not like everyone else."
        MOIRA "faust."
        FAUST "hehe. sorry, sorry."

        #SFX: shuffle shuffle, steps becoming louder. amara’s sprite slinking in.
        show amara at offscreenright
        pause 0.2
        show amara with easeinright:
            xalign 1.6
        pause 0.2
        show amara with easeinright:
            xalign 1.4
        pause 0.2
        show amara with easeinright:
            xalign 1.1
        show faust with easeinright:
            xalign 0.4
            flip
        show moira with easeinright:
            xalign -0.3

        AMARA "so…are you taking me to jail, or what?"
        AMARA "considering no one else has made a big deal out of me breaking into the top secret blah blah section, i’m guessing no."
        SYRETIA "i got all my stuff ready to go. "
        MOIRA "great."
        MOIRA "the lighthouse is a particularly important relic of the old world. if you were serious about making your pilgrimage, i’d rather take the time out of my busy schedule to escort you."
        SYRETIA "this is why it’s good to have friends in high places, amara."
        AMARA "old world pig."
        MOIRA "cute."
        FAUST "it beats being here for the festival."
        FAUST "so i’m game to go, too."
        SYRETIA "right! the festival is such a pain to manage."

        if persistent.rite__goethe_is_locked == True:
            $ renpy.notify("Rite unlocked!")
            play sound "audio/sfx/notify.ogg"
        $ persistent.rite__goethe_is_locked = False
        $ rite__goethe.is_locked = False
        
        SYRETIA "i hope {rite}goethe{/rite} will be fine taking care of it on her own this year."
        
        AMARA "you say that like you did anything of value the last ten years."
        SYRETIA "i’m a vital member of this community, mar."
        AMARA "the festival will go on without you."

        #DAY 1 CHOICES
        menu:

            "but i've never missed the festival.":
                jump ive_never_missed

            "you’re only saying that because you’re a hater":
                jump youre_a_hater

            "that’s true…and this is more exciting!":
                jump this_is_more_exciting
            
        #CHOICE A: but i’ve never missed the festival.
        label ive_never_missed:
            SYRETIA "it’s important to me, and to goethe."

            SYRETIA "it’s the one time in a year that you get to really hear about the old world."

            SYRETIA "we get to offer our respects to those we have left behind."

            MOIRA "you’re awfully devout for someone who was caught breaking into the restricted section this morning."

            SYRETIA "is that not just another form of worship?"

            MOIRA "i do not think so."

            MOIRA "but it would make you a fantastic recollection officer."

            AMARA "don’t inflate her ego."

            FAUST "a rl shrine maiden…"

            jump day_01_02

        #CHOICE B: you’re only saying that because you’re a hater.
        label youre_a_hater:

            SYRETIA "did you have a bad festival experience once, amara?"

            SYRETIA "a cute boy up and leave you during the fireworks?"

            AMARA "no."

            AMARA "i find all of it asinine."

            AMARA "the old world is old for a reason. there’s no need to celebrate it once a year."

            AMARA "especially when we do everything in our power to pretend it never existed."

            AMARA "seems counterproductive."

            SYRETIA "okay so a cute girl left you. tragic."

            SYRETIA "did you scare her away with your doomposting."

            jump day_01_02

        #CHOICE C: that’s true…and this is more exciting!
        label this_is_more_exciting:
            SYRETIA "while that is correct, i do enjoy it every year."

            SYRETIA "it’ll be sad not helping prepare for it, but i’m excited to see where this journey takes us."

            SYRETIA "it’s been a dream of mine to visit the lighthouse."

            FAUST "that’s surprisingly idealistic of you."

            FAUST "most people don’t even know it exists."

            FAUST "so to have dreams of visiting…i dunno. seems kind of weird."

            MOIRA "it does seem like you know more than you let on, syretia."

            SYRETIA "i am an open book, truly and sincerely."

            SYRETIA "i am motivated by the unknown."

            FAUST "the ladder of success is not climbed half heartedly!"

            SYRETIA "exactly! ♥️"

            jump day_01_02

        label day_01_02:

            AMARA "wow."

            FAUST "so…why are you coming, like. aside from being a prisoner of non-war."

            FAUST "i’d think the kalmia of eternity had a trick or three up his sleeve to get out of this situation."

            AMARA "i have my reasons."

            MOIRA "great."

            SYRETIA "the kalmia of eternity."

            AMARA "ignore her. she’s embarrassing."

            FAUST "awww. you don’t like your title, little prince."

            AMARA "do you hear anything, moira? something annoying? buzzing? fly-like."

            MOIRA "i do not."

            SYRETIA "ahaha…"

            SYRETIA "you guys are always so mean to faust."

            FAUST "i knoooow. it’s really the worst."

            FAUST "as if it’s my fault for being the most cutest in the world."

            SYRETIA "most…cutest…"

            AMARA "ugh."

            AMARA "i’m coming because i don’t have an option."

            AMARA "if i make a break for it, moira will not hesitate to kill me."

            MOIRA "i’m glad you understand the situation you’re in."

            AMARA "of course, lady blue."

            SYRETIA "you guys are really embarrassing me with this can we like. leave."

            jump day_01_map

        label day_01_map:
            scene bg map flat with fade 
            play music "audio/music/08Ever.wav"

            $ Hide("hud")
            hide window

            call screen map(1, default_location)

        label warehouse:

            scene bg warehouse with fade
            $ warehouse.visited = True

            SYRETIA "wow. this place looks like shit."

            show faust with easeinbottom:
                xalign 0.5

            FAUST "it looks like it’s been condemned foreverrrr. why don’t they just tear it down?"

            show amara with easeinright:
                xalign 1.0

            AMARA "because it’s become a public landmark. i heard there’s a phone booth around."

            AMARA "here."

            AMARA "apparently you can talk to a dead girl and book a double suicide."

            FAUST "wow…that’s pretty hardcore."

            SYRETIA "hey…wait. what’s this?"



            #"ITEM GET: calling card"
            $ renpy.notify("Inventory updated!")
            play sound "audio/sfx/notify.ogg"
            $ calling_card.is_locked = False



            MOIRA "watch out!"

            SYRETIA "shit–"

            show moira with easeinright:
                xalign 0.0
            pause 0.2

            #SFX: Crumbling, falling, screenshake
            play sound "audio/sfx/explosion 1.ogg"
            scene bg warehouse with vpunch
            pause 1.5

            show moira with easeinbottom:
                xalign 0.5
            
            MOIRA "you really need to be careful. the buildings around here are falling apart."

            SYRETIA "t…thanks."

            SYRETIA "(how can i tell her that her coming and holding up this slab of concrete with one hand is insanely sexy?!??!)"

            MOIRA "just be more careful about your surroundings."

            SYRETIA "right."

            jump day_01_map
        
        label bridge:

            scene bg bridge with fade
            $ bridge.visited = True

            show moira

            MOIRA "watch your step, syretia."

            show amara:
                xalign -0.1
                flip

            AMARA "you’d have a better time of it putting her on a leash."

            show faust:
                xalign 1.1

            FAUST "…"

            SYRETIA "…"

            MOIRA "…"

            AMARA "there’s a missing panel up ahead."

            SYRETIA "i can see it."

            FAUST "moimoi, what used to be here?"

            MOIRA "there used to be a port town. can you see all the abandoned ships?"

            FAUST "woooow. that’s pretty far out."

            FAUST "kinda crazy that this was a port town."

            FAUST "especially since we’re going the opposite way, to the lighthouse."

            FAUST "you’d think the lighthouse would be somewhere more…useful…"

            MOIRA "everything is either useful or useless to faust."

            MOIRA "it’d be best if you ignored her."

            FAUST "cruel, and sooo mean."

            FAUST "that’s just life, though. it’s either useful to me, or useless to me. what’s the point in entertaining something useless."

            SYRETIA "(she says that with so much confidence.)"

            SYRETIA "(faust paints a particularly striking picture against the fake coastline.)"

            FAUST "where do you think you stand on that continuum, syrechi."

            SYRETIA "useful, obviously."

            FAUST "that’s a good answer! ♥️"

            AMARA "sigh…"

            #"ITEM GET: shard of glass."
            $ renpy.notify("Inventory updated!")
            $ shard_of_glass.is_locked = False
            play sound "audio/sfx/notify.ogg"

            jump day_01_map

        label city:

            scene bg city with fade 
            $ city.visited = True

            show moira

            MOIRA "this is a good place to set up camp."

            if persistent.rite__record_keepers_is_locked == True:
                $ renpy.notify("Rite unlocked!")
                play sound "audio/sfx/notify.ogg"
            $ persistent.rite__record_keepers_is_locked = False
            $ rite__record_keepers.is_locked = False

            show amara with easeinleft:
                xalign -0.1
                flip
            
            show moira with easeinleft:
                xalign 1.1

            AMARA "this is the best the {rite}old world knights{/rite} have to offer?"

            MOIRA "i could put you in a body bag and make this a lot easier for me."

            AMARA "you are an awful woman."

            MOIRA "and you are an awful man."

            SYRETIA "the wind is nice here."

            show faust with easeinbottom

            FAUST "did you know that all of the smoke comes up from the south? this is a pretty bad place to be this time of year."

            SYRETIA "you travel a lot, faust?"

            FAUST "of course. it’s part of the job."

            MOIRA "which is to say…she’s unemployed."

            show faust:
                xalign 0.37
            show faust with ease:
                flip
                xalign 0.35


            FAUST "g-geh! globetrotting is a completely respectable sort of employment, moimoi."

            MOIRA "bounty hunters should just accept the commission’s request already and become official."

            MOIRA "it really is a pain dealing with all of you."

            FAUST "aww, are you the one assigned to my case? that’s sooo sweet, moimoi!."

            SYRETIA "ahaha…"



            #[[ITEM GET: lighter ]]"
            $ renpy.notify("Inventory updated!")
            $ lighter.is_locked = False
            play sound "audio/sfx/notify.ogg"

            show amara with easeinright:
                xalign -0.13


            SYRETIA "(it looks like amara is pretty uncomfortable right now…he keeps pulling at his hair.)"

            SYRETIA "amara…could it be that you have never gone camping before?"

            AMARA "tch. as if i would ever have to."

            show faust with ease:
                xalign 0.4
            show faust:
                xalign 0.55
                xzoom 1.0
                
                

            FAUST "i mean, you are a bit of a rich boy. i don’t see the opportunity ever coming up."

            AMARA "it’s not that camping would be difficult for me, or anything."

            AMARA "it’s just a bit frustrating that i cannot be more helpful."

            AMARA "i am truly at your mercy here."

            FAUST "ahaha…cute."

            FAUST "who would have thought the prince of darkness was so cute."

            MOIRA "i fail to see the adjective qualifier here."

            MOIRA "camp is ready."

            stop music

            jump day_02
