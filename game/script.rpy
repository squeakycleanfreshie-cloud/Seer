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
    r "Not for me!"
    "Rose says this jokingly, knowing that louis is true."
    o "Tell me about it!"
    r "Okay, Okay."
    r "You were born on a tuesday night."
    r "The doctor told us that you were likley to be a seer."
    l "But we were not 100 percent sure."
    r "Then, when you were born, I first saw your big, beatiful blue eyes"
    r "And we both knew."
    r "That you were special."
    o "wow."
    r "but now its time for school!"
    o "mum..."
    r "come on otis, your going!"
    o "but, all my preschool freinds aren't going."
    r "otis. It's because your special."
    o "but. but I don't want to be."
    l "come on my baby, you have to be strong."
    o "I didn't choose this life."
    l "but baby, you got lucky to be given this life."
    r "and your going to go in there, and give it your best shot."
    o "fine."
    

    return