# You have just chosen to predict the world around you (sight)
    # obviously some very eloquent descriptions of the world around you (when it gets to it)
    # for now, maybe get to a stage where you wonder about what you look like, given you can see other things
# Path: yes > more > body > predict

# ACHIEVEMENT: VISION

# like spawn in your sight or whatever (maybe a choice as to what you think you'll see - make them wildly contrasting)
# perhaps a go insane possibility?
# Create like an orb of light
# 'shadows lurking in the dark' that kinda thing - add some mysteriousness
# ponder whether you should look at yourself or the world around you
    # if look at yourself, maybe start to amalgamate a body of sorts (human likely, maybe another kind? - maybe even more choices to change that)
    # once you start to see your own body and such, perhaps you realise the space around you and begin to explore
    # then other existences (that have the same body (human, animal, etc.) as you) start to appear, and you try and converse with them
    # realise they're making noise, but you can't hear???
    # develop hearing (ACHIEVEMENT)
    # then realise you don't understand them
        # lost cause or keep trying choices
        # if keep trying develop language (ACHIEVEMENT)
        # I guess this is the becoming human one (vision is the fundamental sense for humanity, everything builds off that)
        # (sink a lot of time into this, add lots of choices where you can die)
        # maybe meet their community and stuff, and your interactions with them provide opportunity for you to fuck things up.
        # have a 'try and fit in' choice or be unique
            # unique kills you obviously cause we don't like people that stand out
            # have a final 'BECOME HUMAN' achievement if you develop all the senses


### MAYBE MAKE IT THAT FOR SOME REASON YOU ACTUALLY DONT HAVE THE ABILITY TO HEAR, YET YOU DISCOVER ALL THE OTHER SENSES?
### WOULD MEAN YOU DONT HAVE TO WORRY ABOUT INTERACTING TEXT

from You_Exist_Imports import *

print("balls (developing vision)")

story = ["", ""]

for i, sentence in enumerate(story):
    print(sentence)
    if i < len(story) - 1:
        wait()
    else:
        choice = rp(input("> ").lower().strip())

        while choice != "" and choice != "":
            print("")
            wait()
            print("")
            choice = rp(input("> ").lower().strip())

        if choice == "":
            story = ["", ""]
            
        elif choice == "":
            story = ["", ""]

[
"Light begins to fill your vision, at first blinding but dimming as you adjust.",
"This is a strange experience, nearly overwhelming for you.",
"You've not experienced much at all, let alone this.",
"As the blanket, diffuse light begins to sharpen, you wonder what will await you.",
"Will you see (yourself), your (surroundings), or (nothing) at all?"

### Surroundings = DIE
### Nothing = DIE
### Yourself
    "You believe that you'll see yourself, once things come into focus.",
    "Naturally, you're curious as to what you'll look like.",
    "You have no idea if you'll like what you see, or be repulsed.",
    "That being said, do you even look like anything?",
    "You're mostly thought anyway.",
    "Is there even anything to see?"

    ### Yes + physicality >= 2 --> STRAIGHT TO PART 4: BUILDING YOU
        # add some flavour lines based on confidence stat in here
            # confidence ≤ -1: flickering, lose focus
            # 0 ≤ confidence ≤ 1: soft, almost fully there
            # confidence ≥ 2: sharp
        "It would appear... yes, there is.",
        "As the light fades from startling to scattered to dim, a formless shape appears in your vision, emitting a soft glow.",
        "All around you is a murky darkness.",
        "You are all there is.",
        "You think that's fitting, since you are all you've ever known.",
        "Matter of fact, it'd be a bit disconcerting if there was anything else.",
        "That being said, you turn your attention back to what you see, yourself."
        # (to part 4)
    ### Yes + physicality < 2 
        "It would appear... no?"
        "As the light fades from startling to scattered to dim, you look, and you look.",
        "Nothing is to be found.",
        "You could've sworn you were supposed to be there, but..."
        # (to part 3)
    ### No
        "As the light fades from startling to scattered to dim, it appears you were right."
        # (to part 3)

        
        # PART 3 #
        "Nothing is there.",
        "But you predicted that you'd at least see yourself, so surely something must *be*.",
        "Maybe you just can't see it at the moment.",
        "Perhaps if you knew what you were looking for, then you'd be able to find it.",
        "And by it, well... you.",
        "You ponder as to how you might appear to yourself.",
        "And from that, where would you first appear to yourself?",
        "Would you appear from a single (point), a (shape) that takes up space, or perhaps you'll just (wait) for something to happen?"

        ### Wait --> DIE

        ### Point
            "You think you would appear from a single point.",
            "You wait for some time, scouring your sight for a glimpse of yourself.",
            "Eventually, as you expected, a spot appears in your view.",
            "This must be you, the beginnings of you.",
            "However, you wonder if being only this dot is a bit lacklustre, since it should encapsulate all of you.",
            "Will there be (more) to you, or have you been (condensed) into just this spot?"
            
            ### Condensed --> DIE

            ### More:
                "You're convinced there should be more to you.",
                "All you need to do now is find the rest of you.",
                "Eventually, the spot begins to widen, and what seems to be you expands.",
                "You wonder to yourself, where will you end?", # This is effectively Q2 (-> Q1) as part of here to make it easier
                "Will there be a (sharp) end to you, will you (fade) into darkness, or will you (not end) at all?"

                ### Not end --> DIE

                ### Sharp
                    # form["end"] = "sharp"
                    "Sure enough, as the rest of your formless shape emerges from the darkness, there's a sudden end to you.",
                    "You find that comforting, as if there's more certainty in your existence.",
                    "With continued observation of yourself, you let your thoughts wander."
                    # to part 4, but skip Q2 (-> Q1)

                ### Fade
                    # form["end"] = "fade"
                    "Sure enough, as the rest of your formless shape emerges from the darkness, the confines of your existence peter out.",
                    "That... doesn't quite comfort you.",
                    "It's as if you're existence is somewhat uncertain.",
                    "With continued observation of yourself, while trying not to focus on your waning subsistence, you let your thoughts wander."
                    # to part 4, but skip Q2 (-> Q1)





        ### Shape
            "You think the whole shape of you will appear to you first",
            "As if influenced by your thoughts, a formless shape fades into existence, emitting a soft glow.",
            



            # part 3 is just to establish the body, then part 4 is all the questions


        


]