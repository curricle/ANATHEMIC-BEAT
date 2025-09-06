screen credits_1():

    add "black_bg.png"
    style_prefix "credits"

    frame:
        xsize 1782
        ysize 936
        xalign 0.5
        yalign 0.5
        has vbox
        spacing 20
        label "credits".upper():
            background Frame("gui/map_header_bg.png", 2, 2)
            padding (0,10,0,0)
            xoffset -6
            yoffset -6
            xsize 1782
            ysize 95
        hbox:
            xalign 0.5
            yalign 0.5
            spacing 20
            style_prefix "team"
            frame:
                vbox:
                    label "Art".upper()
                    image "jadesnap.png"
                
                    label "Jadesnap".upper()
                    text "{a=https://www.jadesnap.art/}jadesnap.art{/a}"
                    text "{a=https://cara.app/jadesnapart}jadesnapart{/a} on {a=https://cara.app/explore}cara{/a}"
                    text "\"sentient tree\"" ypos 225 size 18 italic True
            frame:
                vbox:
                    label "Writing".upper()
                    image "nyangie.png"
                    label "Nyangie".upper()
                    text "{a=https://nyangie.itch.io/}nyangie.itch.io{/a}"
                    text "{a=https://x.com/oceanblogging}@oceanblogging{/a} on {a=https://x.com/}x{/a}"
                    text "\"stream brat\"" ypos 225 size 18 italic True
            frame:
                vbox:
                    label "Music".upper()
                    image "bustello.png"
                    label "Bustello".upper()
                    text "{a=https://bustelo.bandcamp.com/album/zero-mission}bustelo.bandcamp.com{/a}"
                    text "{a=https://www.youtube.com/@bustello_o}@bustello{/a} on {a=https://www.youtube.com/}youtube{/a}"
                    text "{a=https://open.spotify.com/artist/64WqVrs3Inmj5fZtumTtQI?si=0ZhHT95hTdWHfThExRWzvA}bustello{/a} on {a=https://open.spotify.com/}spotify{/a}"
            frame:
                vbox:
                    label "Coding".upper()
                    image "curricle.png"
                    label "Curricle".upper()
                    text "{a=https://curricle.itch.io/}curricle.itch.io{/a}"

screen credits_2():
    add "black_bg.png"
    style_prefix "credits"

    frame:
        xsize 1782
        ysize 936
        xalign 0.5
        yalign 0.5
        has vbox
        spacing 20
        label "credits".upper():
            background Frame("gui/map_header_bg.png", 2, 2)
            padding (0,10,0,0)
            xoffset -6
            yoffset -6
            xsize 1782
            ysize 95
        hbox:
            spacing 20
            xalign 0.5
            yalign 0.5

            style_prefix "external"

            frame:
                has vbox
                label "Images".upper()
                text '''{a="https://unsplash.com/photos/person-standing-on-concrete-beam-facing-mountain-gF8aHM445P4" target="_blank"}"person standing on concrete beam facing mountain"{/a} by {a}Natalya Letunova{/a}, Modifications: {a}Edited figure in image{/a} is licensed under {a="http://creativecommons.org/licenses/by-nc/4.0" target="_blank"}CC BY-NC 4.0{/a}

{a="https://www.pexels.com/photo/sheer-canopy-over-bed-10813674/" target="_blank"}"Sheer Canopy over Bed"{/a} by {a}Alexey Demidov{/a} is licensed under {a="http://creativecommons.org/licenses/by-nc/4.0" target="_blank"}CC BY-NC 4.0{/a}

{a="https://www.pexels.com/photo/silhouette-photo-of-house-3286807/" target="_blank"}"Silhouette Photo of House"{/a} by {a}Mhmd Sedky{/a} is licensed under {a="http://creativecommons.org/licenses/by-nc/4.0" target="_blank"}CC BY-NC 4.0{/a}

{a="https://www.pexels.com/photo/crumpled-blanket-in-dark-room-at-sunset-3337209/" target="_blank"}"Crumpled blanket in dark room at sunset"{/a} by {a}Mo Eid{/a} is licensed under {a="http://creativecommons.org/licenses/by-nc/4.0" target="_blank"}CC BY-NC 4.0{/a}

{a="https://www.pexels.com/photo/interior-of-bedroom-in-moroccan-style-4946767/" target="_blank"}"Interior of bedroom in Moroccan style"{/a} by {a}Maria Orlova{/a} is licensed under {a="http://creativecommons.org/licenses/by-nc/4.0" target="_blank"}CC BY-NC 4.0{/a}

{a="https://www.pexels.com/photo/flat-screen-tv-1571458/" target="_blank"}"Flat Screen Tv"{/a} by {a}Vecislavas Popa{/a} is licensed under {a="http://creativecommons.org/licenses/by-nc/4.0" target="_blank"}CC BY-NC 4.0{/a}

{a="https://www.pexels.com/photo/photo-of-tent-by-the-beach-1840394/" target="_blank"}"Photo of Tent By the Beach"{/a} by {a}Teemu R{/a} is licensed under {a="http://creativecommons.org/licenses/by-nc/4.0" target="_blank"}CC BY-NC 4.0{/a}

{a="https://www.pexels.com/photo/lit-bonfire-outdoors-during-nighttime-1368382/" target="_blank"}"Lit Bonfire Outdoors during Nighttime"{/a} by {a}Vlad Bagacian{/a} is licensed under {a="http://creativecommons.org/licenses/by-nc/4.0" target="_blank"}CC BY-NC 4.0{/a}

{a="https://www.pexels.com/photo/tv-satellites-on-building-11350175/" target="_blank"}"TV Satellites on Building"{/a} by {a}nuran mammadov{/a} is licensed under {a="http://creativecommons.org/licenses/by-nc/4.0" target="_blank"}CC BY-NC 4.0{/a}

{a="https://www.pexels.com/photo/abandoned-and-destroyed-shopping-mall-14696493/" target="_blank"}"Abandoned and Destroyed Shopping Mall"{/a} by {a}lina hrm Lina{/a} is licensed under {a="http://creativecommons.org/licenses/by-nc/4.0" target="_blank"}CC BY-NC 4.0{/a}

{a="https://www.pexels.com/photo/low-angle-view-of-posts-under-blue-calm-sky-918986/" target="_blank"}"Low Angle View of Posts Under Blue Calm Sky"{/a} by {a}Brett Sayles{/a} is licensed under {a="http://creativecommons.org/licenses/by-nc/4.0" target="_blank"}CC BY-NC 4.0{/a}

{a="https://www.pexels.com/photo/line-of-electric-post-near-concrete-building-1936750/" target="_blank"}"Line of Electric Post Near Concrete Building"{/a} by {a}Brett Sayles{/a} is licensed under {a="http://creativecommons.org/licenses/by-nc/4.0" target="_blank"}CC BY-NC 4.0{/a}

{a="https://www.pexels.com/photo/a-bird-flying-over-a-bridge-6419854/" target="_blank"}"A Bird Flying over a Bridge"{/a} by {a}Eva Bronzini{/a} is licensed under {a="http://creativecommons.org/licenses/by-nc/4.0" target="_blank"}CC BY-NC 4.0{/a}

{a="https://www.pexels.com/photo/interior-of-the-biblioteca-vasconcelos-in-mexico-city-mexico-20889189/" target="_blank"}"Interior of the Biblioteca Vasconcelos in Mexico City, Mexico"{/a} by {a}Juan L Seralbad{/a} is licensed under {a="http://creativecommons.org/licenses/by-nc/4.0" target="_blank"}CC BY-NC 4.0{/a}

{a="https://www.pexels.com/photo/pipe-behind-dirt-road-in-forest-20922430/" target="_blank"}"Pipe behind Dirt Road in Forest"{/a} by {a}Boys in Bristol Photography{/a} is licensed under {a="http://creativecommons.org/licenses/by-nc/4.0" target="_blank"}CC BY-NC 4.0{/a}

{a="https://www.pexels.com/photo/religious-statue-in-greyscale-photo-64768/" target="_blank"}"Religious Statue in Greyscale Photo"{/a} by {a}@seb{/a} is licensed under {a="http://creativecommons.org/licenses/by-nc/4.0" target="_blank"}CC BY-NC 4.0{/a}

{a="https://www.pexels.com/photo/an-old-and-abandoned-building-by-the-sea-20957258/" target="_blank"}"An Old and Abandoned Building by the Sea"{/a} by {a}Rafael Alexandrino de Mattos{/a} is licensed under {a="http://creativecommons.org/licenses/by-nc/4.0" target="_blank"}CC BY-NC 4.0{/a}
'''
            frame:
                has vbox
                label "Sounds".upper()
                text '''{a="https://freesound.org/people/Breviceps/sounds/444492/"}High-pitched click{/a} by {a="https://freesound.org/people/Breviceps/"}Breviceps{/a} | License: {a="http://creativecommons.org/publicdomain/zero/1.0/"}Creative Commons 0

{a="https://freesound.org/people/lennartgreen/sounds/566887/"}Click Metronome atonal low{/a} by {a="https://freesound.org/people/lennartgreen/"}lennartgreen{/a} | License: {a="http://creativecommons.org/publicdomain/zero/1.0/"}Creative Commons 0

{a="https://freesound.org/people/newlocknew/sounds/712912/"}EXPLDsgn_Classic Explosion.Designed x3_EM{/a} by {a="https://freesound.org/people/newlocknew/"}newlocknew{/a} | License: {a="https://creativecommons.org/licenses/by-nc/4.0/"}Attribution NonCommercial 4.0

{a="https://freesound.org/people/yummy9987/sounds/494931/"}Thud3.wav{/a} by {a="https://freesound.org/people/yummy9987/"}yummy9987{/a} | License: {a="http://creativecommons.org/publicdomain/zero/1.0/"}Creative Commons 0

{a="https://freesound.org/people/Xenonn/sounds/128302/"}Layered Gunshot 8.wav{/a} by {a="https://freesound.org/people/Xenonn/"}Xenonn{/a} | License: {a="http://creativecommons.org/publicdomain/zero/1.0/"}Creative Commons 0 
{a="https://freesound.org/people/wilhellboy/packs/19979/"}Metal Clangs and Pings{/a} by {a="https://freesound.org/people/wilhellboy/"}wilhellboy{/a}

{a="https://freesound.org/people/AndreWharn/sounds/501207/"}Simple Chiptune Jingle 1{/a} by {a="https://freesound.org/people/AndreWharn/"}AndreWharn{/a} | License: {a="https://creativecommons.org/licenses/by/4.0/"}Attribution 4.0{/a}'''  

screen credits_4:
    add "black_bg.png"
    style_prefix "credits"
    frame:
        xsize 1782
        ysize 936
        xalign 0.5
        yalign 0.5
        has vbox
        spacing 20
        label "credits".upper():
            background Frame("gui/map_header_bg.png", 2, 2)
            padding (0,10,0,0)
            xoffset -6
            yoffset -6
            xsize 1782
            ysize 95
        hbox:
            spacing 20
            xalign 0.5
            yalign 0.5
            style_prefix "ost"
            frame:
                
                has vbox
                label "Soundtrack".upper()
                text '''01. {a=https://open.spotify.com/track/0qpio52Q6Iw4GxvC1o3oSx?si=76cbe423955a4da4}Systems in Collapse{/a}
02. {a=https://open.spotify.com/track/0MBRRUPfNlK8CAR50ifQxR?si=a9b4d85ccb4d4430}What Do You Hope to Find?{/a}
03. {a=https://open.spotify.com/track/2j2Y3AIjtWgb44qea5f2cS?si=3f25890fee7d4fbb}Wandering Away{/a}
04. {a=https://open.spotify.com/track/48XhuN0UPXKYR0x3gISIvk?si=7d67178f31024f86}What We Remember{/a}
05. {a=https://open.spotify.com/track/7mjZXkdrrV2UFff3Wdwhu9?si=75669e8b726f490f}I Fear Tomorrow{/a}
06. {a=https://open.spotify.com/track/7cNwqTq3gdhQwli45ajdvz?si=1da882bb1f8b4910}When You're Gone Nothing Feels Right{/a}
07. {a=https://open.spotify.com/track/7wAoWUGQ1OMKsbmcezzzg9?si=13e83b0e78804d1a}Vanish into the Dark{/a}
08. {a=https://open.spotify.com/track/6SizsNY40R0CwLbcomhjaP?si=d84f9847f922464d}Ever{/a}
09. {a=https://open.spotify.com/track/26rQFvOoMlSvKoOdvwscIq?si=00a9976197f94506}Free{/a}
10. {a=https://open.spotify.com/track/0sqkObt4GSVooadZRTDWjj?si=d0c0dfdce6214ebc}Late Nights{/a}
11. {a=https://open.spotify.com/track/0AwG10m9zEUVnfyJByWsC2?si=55bacde01d0e4178}In the Lonesome City{/a}'''

screen credits_3:

    style_prefix "splash"
    add "splash_screen.png"

    frame:
        background Frame("gui/frame_outline.png", 2, 2)
        xsize 700
        ysize 750
        xalign 0.5
        yalign 0.5
        label "Thanks for playing!" xalign 0.5
        null height 450
    text "Visit us on {a=https://happycat-games.itch.io/}itch.io!{/a}" xalign 0.5 yalign 0.8

style credits_frame:
    background Frame("gui/frame_outline.png", 2, 2)
    xalign 0.5

style credits_label_text:
    xalign 0.5
    yalign 0.3
    text_align 0.5
    size 52

style credits_text:
    text_align 0.5

style team_frame:
    xsize 405
    ysize 765
    background Frame("gui/frame_outline.png", 2, 2)
    padding (20,5,20,20)

style team_vbox:
    xalign 0.5

style team_label:
    xalign 0.5
    padding (0,10,0,10)

style team_text:
    size 24
    xalign 0.5

style external_frame:
    background Frame("gui/frame_outline.png", 2,2)
    xalign 0.5
    xsize 830
    ysize 765
    padding (50,20,50,50)

style external_vbox:
    xfill True
    xalign 0.5
    
style external_label:
    xalign 0.5
    padding (0,10,0,10)

style external_text:
    size 13

style splash_label:
    background Frame("gui/map_header_bg.png", 2, 2)
    xsize 700
    yoffset -6
    padding (20,20,20,20)

style splash_label_text:
    xalign 0.5

style ost_frame:
    is credits_frame
    xsize 0.95
    ysize 0.95

style ost_vbox:
    xfill True
style ost_label:
    top_margin 20
    bottom_margin 20
    xalign 0.5

style ost_text:
    xalign 0.5
    text_align 0.5
