# characters
define i = Character("Ivy")
define r = Character("Rose")
define k = Character("Kai")
define o = Character("Otis")
define a = Character("Amber")
define e = Character("Ellie")
define l = Character("Louis")

# backgrounds
image bg black = "#000000"
image day1 = Transform("images/day1.png", xysize=(1920, 1080))

# makes chars smaller
transform half:
    zoom 0.5

# starts the gameing here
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
    scene day1 with fade
    show boy1 at center, half
    show man1 at right, half
    show woman1 at left, half
    l "The day you where born was the best day of my life, Otis."
    a "Not for me!"
    "Rose says this jokingly, knowing that louis is true."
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
    "you drop him off, and your not"
    return