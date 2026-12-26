# characters
define i = Character("Ivy") # the narrator
define r = Character("Rose") # uhh idk yet
define k = Character("Kai") # uhh idk yet
define o = Character("Otis") # the son
define a = Character("Amber") # the mum of otis
define e = Character("Ellie") # another fortune teller
define l = Character("Louis") # the dad of otis
# images
image bg black = "#000000"

# the script and game start
label start:
    scene day
    i "There wasn't really a day the bubble popped"
    i "It just slowly crept up, like a kid sneaking up on someone, about to scare them"
    i "Everyone was talking about it before it happened, kind of like it was a joke."
    i "But eventually, humans realised what had happened."
    i "They realised that they were not the people who were in charge"
    i "They realised they were the ones being controlled."
    play sound "audio/gun.mp3"
    scene bg black with fade
    play music "audio/intro_music.mp3" noloop
    centered "A loose change studios Game"
    centered "By Remy Moreau"
    centered "Inspired by the Scythe Series"
    centered "For Hack Club's Terra"
    scene day1
    l "The day you where born was the best day of my life, Otis."
    r "Not for me"
    o "Tell me about it!"

    return