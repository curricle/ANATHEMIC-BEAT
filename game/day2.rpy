label day_02:
    
    window hide
    $ show_HUD = False
    $ quick_menu = False

    scene day 2 with fade
    
    pause

    scene bg camp one with fade
    

    $ system_status = "normal"
    $ show_HUD = True
    $ quick_menu = True

    play music "audio/music/04what we remember(2024).wav"

    SYRETIA "so, from here it looks like there’s still at least two days of travel."

    SYRETIA "three, if we’re unlucky."

    show moira:
        xalign 0.5
        flip

    MOIRA "mm. we have two options. if we go this way…"

    MOIRA "we’ll pass through the drylands and the glass sea."

    show faust with easeinleft:
        xalign 0.9
        flip

    FAUST "oo~h! the glass sea!"

    FAUST "i haven’t been there in a hot sec."

    MOIRA "that’s restricted territory."

    show faust:
        xalign 1.0
        xzoom 1.0

    FAUST "etoooo…bweh."

    MOIRA "i’m–i’m being serious."

    "she keeps her voice steady, but you can see the gears turning in her head. if moira’s gaze unnerved faust in any way, she didn’t show it."

    FAUST "it was a nice little day trip."

    FAUST "i had a bounty past the drylands, so i thought it’d be nice to see how far i could go."

    FAUST "i did get a personal escort back, though."

    FAUST "which was soooo lame."

    MOIRA "it’s for your safety."

    MOIRA "we don’t allow people to go past the drylands on a good day, for god’s sake."

    show faust:
        xalign 0.9
        flip

    FAUST "safety smchaefty. that’s so boring! there’s stuff out there, stuff i wanna see."

    FAUST "is it so bad to wanna see what the world has to offer?"

    "her attitude is contagious. moira is unimpressed."

    "amara…on the other hand."

    scene bg camp two with dissolve

    "you have to stifle your laugh. the prince of darkness is curled in on himself, away from the hustle and bustle of the campfire. you leave faust and moira to their debate on the legality and morality of adventure, and make your way to amara."

    show amara with dissolve

    AMARA "have you come to gloat, syre."

    "he cradles his staff. he glares from his veil of hair."

    SYRETIA "i have not, mar."

    AMARA "then…?"

    SYRETIA "you’re such a spoilsport, y’know."

    "you take a seat next to him, rest your chin on your pulled in knees."

    AMARA "forgive me for not being particularly interested in any of this nonsense."

    AMARA "or for not being the greatest fan of the great outdoors."

    SYRETIA "this is what happens when you skip field trips."

    SYRETIA "goethe always said that we would have to learn how to fend for ourselves one day, and here you are…"

    SYRETIA "the prime example of what happens when you don’t."

    SYRETIA "kind of sad."

    AMARA "groan. gross. annoying."

    SYRETIA "tell me i’m wrong."

    AMARA "you’re wrong."

    SYRETIA "it’s hard to take you seriously when you’re clearly sulking."

    AMARA "you said you weren’t here to gloat."

    SYRETIA "i did, huh."

    SYRETIA "seriously, though."

    SYRETIA "the amara i know would not be here."

    SYRETIA "he would be doing whatever it is you do when you’re not at the library."

    SYRETIA "he would be berating me for pursuing this at all."

    SYRETIA "you…know?"

    AMARA "i believe i have been doing that."

    AMARA "you have been pointedly ignoring my complaints."

    "he looks at you, really looks at you."

    AMARA "you’re making the wrong choice."

    SYRETIA "paranoid as always."

    "a stalemate."

    AMARA "as you were, then."

    SYRETIA "as i was, fine."

    MOIRA "there you two are."

    show moira with easeinleft:
        xalign -0.2
        flip

    MOIRA "i have some dinner, if you’d like to partake."

    MOIRA "are you ready to join us, amara?"

    AMARA "i suppose i am."

    MOIRA "great."

    "she smiles politely, in the same manner you assume she herds children in."

    "the three of you make your way back to the fire."

    scene bg camp three with dissolve

    "moira has prepared a small feast."

    "there’s enough for everyone to pick at. faust has already started eating."

    show faust:
        xalign 1.2

    FAUST "i didn’t think recolloffis would be so good at this kinda stuff!"

    FAUST "marry me, miss moira!"

    show moira:
        xalign 0.7
        flip
    hide faust
    show faust:
        xalign 1.1

    MOIRA "absolutely not."

    MOIRA "most recollection officers do not enjoy this sort of work."

    FAUST "even more so, you gotta give me a chance~"

    show amara:
        xalign -0.15
        flip

    AMARA "…mm."

    AMARA "not bad."

    SYRETIA "that’s high praise, coming from him."

    MOIRA "someone in my station should be able to do this much."

    SYRETIA "(even though she’s got that whatever attitude about it, she seems pretty proud…)"

    MOIRA "syretia, will you be eating? it’ll get cold."

    SYRETIA "…right."

    #"[poorly drawn camp cg]"

    SYRETIA "eat your vegetables, mar."

    AMARA "where did she even get these…"

    FAUST "moimoi, i’m getting 2nds."

    MOIRA "can you finish what you have first…"

    scene bg camp four with dissolve

    SYRETIA "(moira is something else…)"

    SYRETIA "(newworld tech is terrifying.)"

    show faust:
        xalign 0.55

    FAUST "are you heading to bed?"

    FAUST "it really pays to have a personal guide, huh syrechi?"

    FAUST "the fact we get little houses, sooo kyawawa."

    SYRETIA "…yeah."

    SYRETIA "little houses. right."

    SYRETIA "(i wish she was joking but this is ridiculous.)"

    FAUST "did you pick your roomfie for tonight?"

    FAUST "come over, we can have girl talk! ♥️"

    SYRETIA "(hmm…that’s true. i should probably…figure this out.)"

    menu:
        "let’s keep this pg. moira’s the safest bet.":
            jump choice_moira
        "you technically know amara the most out of the three…so…………":
            jump choice_amara
        "girl talk…huh…have you ever had that? let’s try it with faust.":
            jump choice_faust

    label choice_moira:

        SYRETIA "i’ll stay with moira."

        FAUST "booo. you’re no fun at all!"

        FAUST "she’s set up by the edge over there."

        "she waves you away with a pout."

        stop music fadeout 1.0
        queue music "audio/music/05I Fear Tomorrow(2024).wav" fadein 0.5

        scene bg camp five with fade

        "you follow her halfhearted instructions to where a small house stood. against the decaying skyscrapers and cruel jagged earth, it looked so ridiculous."

        show moira

        MOIRA "oh."

        MOIRA "i thought you would’ve found a better place to rest."

        SYRETIA "what’s better than this?"

        SYRETIA "an escort and her charge?"

        MOIRA "hmm."

        MOIRA "peace and quiet?"

        SYRETIA "will you be keeping me up all night, miss recollection officer?"

        "moira smiles thinly."

        "the act doesn’t reach her eyes. they’re sharp and wary."

        "despite her cool demeanor, she makes sure to keep you at arm’s length."

        "even when she opens the door to her newtech home and lets you in, she’s careful not to touch you."

        scene bg house moira sunset with fade

        SYRETIA "it’s a joke."

        show moira

        MOIRA "i’m glad you have a proper job."

        SYRETIA "i do not have the backbone for comedy."

        "you think it’s an interesting change from the woman who held up a concrete slab over you."

        MOIRA "do you mind if i do my drills?"

        SYRETIA "no, go ahead."

        hide moira

        "the two of you fall into an uncomfortable silence."

        "moira does her push ups and her stretches and her sit ups perfectly."

        "you take apart your gun and perform your self taught maintenance."

        "it’s sloppy and half-hearted because you can’t stop looking at the curve of her arms or the stretch of skin that peeks out from her regulation shirt."

        show moira

        MOIRA "syretia?"

        SYRETIA "pardon?"

        MOIRA "so formal."

        MOIRA "you’ve been twisting that piece for a while now."

        MOIRA "you’ll whittle it to nothing if you keep going."

        SYRETIA "…thanks."

        #animation here of moira going side to side
        "moira doesn’t stop moving. she goes from wall to wall, picking up weights, putting them away, setting out laundry, folding it after."

        hide moira

        "she disappears behind the bathroom door."

        "by the time she’s ready for bed, you’ve flopped over on your stomach, curled up on the fur rug."

        MOIRA "are you going to shower?"

        SYRETIA "yeah, yeah."

        SYRETIA "in a bit."

        MOIRA "no time like the present."

        "she doesn’t roll you there, like you would’ve expected amara to do, or drag the rug toward the door, like faust would’ve."

        "she just waits for you to get up. she heads over to the kitchenette and pours herself a glass of water."

        "nothing else."

        "fine."

        "you get up."

        ">"

        ">>"

        ">>>"

        scene bg bed moira sunset with fade

        "she sleeps on the floor. you don’t think it’s fair, because there’s a big enough bed."

        "she says, it’s fine. it’s easier on my back. there’s too many pillows, anyways."

        "sure, like this entire newera cottage wasn’t tailor made to her needs."

        SYRETIA "c’mon."

        SYRETIA "they obviously made this for you."

        MOIRA "your concern isn’t necessary."

        MOIRA "go to bed."

        SYRETIA "then…"

        menu:
            "let’s play 20 questions.":
                $ trust_moira = trust_moira + 50
            "fine. i’ll go to bed.":
                jump moira_bed

        MOIRA "20 questions."

        MOIRA "that’s kind of childish."

        SYRETIA "you’re the one i know the least."

        MOIRA "that’s true."

        MOIRA "maybe that’s what i want."

        SYRETIA "well i don’t."

        SYRETIA "i’ll even let you ask the first question."

        SYRETIA "so?"

        "you hear her shuffle from below."

        "she pulls herself up, and presses her back against the side of the bed."

        "she doesn’t face you."

        MOIRA "what do you think about the record keepers?"

        menu:
            "recollection officers are pretty unpopular.": #[+50 TRUST]
                $ trust_moira = trust_moira + 50

            "i don’t really think about them.": #[+25 TRUST]
                $ trust_moira = trust_moira + 25

            "they’re kind of annoying.": #[+0 TRUST]
                pass

        MOIRA "do you hate the old world."


        menu:
            "does it matter?":
                $ trust_moira = trust_moira + 50

            "i do.":
                $ trust_moira = trust_moira + 25

            "i don’t.":
                pass


        SYRETIA "you ended up taking two questions."

        SYRETIA "kinda eager for someone who didn’t want to play."

        MOIRA "you’re easy to interrogate."

        SYRETIA "hmm."


        menu:
            "what’s your relationship with faust":
                pass


        MOIRA "mortal enemies."

        SYRETIA "seriously."

        MOIRA "more than lovers, less than friends?"

        SYRETIA "i can tell this is a sore subject."


        menu:
            "what’s your relationship with amara":
                pass

        MOIRA "the kalmia?"

        SYRETIA "you call him that too."

        MOIRA "is that a follow up, or a comment."

        SYRETIA "i just think it’s weird."

        SYRETIA "he’s just amara."

        menu:
            "what do you think of me":
                pass

        MOIRA "direct."

        SYRETIA "the rules state you gotta answer."

        MOIRA "and if i pass?"

        SYRETIA "you think so little of me?"

        "she laughs. at least you think she does."

        "her shoulders move up, down. a scoff."

        MOIRA "you are…interesting."

        MOIRA "a bit of an open book."

        MOIRA "one i would not mind thumbing through."

        MOIRA "heh."

        SYRETIA "wow."

        MOIRA "then, i will return the favor."

        MOIRA "what do you think of me?"


        menu:
            "i’m not sure yet.":
                $ trust_moira = trust_moira + 50
                jump moira_unsure
            "you’re like what i expected.":
                jump moira_expected

        label moira_unsure:
            MOIRA "oh?"

            SYRETIA "you’re weird, miss moira."

            MOIRA "not the nicest way to put it."

            MOIRA "i get that this is not an ideal situation."

            MOIRA "also."

            "she finally turns around."

            show moira with easeinbottom

            "she digs her arm into the bed, helps prop herself back up."

            MOIRA "miss moira?"

            MOIRA "politest i’ve ever heard you."

            SYRETIA "is that a bad thing?"

            SYRETIA "a good thing?"

            SYRETIA "a maybe you’ll come into your own bed thing?"

            MOIRA "more of the latter than the former."

            MOIRA "scoot over."

            "you do."

            hide moira with easeoutbottom

            jump questions_continued

        label moira_expected:

            MOIRA "oh?"

            MOIRA "very interesting."

            "you wish you said something else."

            "she tilts her head back, just a bit."

            jump questions_continued

        label questions_continued:

            MOIRA "this is a bit heavy, huh."

            MOIRA "what’s your favorite color."

            SYRETIA "(it’s hard to think about that when you can’t stop looking at her back.)"

            SYRETIA "(despite her coming under the covers, she doesn’t face you...)"

            SYRETIA "(you want to press your hand against the space between shoulder blades.)"

            SYRETIA "(you want to tell her, didn’t someone tell you it’s rude to not look at the person you’re talking to?)"

            SYRETIA "red."

            SYRETIA "next question."

            SYRETIA "why did you decide to escort me?"

            MOIRA "that’s…"

            MOIRA "it just worked out."

            SYRETIA "i…see."

            MOIRA "good night, syretia."

            "how you were supposed to go to sleep after all that."

            "you shoot a prayer to your old world favorites. oh saint charli."

            "please let the feeling pass."

            "you have a goal. you have a dream. you have a duty."

            "an obligation? to those who have left you behind."

            "you hold rites of cruelty close to your chest and shut your eyes."

            jump day_02_map

        label moira_bed:

            MOIRA "good night, syretia."

            SYRETIA "night."

            jump day_02_map

        #"[SCENE END, DAY 2 MAP]"

    label choice_amara:

        SYRETIA "i’ll…stay with amara..."

        FAUST "haaah. could it be that…"

        SYRETIA "whatever you’re thinking, no."

        FAUST "ehhh? seriously."

        FAUST "that’s a shame. he’s real cute."

        SYRETIA "now you don’t have to lie."

        "faust sticks her tongue out. she waves you away with a pout."

        play music "audio/music/06When you_re gone nothing feels right(2024).wav"

        hide faust

        "you follow her halfhearted instructions to where a small house stood. against the decaying skyscrapers and cruel jagged earth, it looked so ridiculous."

        "you don’t knock."

        show amara

        AMARA "privacy?"

        SYRETIA "you left the door unlocked."

        SYRETIA "as always."

        AMARA "tch. i didn’t think you’d come all the way over here."

        AMARA "you have a bad habit, syre."

        SYRETIA "you too, mar."

        "your gaze flickers over to the two futons."

        SYRETIA "aww."

        AMARA "it’s not for you."

        "his denial isn’t fast enough. you don’t let him get away with it."

        "in a blink of an eye, you’re across the room."

        AMARA "please stop pinching my cheeks."

        "except it’s garbled due to your interference."

        AMARA "syre. i’m serious."

        AMARA "you need to reconsider this."

        "you back off."

        SYRETIA "are you having a moment, mar."

        AMARA "i told you already, you’re making the wrong choice."

        AMARA "you’re taking this too lightly."

        AMARA "it’s frustrating to see you galaviating with the record keepers, like nothing’s wrong–"

        SYRETIA "but nothing is wrong, amara."

        SYRETIA "i’m not stupid, i know that she’s not here out of the goodness of her heart."

        SYRETIA "and i’m sure faust has her reasons."

        SYRETIA "she always does."

        AMARA "then?"

        AMARA "why do you insist on continuing this farce?"

        "you grit your teeth."

        SYRETIA "mar. we’re partners, you and i."

        SYRETIA "it’s always been our goal to be the top scholars of the old world."

        SYRETIA "do you not want to visit the lighthouse? its final relic?"

        AMARA "if we make it there alive."

        AMARA "i’m going to make sure i don’t leave there alive."

        SYRETIA "is that a threat."

        AMARA "it’s a promise."

        "the two of you haven’t fought like this since he left goethe’s."

        "was this a fight?"

        "was there anything to win at the end of the bout?"

        "without his layers, amara looks pathetic."

        "vulnerable. you’ve never thought that, but right now…"

        SYRETIA "mar."

        "he doesn’t look at you. he fiddles with his staff."

        "his shoulders soften."

        "he sighs."

        #[[THIS CAN BE SHOWN BY PANNING THE CAMERA SIDE TO SIDE FROM THE SCREEN?]]"

        AMARA "syre."

        SYRETIA "mar."

        SYRETIA "how about this."

        SYRETIA "let’s break it down."

        AMARA "okay."

        AMARA "let’s."

        scene bg bed moira night with fade

        "the two of you make your way to the futon."

        "you sit back to back."

        "he’s taller than you, always has been."

        "you breathe in,"

        "he breathes out."

        SYRETIA "what has you so frazzled, mar?"

        menu:
            "is it faust?":
                pass

        AMARA "despite faust’s presence in our merry little band, she’s the least of my worries."

        AMARA "faust is an aggravating woman in all respects."

        AMARA "no, i’m not upset she stole my wallet."

        SYRETIA "mar."

        SYRETIA "you made out with her behind the library dumpsters and then installed a minefield in the surrounding 10 by 10 area after you realized she stole your wallet."

        SYRETIA "how did the two of you even meet?"

        AMARA "it’s n-not important."

        SYRETIA "heh."

        SYRETIA "i’m guessing on a hunt."

        SYRETIA "since you’re not at the library anymore."

        AMARA "we said were unpacking your situation, not mine."

        SYRETIA "touchy~"

        SYRETIA "faust is pretty weird."

        AMARA "i didn’t say that much."

        SYRETIA "she is."

        SYRETIA "i have a hard time talking to her."

        SYRETIA "sometimes i’ll say something, thinking it won’t bother her."

        SYRETIA "then she flips the script."

        AMARA "yeah."

        AMARA "that’s faust."

        AMARA "fickle."

        menu:
            "is it moira?":
                pass

        AMARA "ugh."

        AMARA "she is definitely a big part of the issue."

        AMARA "a record keeper, recollection department."

        AMARA "it’s as if they made her in a lab to be your kryptonite."

        AMARA "has she promised you a rose garden of oldworld relics?"

        SYRETIA "she has promised me my golden goose, mar."

        SYRETIA "which, again, you are so against."

        AMARA "putting the lighthouse aside, you can’t trust moira."

        AMARA "good people, genuine people, they don’t exist anymore."

        AMARA "everyone has a reason to live."

        AMARA "people who act like the paragon of purity are just waiting to stab you in the back."

        SYRETIA "is that why you’re so mean all the time, mar."

        AMARA "tch…"

        SYRETIA "she’s nice."

        SYRETIA "a bit…"

        AMARA "a bit?"

        SYRETIA "overwhelming."

        SYRETIA "is it true you’ve tried to poison her?"

        AMARA "that implies it was a one-time affair."

        AMARA "i have tried several times."

        AMARA "no dice."

        AMARA "she’s made out of star stuff."

        menu:
            "is it…me?":
                pass

        AMARA "…"

        SYRETIA "…"

        "the two of you have known each other for too long."

        "it’s easy to tell when one of you is lying."

        "it is easier to tell when one of you says something the other will ignore."

        SYRETIA "heh."

        SYRETIA "you’re really the worst liar."

        SYRETIA "i wish you ran away with your tail tucked between your legs."

        SYRETIA "like you always do."

        AMARA "…"

        SYRETIA "you’re not going to argue?"

        AMARA "…"

        "he’s quiet. he’s never this quiet."

        "you feel him turn toward you."

        menu:
            "look at him.":
                $ trust_amara = trust_amara + 50
                jump amara_look
            "don't look at him.":
                jump amara_dont_look

        label amara_look:
            "you turn your body around. you grab his shoulder."

            "you yank him towards you."

            SYRETIA "look at me, mar."

            show amara

            AMARA "syre."

            AMARA "i wish i didn’t know you."

            "he cups your cheek."

            "you want him to dig his nails in."

            "he doesn’t."

            SYRETIA "you say that."

            SYRETIA "but you still call me by that name."

            AMARA "force of habit."

            SYRETIA "a decade, and you still can’t break it."

            SYRETIA "you’re an ass, amara."

            "you push him down."

            hide amara with easeoutbottom

            "his hair falls in a lovely halo."

            AMARA "and you are an angel, syretia."

            SYRETIA "yours to lose, yours to keep."

            AMARA "have you always been so poetic?"

            SYRETIA "you bring out the worst in me."

            AMARA "of course."

            AMARA "don’t go to the lighthouse."

            AMARA "…please."

            SYRETIA "you can’t stop me."

            AMARA "then…"

            AMARA "let’s go to bed."

            ">>>"

            ">>"

            ">"

            "amara clings to you."

            "your copies of rites are forgotten, by the mini horrorhome’s living room."

            "your legs are tangled in sheets and in long hair."

            "it’s been a long time since you’ve felt him like this."

            "it makes you want to hurt him."

            AMARA "syre…"

            "it’s a half asleep, bygone phrase. there’s nothing behind it."

            "there can’t be."

            "you stare at the wall and wonder what changed."

            "why did you leave. you want to ask him."

            "you want to ask him a lot of things."

            SYRETIA "good night, mar."

            "the two of you will have to be satisfied with this."

            jump day_02_map


        label amara_dont_look:

            "he presses his chin against your shoulder."

            "his voice is softer. sadder."

            AMARA "syre."

            AMARA "nothing good will come out of this."

            AMARA "there’s still time to go back."

            SYRETIA "that’s not for you to decide."

            AMARA "can you listen to me, just this once?"

            SYRETIA "is that a request from the kalmia of eternity."

            SYRETIA "or is that a plea from amara adaamyr?"

            AMARA "it’s neither."

            AMARA "…don’t use that title with me."

            SYRETIA "right."

            ">>>"

            ">>"

            ">"

            "he sleeps close to the wall."

            "he curls up on himself, holding the sister copy of rites close to his chest."

            "you have the copy from the library."

            "you pull the second futon away. you hold your copy close."

            SYRETIA "stupid."

            jump day_02_map


    label choice_faust:

        play music "audio/music/07Vanish into Dark.wav"

        SYRETIA "i’ll…take you up on that. “girl talk”. sure."

        FAUST "kyaa!! how wonderful."

        "there’s a bounce to her every step."

        "she’s a fairy from oldworld folklore, older than the world left behind."

        "there’s something cruel about her, too."

        "she weaves through the empty streets with purpose."

        SYRETIA "have you been here before, faust?"

        FAUST "of course faust has."

        SYRETIA "(i want to ask about the third person, but…)"

        FAUST "is it not cute?"

        SYRETIA "it’s…what?"

        FAUST "the way i talk."

        FAUST "you always tilt your head, like this."

        FAUST "you’d think you’d be used to it by now."

        SYRETIA "…that’s not."

        SYRETIA "it’s a non-issue."

        FAUST "great!"

        FAUST "and we’re here."

        FAUST "moimoi really outdid herself."

        FAUST "i think it’s cuter than my place back in the city."

        SYRETIA "you must live in a rundown place."

        "she doesn’t confirm or deny this."

        FAUST "come on in."

        SYRETIA "thanks."

        scene bg house faust with fade

        "it’s overly decorated. she has her sword propped up against a wall."

        "there’s a sizeable bed, with a frilly canopy."

        "that’s where she decided to splurge with her budget?"

        SYRETIA "did moira approve of your decorating choices?"

        show faust

        FAUST "if she didn’t, she didn’t say. :P"

        SYRETIA "right."

        FAUST "i’ll be showering first."

        FAUST "make yourself at home."

        SYRETIA "…"

        hide faust with easeoutleft
        pause 0.7

        "you analyze. you decide the best course of action would be to immediately lie down on the floor."

        "there’s no couch to lounge upon, and you don’t know what to do with your hands."

        "gun maintenance."

        "next to her pink princess set up, it almost felt sacrilegious."

        "you swallow the feeling."

        "your gun is one of a kind. it’s modeled out of an oldworld book you like, with dolls and guns."

        "you’ve implemented native flora and fauna into it. it’s good for short and long range combat."

        "your eyes are suited best for sniping, so you mostly rely on hitting targets in melee range."

        "not that you’re out and about in a situation that puts you in the heat of battle."

        "that’s an arena for faust and moira."

        "it’s hard to picture faust going toe to toe with one of the beasts."

        "but she’s fast. she’s smart. you can see her win."

        FAUST "is that so?"

        SYRETIA "has anyone asked if you’re a mind reader?"

        show faust with easeinleft:
            xalign 0.5
            flip

        "her presence freaks you out."

        "just a little bit."

        FAUST "you’re just easy to read, syrechi."

        SYRETIA "how…so?"

        "she smells like cotton candy and sparkles. both things fell out of favor two centuries ago."

        FAUST "there’s nothin’ goin on in those eyes of yours."

        SYRETIA "…rude."

        FAUST "go get ready, stinky."

        FAUST "it’s time for girl talk~"

        hide faust

        "you do as instructed."

        ">>>"

        ">>"

        ">"

        scene bg bed faust with fade

        "her bed is uncomfortable because it is so comfortable."

        "it was crafted for perfect, impossible sleep."

        show faust

        FAUST "are you ready."

        SYRETIA "is girl talk really so complicated?"

        FAUST "you’ve never done it before, so i gotta make sure to show you the ropes!"

        FAUST "syrechi."

        FAUST "what do you think about death?"

        "you blink."

        "once, twice."

        SYRETIA "i don’t think…"

        SYRETIA "that’s the best way to start."

        FAUST "😛"

        FAUST "boo~"

        FAUST "kaaaay."

        FAUST "then, what’s your type!"

        SYRETIA "pa–"

        FAUST "tall, dark and handsome?"

        SYRETIA "–ss. no."

        SYRETIA "you’re still on about amara?"

        FAUST "it’s just–the scenario is too good!"

        FAUST "childhood friends, torn apart by fate!"

        FAUST "a total hit."

        SYRETIA "…"

        SYRETIA "…did he tell you that?"

        FAUST "are you curious?"

        SYRETIA "no."

        FAUST "personally, i like girls who know when to risk it all."

        FAUST "the best gambles are the ones that threaten to break the world in half!"

        SYRETIA "i don’t think there’s a single person that could live up to that expectation."

        FAUST "oh."

        FAUST "would you be interested in trying?"

        "her eyes glint in the hazy dark."

        SYRETIA "trying–?"

        FAUST "talking, obvi."

        SYRETIA "r-right."

        label girltalk_menu:

            default amara_chosen = False
            default moira_chosen = False
            default us_chosen = False

            default menu_completed = False

            python:
                if amara_chosen == True and moira_chosen == True and us_chosen == True:
                    menu_completed = True

                if menu_completed is True:
                    renpy.jump("girltalk_continued")

            #if all choices have been chosen, jump to girltalk_continued
            menu girltalk:
                "how do you know amara?" if not amara_chosen:
                    jump faust_know_amara
                "how do you know moira?" if not moira_chosen:
                    jump faust_know_moira
                "do you remember how we met?" if not us_chosen:
                    jump faust_how_we_met


        label faust_know_amara:

            $ amara_chosen = True

            SYRETIA "since you’re obsessed with him."

            FAUST "ugh, no way."

            FAUST "he’s just sooo cute."

            FAUST "marmar doesn’t have a single bone of self-preserve in that body of his."

            FAUST "it makes it really fun to play with him."

            SYRETIA "he must think you’re annoying."

            FAUST "he tells me every time we meet!"

            FAUST "he doesn’t like how i talk, he doesn’t like how i dress."

            FAUST "really, for someone so picky, you’d think he’d stop hanging around."

            SYRETIA "do you see him often?"

            FAUST "every other week or so."

            SYRETIA "(oh mar, next time i see you…)"
            
            jump girltalk_menu

        label faust_know_moira:

            $ moira_chosen = True

            SYRETIA "she doesn’t seem to have a good impression of you."

            FAUST "everyone’s so mean to me T__T"

            FAUST "i like, don’t get why."

            FAUST "moimoi is so cold."

            FAUST "we grew up together, y’know."

            SYRETIA "hah?"

            SYRETIA "seriously?"

            FAUST "jkjk"

            FAUST "we went to officer school together."

            FAUST "i dropped out, obvi."

            FAUST "so stuffy."

            FAUST "but moimoi, she’s the peak recolloffi."

            FAUST "so hanging around someone like me,"

            FAUST "couldn’t be good for her~"

            FAUST "i’d corrupt her!"

            SYRETIA "i don’t know…"

            SYRETIA "maybe she would’ve liked a friend."

            FAUST "heh."

            SYRETIA "what."

            FAUST "that’s really cute, syrechi."

            SYRETIA "coming from you, it doesn’t feel like a compliment…"

            jump girltalk_menu

        label faust_how_we_met:

            $ us_chosen = True

            FAUST "of course!"

            FAUST "we met at the library."

            FAUST "you were the only one at the front, lady g was out on some trip."

            FAUST "i finished a week of commissions and wanted to get paid asap."

            FAUST "and there you were."

            SYRETIA "…"

            SYRETIA "i remember our first meeting very differently."

            FAUST "oh?"

            SYRETIA "it was at a city ball."

            SYRETIA "you were there with moira."

            SYRETIA "i caught your gaze across the hall."

            SYRETIA "and asked you to dance."

            FAUST "for some reason, that’s not tracking."

            FAUST "wanna try again?"

            SYRETIA "maybe next time."

            FAUST "okay~okay~"

            jump girltalk_menu

        label girltalk_continued:

            FAUST "now that you’re all warmed up!"

            FAUST "how do you feel about death!"

            "you’re ready for her question now."

            menu:
                "i heard that “living is harder than dying.”":
                    $ trust_faust = trust_faust + 50
                    jump faust_living_is_harder
                "it’s something that happens to everyone, eventually.":
                    $ trust_faust = trust_faust + 25
                    jump faust_happens_to_everyone
                "i don’t really think about it.":
                    jump faust_dont_think_about_it

        label faust_dont_think_about_it:

            SYRETIA "i don’t really think about it."

            FAUST "boooooo~ring."

            FAUST "seriously, ugh."

            SYRETIA "sorry to disappoint."

            FAUST "you’ve bored me sooooo much, i’m going to sleep."

            FAUST "girl talk adjourned!"

            "she pouts. she pouts a lot."

            "you sigh, but with that ultimatum, it is time for bed."

            "you wonder if you’ll drown underneath her sea of chiffon and heavy duvets."

            #[[SCENE END, DAY 2 MAP]]"
            jump day_02_map


        label faust_happens_to_everyone:

            SYRETIA "it’s something that happens to everyone, eventually."

            FAUST "that’s not wrong,"

            FAUST "but that doesn’t feel right either."

            SYRETIA "i guess it’s because we don’t really die."

            SYRETIA "when was the last time you heard a person actually died?"

            "faust’s expression darkens. it’s a flicker. blink, and you’ll miss it."

            FAUST "ri~ght."

            FAUST "it’s silly to think about but it’s important stuff, syrechi!"

            FAUST "you gotta be ready for all avenues of existence!"

            SYRETIA "…right."

            FAUST "boo."

            FAUST "moodkiiiiller."

            SYRETIA "you’re the one that brought it up!"

            FAUST "yeah~ but your answer is sooooooo honkchoo."

            FAUST "it’s bed time!"

            FAUST "don’t snore, okay~?"

            SYRETIA "i…i don’t snore."

            #[[SCENE END, DAY 2 MAP]]"
            jump day_02_map


        label faust_living_is_harder:
            SYRETIA "i heard that “living is harder than dying.”"

            FAUST "an old world coping mech?"

            SYRETIA "i suppose."

            SYRETIA "but it’s what i think about, when things get bad."

            SYRETIA "when goethe is upset about production, or when amara is being amara."

            SYRETIA "being alive has its merits."

            SYRETIA "and every day is an opportunity to showboat."

            FAUST "waowao."

            FAUST "that’s real sparkly, syrechi."

            FAUST "it’s so…"

            FAUST "mm."

            FAUST "you love people, huh?"

            SYRETIA "that’s what you got out of that?"

            FAUST "yeah."

            "she rolls onto her back."

            "her nightgown rides up her thigh."

            "you pretend to not look."

            "she reaches her hand up to the ceiling, she reaches for the tulle."

            "she doesn’t grab it."

            FAUST "i think death is beautiful."

            FAUST "it’s what all humans should strive for."

            FAUST "in the end, our lives will end, and our souls will float on."

            FAUST "wouldn’t that be nice, to live in beauty and brightness?"

            FAUST "what’s the point of living a fulfilled life?"

            FAUST "when you have everything you could ever think of?"

            "her voice starts to take a quality you cannot quite pin."

            "it scares you."

            "just"

            "a little"

            "bit."

            SYRETIA "i’ve never thought about it that way."

            FAUST "as someone who loves life for its hardships, i’m not too surprised."

            "flat."

            SYRETIA "sorry."

            "faust turns around again."

            FAUST "for?"

            SYRETIA "i don’t know."

            SYRETIA "ruining the mood."

            FAUST "hehe."

            FAUST "you really are cute!"

            FAUST "good job on your first girl talk."

            FAUST "i think you did well."

            FAUST "gold star ♥️"

            SYRETIA "thanks."

            "faust curls in on herself. her blankets and her pillows, all of it makes a nest."

            "you sleep at the foot of her bed, tangled in her canopy."

            #[[SCENE END, DAY 2 MAP]]"
            jump day_02_map

    label day_02_map:

        python:
            persistent.rite__amara_is_complete = True
            persistent.rite__faust_is_complete = True
            persistent.rite__goethe_is_complete = True
            persistent.rite__library_is_complete = True
            persistent.rite__moira_is_complete = True
            persistent.rite__old_world_is_complete = True
            persistent.rite__record_keepers_is_complete = True
            persistent.rite__syretia_is_complete = True

            rite__amara.is_complete = True
            rite__faust.is_complete = True
            rite__goethe.is_complete = True
            rite__library.is_complete = True
            rite__moira.is_complete = True
            rite__old_world.is_complete = True
            rite__record_keepers.is_complete = True
            rite__syretia.is_complete = True

        if persistent.rite__amara_is_complete == False:
            $ renpy.notify("Rite updated!")
            play sound "audio/sfx/notify.ogg"
        

        if highrise.visited == False or shopping.visited == False or towers.visited == False:
            scene bg map flat with fade

            play music "audio/music/09Free.wav"

            $ Hide("hud")
            call screen map(2, default_location)
        elif highrise.visited == True and shopping.visited == True and towers.visited == True:
            jump day_02_end

    label high_rise:

        $ highrise.visited = True

        scene bg highrise with fade
        
        SYRETIA "‘morning…"

        show amara at offscreenright
        show moira at offscreenleft

        show faust with easeinbottom:
            xalign 0.55

        FAUST "syrechi! you’re so laaaate."

        FAUST "where have you been."

        show amara with easeinright:
            xalign 1.1

        AMARA "did she take forever to get up."

        show moira with easeinleft:
            xalign -0.2
            flip

        MOIRA "i told her she could sleep a bit longer while i packed up…"

        SYRETIA "then she left me there."

        MOIRA "i tried to wake you up."

        SYRETIA "exposed to the elements."

        SYRETIA "to die."

        FAUST "wow."

        AMARA "typical syretia."

        MOIRA "my apologies."

        MOIRA "i didn’t think that the kalmia was right in his assessment…is all."

        SYRETIA "ehhh…"

        "the light was so bright. the sun reflects off the broken skyscrapers with a vengeance."

        "it burns a bit."

        FAUST "whatevs. you’re here now!"

        FAUST "so, what do you think of the place?"

        FAUST "kinda crazy, right?"

        SYRETIA "i suppose…"

        SYRETIA "it looks like everything else."

        SYRETIA "what makes it more or less interesting to you?"

        FAUST "mmm…"

        "faust runs up ahead. moira shouts after her."

        "amara sighs, a perpetual shadow."

        FAUST "it’s new."

        FAUST "last time i was here, it was kinder. cleaner."

        FAUST "the cause and effect of hunters like me, syrechi."

        SYRETIA "right."

        "this is the first time you’ve left your hometown."

        "you don’t know what’s different."

        "you don’t know what’s new."

        "it looks as desolate and decrepit as the library."

        "the feeling…is strange."

        "it feels hollow."

        menu:
            "you change the subject.":
                jump change_subject
            "you keep going.":
                jump keep_going
        
        label change_subject:

            SYRETIA "you’re destroying the ecosystem, faust."

            FAUST "ya, and?"

            FAUST "more for us, less for the weirdomons out there."

            MOIRA "faust."

            AMARA "the beasts?"

            AMARA "they’ve long died out."

            FAUST "haha, as if."

            FAUST "half the joy of being a hunter is fighting them."

            FAUST "or what, you think that we’re the only city, too?"

            FAUST "lol."

            SYRETIA "well…"

            SYRETIA "i mean, it wouldn’t make sense but…"

            FAUST "or do you like guns for the flashiness of it?"

            "your body reacts faster to the taunt than your mouth does."

            hide faust
            show faust with dissolve:
                xalign 0.55
                yalign 0.5
                closeup

            play sound "audio/sfx/clang light.mp3"

            "faust intercepts your gun with the tip of her shortsword."

            "she’s a perfect partner, really."

            "she smiles brightly as she lowers the muzzle of your gun."

            AMARA "…"

            MOIRA "…"

            FAUST "hehehe."

            FAUST "you’re pretty good, syrechi."

            SYRETIA "…likewise."

            MOIRA "let’s…keep going."



        label keep_going:

            scene bg highrise with dissolve

            "you break off from the group again."

            "most of the buildings are ransacked."

            "faust wasn’t wrong about the deterioration."

            "most of it looked abandoned, but there were some signs of life."

            "you dig through an abandoned cupboard, hoping to find canned food or coffee grounds."


            MOIRA "any particular reason you’re hoping for that?"

            MOIRA "we have plenty of provisions."

            SYRETIA "food is usually the best way to analyze oldworld history."

            show moira with dissolve

            MOIRA "…"

            MOIRA "are you not worried if it will make you sick?"

            SYRETIA "of course not."

            SYRETIA "goethe said i had an iron stomach."

            MOIRA "i don’t…believe that was meant to be a compliment."

            SYRETIA "heh."

            MOIRA "sigh…"

            MOIRA "well, don’t touch anything weird."

            SYRETIA "oh~ what’s this."



            #[[ITEM GET: jade bracelet]]"
            $ renpy.notify("Inventory updated!")
            play sound "audio/sfx/notify.ogg"
            $ jade_bracelet.is_locked = False



            MOIRA "you have a knack for finding the weirdest stuff."

            MOIRA "are you sure you don’t want to be a recollection officer?"

            MOIRA "it’d keep you busy."

            SYRETIA "eh…"

            SYRETIA "no thanks."

            SYRETIA "i don’t like to be bossed around."

            SYRETIA "i search for the thrill, i research for the excitement."

            SYRETIA "i cherish every story and hold it near."

            MOIRA "and recollections doesn’t."

            SYRETIA "no."

            SYRETIA "it doesn’t."

            MOIRA "hmm."

            MOIRA "i’m sure i’d find something for you to do."

            SYRETIA "right, right."

            SYRETIA "the you today, it’s different from the you last night."

            SYRETIA "which one is closer to the real you?"

            MOIRA "oh?"

            #anim potential here as well
            "she stands at her full height."

            "her aura changes completely."

            "it’s white hot."

            MOIRA "miss syretia."

            MOIRA "do you know what they call me?"

            SYRETIA "god."

            SYRETIA "you have a title too?"

            MOIRA "yes."

            MOIRA "they call me the sun eater."

            SYRETIA "eh…"

            SYRETIA "kinda cringe."

            MOIRA "…"

            SYRETIA "(she’s embarrassed.)"

            jump day_02_map

    label shopping_center:

        $ shopping.visited = True

        scene bg mall with fade

        show faust with easeinbottom:
            xalign 0.55

        FAUST "hiiiiii syrechi~"

        SYRETIA "geh."

        SYRETIA "(maybe if i…)"

        FAUST "no way~ let’s investigate this together~"

        SYRETIA "fine…"

        FAUST "c’mon."

        FAUST "are you scared of me nyaooooow?"

        SYRETIA "no."

        SYRETIA "i just…"

        FAUST "you’re scared of yourself?"

        FAUST "words are pretty strong, syrechi!"

        FAUST "let’s take it easy."

        SYRETIA "…right."

        SYRETIA "(her smile is really too bright.)"

        FAUST "do you like shopping?"

        SYRETIA "we don’t really have a mall."

        SYRETIA "they’re definitely a relic from a bygone era."

        FAUST "is that from rites?"

        SYRETIA "…yeah."

        FAUST "y’know, if you keep going east. as far away from the sea as possible."

        FAUST "you’ll get so much more out of life."

        FAUST "like this is just a shitty replica of what we could see on a regular."

        FAUST "escort me, syrechi."

        SYRETIA "you really just do what you want."

        "she offers her arm."

        "you take it."

        show faust with dissolve:
            yalign 0.5
            xalign 0.3
            flip
            extremecloseup

        "faust nuzzles her face into the crook of your neck."

        FAUST "it’s never done me wrong before."

        FAUST "are you the kinda guy who just does what they’re told?"

        SYRETIA "i’m not any kind of guy."

        SYRETIA "i just want to know everything that there is to be known."

        FAUST "o~oh?"

        FAUST "that makes you more interesting!"

        FAUST "what are you gonna do when you know it all?"

        SYRETIA "isn’t that the beauty of it all."

        SYRETIA "the world is infinite."

        SYRETIA "i’d never be able to learn it all."

        SYRETIA "so life would always have a purpose."

        FAUST "ehhhhh."

        FAUST "hmm."

        FAUST "hmm…"

        FAUST "how boring."

        SYRETIA "hahhh."

        SYRETIA "then, what about you?"

        FAUST "faust does what faust wants!"

        FAUST "in all aspects of life."

        FAUST "so~take care of me, okay?"

        SYRETIA "groan."

        SYRETIA "gross."

        FAUST "ehhh, marmar says the same thing."

        FAUST "you two are really close, huh?"

        SYRETIA "we aren’t."

        FAUST "so immediate~"

        FAUST "oh! i love this store."

        "she lets go of you to bounce away."

        #[[item get: broken pendant]]"
        $ renpy.notify("Inventory updated!")
        play sound "audio/sfx/notify.ogg"
        $ broken_pendant.is_locked = False

        jump day_02_map
    label grave_of_towers:

        $ towers.visited = True

        scene bg towers with fade

        show amara

        AMARA "are you enjoying yourself?"

        SYRETIA "i was going to ask you the same thing."

        AMARA "tch."

        SYRETIA "you don’t need to pretend with me, mar."

        SYRETIA "i see you’ve already taken apart this vending machine."

        SYRETIA "get anything good?"

        AMARA "enough parts to fix this."

        SYRETIA "oh…from earlier."

        #[[item get: old cellphone]]"
        $ renpy.notify("Inventory updated!")
        play sound "audio/sfx/notify.ogg"
        $ old_cellphone.is_locked = False

        SYRETIA "shouldn’t you be figuring out your big escape, mar?"

        AMARA "i’ve decided to stick around."

        AMARA "as long as you’re here."

        SYRETIA "aww."

        SYRETIA "you do like me ♥️"

        AMARA "gross."

        SYRETIA "groan."

        AMARA "you…"

        AMARA "sigh."

        AMARA "come on."

        AMARA "i read about this in the series before rites."

        AMARA "it’s an old haunt for practitioners."

        SYRETIA "oh?"

        AMARA "heh. your tail’s showing."

        SYRETIA "shut up."

        AMARA "watch your step."

        "it’s a grave of cell phone towers."

        "if you had more time, you’d probably want to scale each one."

        SYRETIA "oh."

        SYRETIA "look, over here."

        SYRETIA "someone left an entire workshop here."

        AMARA "let me take a look."

        "you watch him work."

        "amara’s always been better at expressing himself through actions."

        "he’s really bad at his words."

        "goethe always said that he could make a pope cry."

        "you lean over his shoulder. he’s fiddling with the phone he’s picked up."

        AMARA "why do you want to go to the lighthouse, syre?"

        SYRETIA "because i feel it calling me, mar."

        SYRETIA "it’s my temple."

        AMARA "are you its god or its priest?"

        SYRETIA "i…"

        SYRETIA "i don’t know."

        SYRETIA "but i need to go."

        SYRETIA "i was going to go whether you came with me or not."

        SYRETIA "that’s why you fought me at the library right?"

        SYRETIA "to stop me?"

        AMARA "…"

        AMARA "i wonder."

        SYRETIA "as helpful as always."

        AMARA "syre."

        AMARA "what do you think you’ll find there?"

        SYRETIA "a scholar doesn’t stop at the end of their hypothesis, mar."

        AMARA "that’s…not…"

        SYRETIA "once you prove something, you want to keep going."

        SYRETIA "i don’t care if i die."

        jump day_02_map   

    label day_02_end:

        scene black with fade

        SYRETIA "the remaining trip out of the city was uneventful. the drylands, moreso."
        SYRETIA "after an eventful day of scavenging, everyone’s pretty quiet."

        "you don’t mind it, the silence is kinder today."
        "a day or two of travel makes people more comfortable with each other. or more annoyed with each other."

        SYRETIA "but even when things start to relax into a peaceful comfort..."
        SYRETIA "there's always something else."

        #"BG: SEA "
        scene bg camp two with fade

        show amara with dissolve

        AMARA "of course you're not her."
        AMARA "i made you."
        AMARA "syretia of the columbines...the sacrament of the conceptual."
        AMARA "my family's curse."
        AMARA "the coffin for the woman i loved."

        #"BG: DESERT "
        scene bg desert with fade

        show moira with dissolve

        MOIRA "if you want me to pull the moon from the sky for you, you are asking the wrong person."
        MOIRA "it's nothing personal, really."
        MOIRA "i don't think you deserve that sort of love affair."
        MOIRA "i will sever the chains that bind us."
        MOIRA "syretia, i will cut you down for the future i wish for."

        #"BG: ABANDONED CITY "
        scene bg city with fade

        show faust with dissolve:
            xalign 0.55

        FAUST "i mean, in the end, living is an absolute hassle."
        FAUST "without brightness, without beauty, without a voice to lead."
        FAUST "isn’t life so boring when you have it all!"
        FAUST "i want to devour you whole."
        FAUST "let’s start anew, syretia! let’s ruin it all!"

        #"BG: STATIC, CEREMONIAL SLAB FROM BEGINNING "
        scene bg slab corrupted with pixellate

        show syretia with dissolve

        SYRETIA "in the end...is this new world worth saving?"

        $ show_HUD = False
        $ quick_menu = False

        scene black with pixellate
        pause 0.7


        scene title screen with pixellate
        
        hide window

        pause

        label credits_1:
            
            show screen credits_1() with pixellate
            scene black

            pause

            show screen credits_2() with pixellate
            hide screen credits_1

            pause

            show screen credits_4() with pixellate
            hide screen credits_2

            pause

            show screen credits_3() with pixellate
            hide screen credits_4

            pause

            hide screen credits_3 with pixellate

        return
