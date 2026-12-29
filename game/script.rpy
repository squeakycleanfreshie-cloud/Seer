# characters
define i = Character("Ivy")
define r = Character("Rose")
define k = Character("Kai", callback=focus, cb_tag="man2")
define o = Character("Otis", callback=focus, cb_tag="boy1")
define a = Character("Amber", callback=focus, cb_tag="woman1")
define e = Character("Ellie")
define l = Character("Louis", callback=focus, cb_tag="man1")
define narrator = Character(None, callback=focus, cb_tag=None)

# backgrounds
image bg black = "#000000"
image day1 = Transform("images/day1.png", xysize=(1920, 1080))
image living_room = Transform("images/living_room.png", xysize=(1920, 1080))
image school = Transform("images/school.png", xysize=(1920, 1080))
image fortune_room = Transform("images/fortune_room.png", xysize=(1920, 1080))

# makes chars smaller
transform half:
    zoom 0.5

transform char(x, z):
    xalign x
    yalign 1.0
    ease 0.15 zoom z

# where each char stands
default char_x = {"boy1": 0.5, "man1": 1.0, "woman1": 0.0, "man2": 0.0}

# talking bigger 
init -1 python:
    def focus(event, tag=None, **kwargs):
        if event != "begin":
            return
        for name, x in char_x.items():
            if renpy.showing(name):
                renpy.show(name, at_list=[char(x, 0.56 if name == tag else 0.5)])

# starts the gameing here
label start:
    $ Preference("all mute", "disable")()
    $ preferences.set_mute("music", False)
    $ preferences.set_mute("sfx", False)
    $ preferences.set_volume("music", 1.0)
    $ preferences.set_volume("sfx", 1.0)
    scene day1
    i "There wasn't really a day the bubble popped"
    i "It just slowly crept up, like a kid sneaking up on someone, about to scare them"
    i "Everyone was talking about it before it happened, kind of like it was a joke."
    i "But eventually, humans realised what had happened."
    i "They realised that they were not the people who were in charge"
    i "They realised they were the ones being controlled."
    play sound "audio/gun.mp3"
    scene bg black with fade
    play music "audio/intro_music.mp3" noloop
    centered "{cps=12}A loose change studios Game{/cps}"
    centered "{cps=12}By Remy Moreau{/cps}"
    centered "{cps=12}Inspired by the Scythe Series{/cps}"
    centered "{cps=12}For Hack Club's Terra{/cps}"
    centered "{cps=12}Made in one week{/cps}"
    centered "{cps=12}83%% of the way to an ipad.{/cps}"
    centered "{cps=4}{size=200}Seer{/size}{/cps}"
    centered "The following brodcast has been changed to protect the privacy of individuals"
    centered "It has been adapted into english, including names, currencies and other details."
    centered "By playing this game, you agree to Sydnicate Corporation's Non Disclosure Agreement"
    window hide
    call screen nda_sign

    scene living_room with fade
    show boy1 at char(0.5, 0.5)
    show man1 at char(1.0, 0.5)
    show woman1 at char(0.0, 0.5)
    l "The day you where born was the best day of my life, Otis."
    a "Not for me!"
    "Amber says this jokingly, knowing that louis is true."
    o "Tell me about it!"
    a"Okay, Okay."
    a "You were born on a tuesday night."
    a "The doctor told us that you were likley to be a seer."
    l "But we were not 100 percent sure."
    a "Then, when you were born, I first saw your big, beatiful blue eyes"
    a "And we both knew."
    a "That you were special."
    o "wow."
    a"but now its time for school!"
    o "mum..."
    a"come on otis, your going!"
    o "but, all my preschool freinds aren't going."
    a"otis. It's because your special."
    o "but. but I don't want to be."
    l "come on my baby, you have to be strong."
    o "I didn't choose this life."
    l "but baby, you got lucky to be given this life."
    a"and your going to go in there, and give it your best shot."
    o "fine."
    "you take otis outside, and drive to his new school: The conservatory for young mystics."
    "Ugh, that name sounds so pretentious."
    "anyone who is born a mystic has to go to this school. No matter what."
    "While driving random thoughts rush through your mind. "
    "being a seer parent is hard. when the family finds out, everyone will come rushing to otis to get advice. He is only 8!"
    "imagine all the pressure on him. And we don't even know for {i}sure{/i} if he is a seer."
    "just because I'm one doesn't mean he is too."

    scene school with fade
    show boy1 at char(0.5, 0.5)
    show man1 at char(1.0, 0.5)
    "you arrive at his new school, and walk up the big, new steps."
    "when you arrive at the door, somebody stops you."
    show man2 at char(0.0, 0.5)
    l "hello!"
    k "students only, please."
    l "please? It is his first day. And I'm a mystic too?"
    k "sorry. Only students are allowed into the school. Its for their safety."
    "You quickly understand what he is hinting at. In the new dawn, when the AI bubble popped, religions were disproved."
    "Now their are people who can't accept the truth. They turn to violence. Most areas are dangerous."
    l "fine."
    l "bye otis!"
    o "dad..I don't want to go in."
    menu:
        "be encouraging":
            l "come on otis! you can do this. Your about to have one of the coolest jobs in the whole world."
            l "your going to be able to tell the future. your going to be able to tell people how to get the most out of your life. your going to be able to talk to the dead!"
            l "just like your dad!"
            l "And without this school, your not going to be able to control your powers."
            l "Do you think you can do this?"
            o "Yes!"
            l "now go try your best!"
            "Otis runs in."
            o "bye dad!"
            l "byee!"
        "be strict":
            l "go in their otis. you have to do this. this is your new life."
            o "I don't want to!"
            l "i'm not listening."
            o "NO!"
            l "Yes."
            "You slowly walk away, and the man helps otis get into the school. He looks like he is crying."
    "time to go to work."
    hide man2
    hide boy1

    "you get in the car and drive to the seer center."
    "being a seer is demanding. the pay might be good, and you get to become one of the most respected members of socciety."
    "but everyone wants to be you. but nobody can."
    "and if you try to be a seer, but fake it, you get the death penalty."
    "thats how important they are in socciety."
    "and if you are caught a seer, but not using your powers for good, thats lifetime inprisonment, but you still have to work."
    "in the new dawn, their are so many different rules. Its confusing."
    "You arrive at work."
    scene fortune_room with fade
    $ char_x["man1"] = 0.5
    show man1 at char(0.5, 0.5)
    "ugh, the goverment redid my office."
    "It looks like one of those tacky fortune telling booths."
    "jeez, the people are going to love this."
    "you sit down, and get through all of your sessions."
    "seeing a seer is expensive."
    "and honestly, the whole system is just weird."
    "only people with money get to see them."
    "one session is around $500 Credits."
    "but, you know they are getting insight into the future."
    "the kind of people who come and get a reading is different. Sometimes its buisnessmen looking for a new job. Sometimes its widows looking to talk to their loved ones."
    "But you strong beleive the great dawn has made the world better. It removed peoples insicurites, and prooved the afterlife. "
    "People aren't afraid to die anymore. So they enjoy life more"
    "The day passes, but your really tired."
    "You go straight home."
    "When you arrive, you realise that you forgot to pick up Otis,"
    l "Damn!"
    "You hope back in the car and rush to his school."
    scene school
    $ char_x["man1"] = 1.0
    show man1 at char(1.0, 0.5)
    "You run up the steps, as the same teacher from before is talking to him."
    show boy1 at char(0.5, 0.5)
    show man2 at char(0.0, 0.5)
    l "Otis! I'm so sorry, I forgot! I had a really busy day!"
    o "It's okay dad."
    l "Thankyou. Also, thankyou, what was your name?"
    k "Kai. I'm the schools principal. Can I have a word with you?"
    l "Sure."
    "You tell otis to go play in the grass."
    hide boy1
    l "How did otis go today?"
    k "He did good. We definitley think he is a mistic."
    l "Great!"
    k "We just had some...issues."
    l "by that you mean.."
    k "He isn't getting along with the other students, and he doesn't really want to be here.."
    l "oh. thats not good."
    l "I'm sure he will settle in. This is a big school, and its very different from his old school."
    k "yes. thankyou so much Louis."
    k "Are you a mystic yourself?"
    l "Yes, I am."
    k "I was wondering wether you could do a quick on the spot reading?"
    menu:
        "Yes":
            l "Sure! What would you like to know?"
            k "My ex just broke up with me. I want to know how shes doing."
            "To Much Information..."
            l "Sure!"
            l "Your ex is falling apart, realising she still loves you."
            l "That is all I have."
            "His face looks delighted"
            k "Thankyou!"
            l "bye.."
        "No":
            l "I'm sorry, I only do consultations in office."
            l "And besides, don't you work in a school full of seers?"
            k "Yes, but asking them would be unprofessional."
            l "This is pretty unproffesional.."
            k "Sorry for disturbing you, sir."
            l "Thankyou."
    hide man2
    "You and otis drive home. Otis falls asleep in the car."
    scene living_room with fade
    "When you get home, otis wakes up."
    l "How was your first day?"
    o "It was okay."
    o "It was boring."
    l "Why?"
    o "Being a seer is boring. The whole job is boring. I hate it so much."
    l "Don't say that. So many people would kill for your gift,"
    o "Well I don't want it."
    "You guess your going to have to deal with this for a while."
    o "The school also gave me a sheet."
    l "A what?"
    o "A sheet!"
    "You don't know what he is talking about, but you still check his bag."
    "Inside is a sheet. It reads:"
    "{i}Attention The Parents and Gaurdians of Otis Longshamp {/i}"    
    
    return
# end of tha game


# ai slop, but its the siging screen
init python:
    import pygame

    class SignaturePad(renpy.Displayable):
        def __init__(self, width=900, height=300, **kwargs):
            super(SignaturePad, self).__init__(**kwargs)
            self.width = width
            self.height = height
            self.strokes = []
            self.drawing = False

        def render(self, width, height, st, at):
            r = renpy.Render(self.width, self.height)
            c = r.canvas()
            c.rect("#ffffff", (0, 0, self.width, self.height))
            c.line("#999999", (40, self.height - 60), (self.width - 40, self.height - 60), 2)
            for stroke in self.strokes:
                if len(stroke) > 1:
                    c.lines("#111111", False, stroke, 4)
            return r

        def event(self, ev, x, y, st):
            inside = 0 <= x < self.width and 0 <= y < self.height

            if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1 and inside:
                self.drawing = True
                self.strokes.append([(x, y)])
                raise renpy.IgnoreEvent()

            if ev.type == pygame.MOUSEMOTION and self.drawing and inside:
                self.strokes[-1].append((x, y))
                renpy.redraw(self, 0)
                raise renpy.IgnoreEvent()

            if ev.type == pygame.MOUSEBUTTONUP and ev.button == 1 and self.drawing:
                self.drawing = False
                renpy.restart_interaction()
                raise renpy.IgnoreEvent()

        def clear(self):
            self.strokes = []
            self.drawing = False
            renpy.redraw(self, 0)

        def signed(self):
            return sum(len(s) for s in self.strokes) > 15


screen nda_sign():
    modal True
    default pad = SignaturePad()

    add "#000000"

    vbox:
        align (0.5, 0.5)
        spacing 30

        text "Non Disclosure Agreement" xalign 0.5 text_align 0.5 size 50
        text "Sign below to start the game" xalign 0.5

        add pad xalign 0.5

        hbox:
            xalign 0.5
            spacing 80
            textbutton "Clear" action Function(pad.clear)
            textbutton "Sign" action Return(True) sensitive pad.signed()
# yay end of AI slop
