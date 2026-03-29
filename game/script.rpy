#LEVEL 1
define m = Character("Minh", color="#99ccff")
define nd3 = Character("Villager Elder", color="#E4F14C")
define nd1 = Character("Woman", color= "#E4F14C")
define nd2 = Character("Villagers", color="#E4F14C")
define g = Character("Thach Sung", color= "#FF0000")
define n = Character(None, kind=nvl)
#ANIMATION
define page_turn = ImageDissolve("page_mask.png", 1.5)
#LEVEL 2
define landlordlv2_char = Character("Landlord", color="#c8ffc8")
define farmerlv2_char = Character("Farmers", color="#ffc8c8")
define officiallv2_char = Character("Local Officer", color="#c8c8ff")
define villagetraderlv2_char = Character("Village Trader", color="#ffffc8")
define landownerlv2_char = Character("Landowner", color="#c8ffc8")
define farmer2lv2_char = Character("Farmer", color="#ffc8c8")
#LAST ATTRIBUTE LOST
default last_lost = "none"
#LEVEL 3
define villagersit1lv3_char = Character("Villager", color="#ffc8c8")
define localclerk_char = Character("Local Clerk", color="#c8c8ff")
define royalmessenger_char = Character("Royal Messenger", color="#ffffc8")
define worker_char = Character("Worker", color="#ffc8c8")
define caolo_char = Character("Cao Lo", color="#c8ffc8")
define villageartisan_char = Character("Village Artisan", color="#ffc8c8")
# Background Music and Ambiance
define audio.intro_bgm = "audio/intro.mp3"
define audio.menu_theme = "audio/waitandchangelevel.mp3"
define audio.village_bgm = "audio/bgmusic.mp3"

# Sound Effects (SFX)
define audio.sfx_click = "audio/click.mp3"
define audio.sfx_card = "audio/card.mp3"

default xu_coins = 0
default trust = 50
default loyalty = 50
default trust_choice_count = 0
default arrested = False
default current_situation = 0
default arrest_countdown_time = 60
default arrest_button_enabled = False

image introimg1 = Transform("introimg1.png", xysize=(1920, 1080))
image introimg2 = Transform("introimg2.png", xysize=(1920, 1080))
image introimg3 = Transform("introimg3.png", xysize=(1920, 1080))
image introimg4 = Transform("introimg4.png", xysize=(1920, 1080))
image introimg5 = Transform("introimg5.png", xysize=(1920, 1080))
image introimg6 = Transform("introimg6.png", xysize=(1920, 1080))
image introimg7 = Transform("introimg7.png", xysize=(1920, 1080))
image introlv31 = Transform("introlv31.png", xysize=(1920, 1080))
image introlv3loyal = Transform("introlv3loyal.png", xysize=(1920, 1080))
image introlv3trust = Transform("introlv3trust.png", xysize=(1920, 1080))
image introlv33 = Transform("introlv33.png", xysize=(1920, 1080))
image bglv1:
    "bglv1.png"
    size (1920, 1080)
image bglv2:
    "bglv2.png"
    size (1920, 1080)
image bglv3:
    "bglv3.png"
    size (1920, 1080)
image kimquy:
    "kimquy.png"
    zoom 0.7
image chieuchi:
    "chieuchi.png"
    yoffset 80
image outro3 = Transform("outro3.png", xysize = (1920,1080))
# --- LEVEL 2 INTRO IMAGES ---
image introlv2pic1 = Transform("introlv2pic1.png", xysize=(1920, 1080))
image introlv2pic2 = Transform("introlv2pic2.png", xysize=(1920, 1080))
image introlv2loyalty = Transform("introlv2loyalty.png", xysize=(1920, 1080))
image introlv2trust = Transform("introlv2trust.png", xysize=(1920, 1080))

#The End
image theend = Transform("theend.png", xysize=(1920, 1080))
image credit = Transform("credit.png", xysize=(1920, 1080))
transform chief_pos:
    xpos -100     # Moves him to the left
    yalign -0.75  # Keeps his feet at the bottom
    zoom 1.4      # Makes him 50% bigger. Adjust this number to go even larger!
transform woman_pos:
    xpos -200
    yalign -1.25
    zoom 1.4
transform governor_pos:
    xpos 1000
    yalign -0.75
    zoom 1.4
transform vil_pos:
    xpos -300     # Moves him to the left
    yalign -0.75  # Keeps his feet at the bottom
    zoom 1.4      # Makes him 50% bigger. Adjust this number to go even larger!
transform vil_pos2:
    xpos 100
    yalign -0.75
    zoom 1.4
transform vil_pos3:
    xpos 100
    yalign 1
    zoom 1.3
    yoffset 250
transform governor_pos2:
    xpos 1400
    yalign -0.75
    zoom 1.4
transform clerk_pos:
    xalign 0.85 # Keeps him on the right side of the screen
    yalign 0.75  # Glues his feet to the floor
    zoom 0.45
    yoffset 180
transform caolo_pos:
    xalign 0.9 # Keeps him on the right side of the screen
    yalign 0.75  # Glues his feet to the floor
    zoom 0.5
    yoffset 240
transform vil_pos4:
    xpos 90
    yalign 0.75
    zoom 0.45
    yoffset 220
style nvl_window:
    background None
    xpadding -100
    ypadding 400



label start:

    hide screen coin_counter_ui
    hide screen stat_bars_ui
    hide screen level_indicator_ui
    hide screen game_logo_ui
    
    # Hide the dialogue box since the text is on the images
    stop music fadeout 1.5
    window hide 

    # Play the rainy intro ambiance
    play music intro_bgm fadein 1.0

    # --- 2. THE INTRO CINEMATIC ---
    scene introimg1 with page_turn
    pause # Waits for the player to click

    scene introimg2 with page_turn
    pause

    scene introimg3 with page_turn
    pause

    scene introimg4 with page_turn
    pause

    scene introimg5 with page_turn
    pause

    scene introimg6 with page_turn
    pause

    scene introimg7 with page_turn
    pause

    # --- 3. TRANSITION TO LEVEL 1 ---
    # Fade to black before starting the actual level
    stop music fadeout 2.0
    scene black with fade
    pause 1.0
 
    jump situation_1
label situation_1:
    $ current_situation = 1
    # --- 1. NARRATOR PHASE ---
    # Start with the Narrator/Wait theme
    play music "audio/waitandchangelevel.mp3" fadein 2.0
    
    scene black with fade
    window hide
    nvl clear
    window show
    
    n "One evening, the Governor held a grand feast to display his wealth and power."
    nvl clear 

    n "Inside the hall, tables overflowed with meat, wine, and rice. But outside, the people gathered in silence."
    nvl clear 

    window hide

    # --- 2. TRANSITION BACK TO VILLAGE ---
    stop music fadeout 2.0
    scene bglv1 with Dissolve(2.5) 
    play music "audio/bgmusic.mp3" fadein 2.5 

    show screen game_logo_ui 
    show screen level_indicator_ui with easeinright
    show screen coin_counter_ui with easeinleft
    show screen stat_bars_ui with easeinleft

    # --- THE GOVERNOR APPEARS ---
    show g at governor_pos:
        xoffset 1500          # Starts him way off-screen to the left
        ease 1.5 xoffset 0     # Glides him in smoothly over 1.5 seconds
    
    g "More wine! Bring more wine!"
    g "Throw those scraps away, I only want the freshest meat!"

    # --- THE GOVERNOR LEAVES, MINH REFLECTS ---
    hide g with easeoutright
    
    m "So much food... thrown away like dirt. Yet outside these walls, the people starve."

    # --- THE WOMAN APPEARS ---
    show nd1 at woman_pos:
        xoffset -1500          # Starts him way off-screen to the left
        ease 1.5 xoffset 0     # Glides him in smoothly over 1.5 seconds
    
    nd1 "Please... just a little food for my child."
    hide nd1 with easeoutleft
    m "The Governor's food belongs to the court."
    m "But wasting food while the people starve… Is this justice?"

    # --- THE SCENARIO CARD CHOICE ---
    call screen scenario_screen(
        "A mother begs for scraps while the Governor wastes a feast. Your choice?", 
        "Give her the food. No one should starve.",       # Trust Card
        "Enforce the Governor's law. No theft allowed.",  # Loyalty Card
        "Demand a trade. Nothing in life is free.",       # Coin Card
        "insposit2.png",
    )

    $ choice = _return

    if choice == "trust":
        $ trust += 15
        $ loyalty -= 10
        $ last_lost = "loyalty"
        $ trust_choice_count += 1

        show screen attribute_popup("Trust", 15, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Loyalty", 10, "-", "#ff0000", 300) as popup_2

        m "[[Trust]: Do not be afraid. Take what you need and go quickly. Food should never be wasted while people go hungry."
        "She clutches the scraps to her chest, whispering a blessing as she vanishes."

        if loyalty <= 25:
            jump arrested

    elif choice == "loyalty":
        $ loyalty += 15
        $ trust -= 15
        $ last_lost = "trust"
        $ trust_choice_count = 0
        show screen attribute_popup("Loyalty", 15, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Trust", 15, "-", "#ff0000", 300) as popup_2

        m "[[Loyalty]: Stop! This food belongs to the Governor. Taking it is a crime. Leave before I arrest you!"
        "The woman shrinks back into the shadows, empty-handed."

    elif choice == "coins":
        $ xu_coins += 30
        $ trust -= 10
        $ trust_choice_count = 0

        show screen attribute_popup("Coins", 30, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Trust", 10, "-", "#ff0000", 300) as popup_2

        m "[[Coins]: Wait. You want this food? What do you have to trade? I don't give things away for free."
        "She hands you a small, worn copper ring in exchange for the leftovers."

    # --- CONCLUSION ---
        "And so Minh made his choice beneath the lantern light, a choice between power, compassion, and greed."
        "For in times of plenty, waste reveals the true heart of those in power."
        jump situation_2
    label situation_2:
    $ current_situation = 2
    # --- 1. HIDE UI & SWITCH TO NARRATOR MUSIC ---
    hide screen coin_counter_ui
    hide screen stat_bars_ui
    hide screen level_indicator_ui
    hide screen game_logo_ui
    
    # Stop village music and start Narrator theme
    stop music fadeout 1.5
    play music "audio/waitandchangelevel.mp3" fadein 2.0
    
    scene black with fade
    window hide
    nvl clear
    window show

    n "In a small village, the people are starving while the Governor hoards the wealth."
    nvl clear

    n "Minh, a simple cook, watches as the Village Elder approaches with a heavy heart."
    nvl clear

    window hide

    # --- 2. TRANSITION TO GAMEPLAY ---
    # Stop the narrator music to make room for the village theme
    stop music fadeout 2.0
    scene bglv1 with Dissolve(2.5)
    play music "audio/bgmusic.mp3" fadein 2.5

    # Show UI with animations
    show screen game_logo_ui 
    show screen level_indicator_ui with easeinright
    show screen coin_counter_ui with easeinleft
    show screen stat_bars_ui with easeinleft
   
    m "By decree of the Governor, this land and its harvest now belong to the court!"
    show nd3 at chief_pos:
        xoffset -1500          # Starts him way off-screen to the left
        ease 1.5 xoffset 0     # Glides him in smoothly over 1.5 seconds
    nd3 "Please, Officer Minh... we worked this land with our bare hands. If you take the melons away, our children will go hungry."
    hide nd3 with easeoutleft
    m "The decree says the harvest belongs to the court…"
    m "Yet my heart says it belongs to the people."
    m "What should I do?"
    
    call screen scenario_screen(
        "The Governor demands the harvest. Your decision?", 
        "Report failure and hide the crop.",   # t_consequence
        "Enforce the law immediately.",        # l_consequence
        "Keep the best for yourself.",          # c_consequence
        "insposit1.png",
    )

    # _return stores the value from the 'Action Return' in screens.rpy
    $ choice = _return

    if choice == "trust":
        $ trust += 15
        $ loyalty -= 10
        $ last_lost = "loyalty"
        $ trust_choice_count += 1
        show screen attribute_popup("Trust", 15, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Loyalty", 10, "-", "#ff0000", 300) as popup_2
        m "[[Trust]: Hmm... these melons look spoiled. Hide the good ones quickly. I will report that the harvest failed."

        if loyalty <= 25:
            jump arrested

    elif choice == "loyalty":
        $ loyalty += 15
        $ trust -= 15
        $ last_lost = "trust"
        $ trust_choice_count = 0
        show screen attribute_popup("Loyalty", 15, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Trust", 15, "-", "#ff0000", 300) as popup_2
        m "[[Loyalty]: The law is the law. Step aside. All melons must be moved to the government warehouse now!"

    elif choice == "coins":
        $ xu_coins += 50
        $ trust -= 5
        $ trust_choice_count = 0
        show screen attribute_popup("Coins", 50, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Trust", 5, "-", "#ff0000", 300) as popup_2
        m "[[Coins]: I may help you... but kindness has a price. Fill my bag with the finest melons, and the rest may stay."
        "The Elder nods slowly, placing the heaviest, ripest melons into your satchel."
        "And so the young guard made his choice, a choice that would echo far beyond the fields of melons."
        jump situation_3
    label situation_3:
    $ current_situation = 3
    # --- 1. HIDE UI & SWITCH TO NARRATOR MUSIC ---
    hide screen coin_counter_ui
    hide screen stat_bars_ui
    hide screen level_indicator_ui
    hide screen game_logo_ui
    
    # Switch to the 'Wait/Narrator' music for the transition
    play music "audio/waitandchangelevel.mp3" fadein 2.0
    
    scene black with fade
    window hide
    nvl clear
    window show
    
    n "After the feast, the District Magistrate was still not satisfied."
    nvl clear 

    n "He wanted something rarer, something legendary, to impress the High Lords and secure his promotion."
    nvl clear 

    n "Soon he heard whispers of a strange dish known among the villagers as 'Stone Soup.'"
    nvl clear 

    n "They say it is a dish of patience — a meal that takes time and care to prepare."
    nvl clear 

    n "Curious and ambitious, the Magistrate summoned Minh."
    nvl clear 

    window hide

    # --- 2. TRANSITION TO LEVEL 1 BACKGROUND & SWITCH MUSIC ---
    # Fade out the narrator music and fade in the village music
    stop music fadeout 2.0
    scene bglv1 with Dissolve(2.5) 
    play music "audio/bgmusic.mp3" fadein 2.5 

    show screen game_logo_ui 
    show screen level_indicator_ui with easeinright
    show screen coin_counter_ui with easeinleft
    show screen stat_bars_ui with easeinleft

    # --- 3. CHARACTERS GLIDE IN ---
    show g at governor_pos:
        xoffset 1500
        ease 1.5 xoffset 0
    
    g "Minh! The villagers speak of a legendary dish called Stone Soup. Find it and prepare it for my table."
    g "I want a meal worthy of the court."
    hide g with easeoutright
    m "Stone Soup... I have heard the stories. But such a dish cannot be made quickly. It is a dish of patience and hunger, not of gold and jewels."

    show nd2 at vil_pos:
        xoffset -1500
        ease 1.5 xoffset 0
    
    nd2 "The Magistrate’s hunger has no end… Today it is melons, tomorrow it is rice."
    nd2 "Yet the people’s bowls grow emptier each season."
    hide nd2 with easeoutleft
    m "He wants a miracle, but he does not understand the toil behind a simple meal."
    m "Should I feed his greed, or teach him the lesson of the 'Stone Soup'?"

    # --- 4. CHOICE CARDS ---
    call screen scenario_screen(
        "The Magistrate demands the legendary Stone Soup. Your decision?", 
        "Delay the demand and let the pot simmer.",
        "Gather the finest ingredients for his meal.",
        "Take rare ingredients for yourself first.",
        "insposit3.png",
    )

    $ choice = _return

    # --- 5. CONSEQUENCES ---
    if choice == "trust":
        $ trust += 15
        $ loyalty -= 10
        $ last_lost = "loyalty"
        $ trust_choice_count += 1
        show screen attribute_popup("Trust", 15, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Loyalty", 10, "-", "#ff0000", 300) as popup_2
        m "[[Trust]: This dish takes time, Sir. It must simmer slowly before its true flavor appears. Please allow the pot to boil… and return tomorrow."

        if loyalty <= 25:
            jump arrested

    elif choice == "loyalty":
        $ loyalty += 15
        $ trust -= 15
        $ last_lost = "trust"
        $ trust_choice_count = 0
        show screen attribute_popup("Loyalty", 15, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Trust", 15, "-", "#ff0000", 300) as popup_2
        m "[[Loyalty]: I will gather the finest ingredients from every household in the village. The Magistrate will have his legendary meal."

    elif choice == "coins":
        $ xu_coins += 30
        $ trust -= 10
        $ trust_choice_count = 0
        show screen attribute_popup("Coins", 30, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Trust", 10, "-", "#ff0000", 300) as popup_2
        m "[[Coins]: Such a rare dish requires rare ingredients, my lord. Allow me to gather them properly."

    # --- 6. CONCLUSION ---
        "As the soup pot bubbled, another day passed in the village..."


        jump level_2_intro
    label level_2_intro:
    # --- 1. PREPARE THE SCREEN ---
    hide screen coin_counter_ui
    hide screen stat_bars_ui
    hide screen level_indicator_ui
    hide screen game_logo_ui
    window hide
    
    # --- 2. SWITCH TO NARRATOR MUSIC ---
    stop music fadeout 1.5
    play music "audio/waitandchangelevel.mp3" fadein 2.0

    scene black with fade
    pause 0.5

    # --- 3. THE CINEMATIC ---
    scene introlv2pic1 with page_turn
    pause

    if loyalty > trust:
        scene introlv2loyalty with page_turn
        pause
    
    # If Trust is higher (or if they are perfectly tied)
    else:
        scene introlv2trust with page_turn
        pause

    scene introlv2pic2 with page_turn
    pause

    # --- 5. TRANSITION TO LEVEL 2 GAMEPLAY ---
    stop music fadeout 2.0
    scene black with fade
    pause 1.0
    
    # Ready for the first situation of the new level!
    label situation_4:
    $ current_situation = 4
    hide screen coin_counter_ui
    hide screen stat_bars_ui
    hide screen level_indicator_ui2
    hide screen game_logo_ui
    
    stop music fadeout 1.5
    play music "audio/waitandchangelevel.mp3" fadein 2.0
    
    scene black with fade
    window hide
    nvl clear
    window show

    n "The once-barren land now breathes with life again, and hope has returned to the village. Because of your leadership, the Court has promoted you to District Magistrate."
    nvl clear
    
    n "Yet prosperity brings new challenges, poverty does not disappear, it simply moves quietly through the district. Now, it is your duty to decide how prosperity will flow among the people."
    nvl clear
    
    n "A severe drought strikes the district, threatening the newly reclaimed fields. To save the crops, canals must be built to carry water across the land."
    nvl clear
    
    n "However, powerful landlords insist that the canals flow through their fields first, while smaller farmers would have to pay a water tax to use the system. The decision now lies in the hands of the district magistrate."
    nvl clear
    
    window hide

    stop music fadeout 2.0
    scene bglv2 with Dissolve(2.5)
    play music "audio/bgmusic.mp3" fadein 2.5
    
    show screen game_logo_ui
    show screen level_indicator_ui2 with easeinright
    show screen coin_counter_ui with easeinleft
    show screen stat_bars_ui with easeinleft

    m "By order of the district office, the irrigation system will soon begin operation. The canals will determine who prospers… and who struggles."
    
    # Landlord appears at vil_pos, speaks, then hides
    show landlordlv2 at vil_pos2 with easeinleft
    landlordlv2_char "Magistrate Minh, our families have owned this land for generations. It is only proper that the canals serve our fields first. If the smaller farmers wish to use the water, they may pay the proper fees."
    hide landlordlv2 with dissolve
    
    # Farmer appears at vil_pos, speaks, then hides
    show farmerlv2 at vil_pos2 with easeinleft
    farmerlv2_char "My lord… we are the ones who work these fields every day. If the water never reaches our land, nothing will grow. We ask for no privilege but for the chance to farm and feed our families."
    farmerlv2_char "Please… water should belong to everyone."
    hide farmerlv2 with dissolve
    
    m "Water is the lifeblood of the land. If it flows only to the powerful, the poor will remain trapped in drought."
    m "But if I oppose the landlords, I may lose the support that keeps the district stable. How should prosperity flow through this land?"

    call screen scenario_screen(
        "A severe drought strikes. Who gets priority for the new canals?",
        "Water belongs to the land. Serve every household equally.",
        "Flow through landlords' estates first. Others pay a fee.",
        "Those who contribute more funding get priority access.",
        "insposit4.png"
    )
    
    $ choice = _return

    if choice == "trust":
        $ trust += 15
        $ loyalty -= 10
        $ last_lost = "loyalty"
        $ trust_choice_count += 1
        show screen attribute_popup("Trust", 15, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Loyalty", 10, "-", "#ff0000", 300) as popup_2

        if loyalty <= 25:
            jump arrested

    elif choice == "loyalty":
        $ loyalty += 15
        $ trust -= 15
        $ last_lost = "trust"
        $ trust_choice_count = 0
        show screen attribute_popup("Loyalty", 15, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Trust", 15, "-", "#ff0000", 300) as popup_2
    elif choice == "coins":
        $ xu_coins += 30
        $ trust -= 10
        $ trust_choice_count = 0
        show screen attribute_popup("Coins", 30, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Trust", 10, "-", "#ff0000", 300) as popup_2

    "And so the young magistrate made his decision, a decision that would shape the flow of this district’s prosperity."


# --- SITUATION 5 (LEVEL 2 - PART 2: THE MARKET) ---
label situation_5:
    $ current_situation = 5
    hide screen coin_counter_ui
    hide screen stat_bars_ui
    hide screen level_indicator_ui2
    hide screen game_logo_ui
    
    stop music fadeout 1.5
    play music "audio/waitandchangelevel.mp3" fadein 2.0
    
    scene black with fade
    window hide
    nvl clear
    window show
    
    n "After the canals were built, the fields slowly turned green again. Around the riverbank, people spoke of Chu Dong Tu and Princess Tien Dung, the couple said to have once received sacred blessings from a wandering monk."
    nvl clear
    
    n "Wherever they traveled, trade and life followed. Farmers, fishermen, and travelers gathered by the river, and a small market slowly grew."
    nvl clear
    
    n "But one day the couple vanished, and people believed they had ascended beyond the mortal world. The market remained by the river… yet time had begun to change it."
    nvl clear
    
    n "Now the young magistrate must decide what this market will become."
    nvl clear
    
    window hide
    
    stop music fadeout 2.0
    scene bglv2 with Dissolve(2.5)
    play music "audio/bgmusic.mp3" fadein 2.5
    
    show screen game_logo_ui
    show screen level_indicator_ui2 with easeinright
    show screen coin_counter_ui with easeinleft
    show screen stat_bars_ui with easeinleft
    
    # Official right, Trader left.
    show officiallv2 at governor_pos2 with easeinright
    officiallv2_char "Magistrate Minh, this market grows larger every season. Traders from many villages gather here. Yet it was never formally approved by the court. If markets begin appearing without order, authority may weaken."
    hide officiallv2 with easeoutright

    show villagetraderlv2 at vil_pos3 with easeinleft
    villagetraderlv2_char "My lord… people say this place began with the blessings of Saint Chu Dong Tu and Princess Tien Dung. Because of this market, farmers can sell their harvest and fishermen their catch."
    villagetraderlv2_char "But these days… the best stalls are taken early. Those with money choose the good places. The rest of us simply sit by the roadside and hope someone will stop to buy."
    villagetraderlv2_char "Still… it is better than having no market at all."
    hide villagetraderlv2 with easeoutleft
    
    m "A market born from faith and humble beginnings now feeds many families. Yet the voices I hear are not all the same."
    m "If trade grows freely, the people may prosper. But if it grows beyond the court’s order… the court may see it as defiance."

    call screen scenario_screen(
        "What will become of the growing riverside market?",
        "Allow the market to remain open so local trade can grow freely.",
        "Close the market and bring trade back under official control.",
        "Legalize the market but collect new trade taxes from all merchants.",
        "insposit5.png"
    )
    
    $ choice = _return

    if choice == "trust":
        $ trust += 15
        $ loyalty -= 10
        $ last_lost = "loyalty"
        $ trust_choice_count += 1
        show screen attribute_popup("Trust", 15, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Loyalty", 10, "-", "#ff0000", 300) as popup_2

        if loyalty <= 25:
            jump arrested

    elif choice == "loyalty":
        $ loyalty += 15
        $ trust -= 15
        $ last_lost = "trust"
        $ trust_choice_count = 0
        show screen attribute_popup("Loyalty", 15, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Trust", 15, "-", "#ff0000", 300) as popup_2
    elif choice == "coins":
        $ xu_coins += 30
        $ trust -= 10
        $ trust_choice_count = 0
        show screen attribute_popup("Coins", 30, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Trust", 10, "-", "#ff0000", 300) as popup_2

    "The small riverside market may soon grow into something greater. Minh’s decision will shape whether it becomes a source of control… or prosperity."


# --- SITUATION 6 (LEVEL 2 - PART 3: THE BRIDGE) ---
label situation_6:
    $ current_situation = 6
    hide screen coin_counter_ui
    hide screen stat_bars_ui
    hide screen level_indicator_ui2
    hide screen game_logo_ui
    
    stop music fadeout 1.5
    play music "audio/waitandchangelevel.mp3" fadein 2.0
    
    scene black with fade
    window hide
    nvl clear
    window show
    
    n "The district is growing, but travel is still slow and difficult. Minh plans to build a new road and a stone bridge to connect the district with other regions."
    nvl clear
    
    n "However, the shortest route crosses land owned by powerful families, and they strongly oppose the plan."
    nvl clear
    
    window hide
    
    stop music fadeout 2.0
    scene bglv2 with Dissolve(2.5)
    play music "audio/bgmusic.mp3" fadein 2.5
    
    show screen game_logo_ui
    show screen level_indicator_ui2 with easeinright
    show screen coin_counter_ui with easeinleft
    show screen stat_bars_ui with easeinleft
    
    # Landowner right, Farmer2 left.
    show landownerlv2 at governor_pos2 with easeinright
    landownerlv2_char "Magistrate Minh, these lands belong to our families and have been protected for generations. Your road cannot pass through them. If you want this land, you must pay a very high price."
    hide landownerlv2 with easeoutright
    
    show farmer2lv2 at vil_pos3 with easeinleft
    farmer2lv2_char "My lord, if the road is built, we can finally sell our goods in other markets. It would change the lives of many farmers in this district."
    hide farmer2lv2 with easeoutleft
    
    m "A new road could bring great prosperity to the district. But every decision has consequences."
    m "If I avoid powerful families, the road will be longer and harder for poor villagers to use. If I force the plan forward, the elites may become my enemies."

    call screen scenario_screen(
        "How will the new road and stone bridge be built?",
        "Take the land needed for the shortest road for everyone.",
        "Build around the landlords' lands to avoid conflict.",
        "Let wealthy families build it and collect tolls.",
        "insposit6.png"
    )
    
    $ choice = _return

    if choice == "trust":
        $ trust += 15
        $ loyalty -= 15
        $ last_lost = "loyalty"
        $ trust_choice_count += 1
        show screen attribute_popup("Trust", 15, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Loyalty", 15, "-", "#ff0000", 300) as popup_2

        if loyalty <= 25:
            jump arrested

    elif choice == "loyalty":
        $ loyalty += 15
        $ trust -= 10
        $ last_lost = "trust"
        $ trust_choice_count = 0
        show screen attribute_popup("Loyalty", 15, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Trust", 10, "-", "#ff0000", 300) as popup_2
    elif choice == "coins":
        $ xu_coins += 30
        $ trust -= 15
        $ trust_choice_count = 0
        show screen attribute_popup("Coins", 30, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Trust", 15, "-", "#ff0000", 300) as popup_2

    "The road will shape the future of the district. Minh must decide which path the people will follow."

label level_3_intro:
    hide screen coin_counter_ui
    hide screen stat_bars_ui
    hide screen level_indicator_ui2
    hide screen game_logo_ui
    
    stop music fadeout 1.5
    play music "audio/waitandchangelevel.mp3" fadein 2.0
    
    scene black with fade
    pause 1.0
    
    show introlv31 with page_turn
    pause
    
    if loyalty > trust:
        show introlv3loyal with page_turn
        pause
    else:
        show introlv3trust with page_turn
        pause
        
    show introlv33 with page_turn
    pause
    
    stop music fadeout 2.0
    scene black with fade
    pause 1.0
# --- SITUATION 7 (LEVEL 3 - PART 1: THE TAX AUDIT) ---
label situation_7:
    $ current_situation = 7
    hide screen coin_counter_ui
    hide screen stat_bars_ui
    hide screen level_indicator_ui2 # Hides the Level 2 indicator from the previous scene
    hide screen game_logo_ui
    
    stop music fadeout 1.5
    play music "audio/waitandchangelevel.mp3" fadein 2.0
    
    scene black with fade
    window hide
    nvl clear
    window show

    n "As Thai Thu, Minh now oversees the tax system across the province. Recently, complaints have begun to rise from several villages."
    nvl clear
    
    n "Farmers say new payments appear every season, including fees for “protection,” “administration,” and other costs they barely understand."
    nvl clear
    
    n "Most of these records come from the office of Ly Thong, the man responsible for managing the district’s accounts."
    nvl clear
    
    window hide

    stop music fadeout 2.0
    scene bglv3 with Dissolve(2.5)
    play music "audio/bgmusic.mp3" fadein 2.5
    
    show screen game_logo_ui
    show screen level_indicator_ui3 with easeinright # Shows the new Level 3 indicator
    show screen coin_counter_ui with easeinleft
    show screen stat_bars_ui with easeinleft
    
    show villagersit1lv3 at vil_pos3 with easeinleft
    villagersit1lv3_char "My lord… we have always paid our taxes. But every harvest there is something new. First land tax, then harvest tax… now a “protection fee.” We do not know who we are being protected from. We only know there is less rice left for our children."
    villagersit1lv3_char "Forgive us for speaking so openly. But sometimes people whisper about the old story of Thach Sanh and Ly Thong. They say the world has not changed much… the Ly Thongs still seem to find a way to live well."
    hide villagersit1lv3 with easeoutleft
    
    show localclerk at clerk_pos with easeinright
    localclerk_char "Magistrate Minh, according to the official records, everything appears in order. Official Ly Thong explains that the additional fees are necessary to maintain security and administration in the villages."
    hide localclerk with easeoutright
    
    m "The records look clean, yet the voices of the people tell another story. If the accounts hide the truth, justice itself has been twisted."
    m "But exposing a man like Ly Thong may shake the entire chain of officials above him."

    call screen scenario_screen(
        "How will you handle the suspicious tax records?",
        "Audit records and establish a Public Tax Board.",
        "Accept the report and maintain stability.",
        "Demand a private settlement payment quietly.",
        "insposit7.png"
    )
    
    $ choice = _return

    if choice == "trust":
        $ trust += 15
        $ loyalty -= 15
        $ last_lost = "loyalty"
        $ trust_choice_count += 1
        show screen attribute_popup("Trust", 15, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Loyalty", 15, "-", "#ff0000", 300) as popup_2

        if loyalty <= 25:
            jump arrested

    elif choice == "loyalty":
        $ loyalty += 15
        $ trust -= 15
        $ last_lost = "trust"
        $ trust_choice_count = 0
        show screen attribute_popup("Loyalty", 15, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Trust", 15, "-", "#ff0000", 300) as popup_2
    elif choice == "coins":
        $ xu_coins += 30
        $ trust -= 15
        $ last_lost = "trust"
        $ trust_choice_count = 0
        show screen attribute_popup("Coins", 30, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Trust", 15, "-", "#ff0000", 300) as popup_2

    "Minh’s decision may have revealed the truth, or have allowed the lie to continue."


# --- SITUATION 8 (LEVEL 3 - PART 2: CO LOA CITADEL) ---
label situation_8:
    $ current_situation = 8
    hide screen coin_counter_ui
    hide screen stat_bars_ui
    hide screen level_indicator_ui3
    hide screen game_logo_ui
    
    stop music fadeout 1.5
    play music "audio/waitandchangelevel.mp3" fadein 2.0
    scene black with fade
    show chieuchi with dissolve
    pause
    hide chieuchi with dissolve
    
    window hide
    nvl clear
    window show
    
    n "Not long after the tax reforms, a royal command arrived. The king had ordered the construction of Co Loa Citadel, a great fortress to defend the northern frontier."
    nvl clear
    
    n "Yet something was wrong. Each day the workers raised new walls, and each night the earth seemed to swallow them again."
    nvl clear
    
    n "Some blamed unstable ground. Others whispered that certain officials—angered by the fall of Ly Thong—were quietly sabotaging the work."
    nvl clear
    
    window hide
    
    stop music fadeout 2.0
    scene bglv3 with Dissolve(2.5)
    play music "audio/bgmusic.mp3" fadein 2.5
    
    show screen game_logo_ui
    show screen level_indicator_ui3 with easeinright
    show screen coin_counter_ui with easeinleft
    show screen stat_bars_ui with easeinleft
    
    show royalmessenger at clerk_pos with easeinright
    royalmessenger_char "Governor Minh, the king expects the citadel to stand soon. The frontier grows uneasy, and the court cannot afford delay."
    hide royalmessenger with easeoutright
    
    show worker at vil_pos4 with easeinleft
    worker_char "My lord… we build the walls each day, yet every night they fall again. Some say the land itself refuses the stones. Others say unseen hands are tearing them down."
    worker_char "Governor, the soil here cannot hold simple earth walls. We must fire stronger bricks and bind them with lime. Done well, the citadel will stand for generations. But the workers must be paid fairly, or no one will stay long enough to finish it."
    hide worker with easeoutleft
    
    # Mythic Moment
    stop music fadeout 1.0
    scene black with fade
    show kimquy at center with dissolve
    "One night, as Minh inspected a spring beneath the unfinished walls, the water stirred. Kim Quy, the Golden Turtle, rose from the depths."
    "The spirit revealed the hidden lines of the land and left a sacred claw, the Mong Than, a sign that the citadel should be built with justice."
    hide kimquy with dissolve
    scene bglv3 with fade
    play music "audio/bgmusic.mp3" fadein 1.0
    
    m "A fortress is not built by stone alone. If fear and exhaustion rule the work, even the tallest walls will crumble."

    call screen scenario_screen(
        "How will you build the Co Loa Citadel?",
        "Pay workers fairly and teach improved brick-firing techniques.",
        "Force villagers to finish the citadel quickly.",
        "Cut materials and use saved Coins to buy rival factions' loyalty.",
        "insposit8.png"
    )
    
    $ choice = _return

    if choice == "trust":
        $ trust += 15
        $ loyalty -= 10
        $ last_lost = "loyalty"
        $ trust_choice_count += 1
        show screen attribute_popup("Trust", 15, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Loyalty", 10, "-", "#ff0000", 300) as popup_2

        if loyalty <= 25:
            jump arrested

    elif choice == "loyalty":
        $ loyalty += 15
        $ trust -= 15
        $ last_lost = "trust"
        $ trust_choice_count = 0
        show screen attribute_popup("Loyalty", 15, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Trust", 15, "-", "#ff0000", 300) as popup_2
    elif choice == "coins":
        $ xu_coins += 30
        $ trust -= 15
        $ last_lost = "trust"
        $ trust_choice_count = 0
        show screen attribute_popup("Coins", 30, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Trust", 15, "-", "#ff0000", 300) as popup_2

    "One day the walls of Co Loa would stand tall. And when they did, they would stand upon the choice Minh made here."


# --- SITUATION 9 (LEVEL 3 - PART 3: THE LEGACY) ---
label situation_9:
    $ current_situation = 9
    hide screen coin_counter_ui
    hide screen stat_bars_ui
    hide screen level_indicator_ui3
    hide screen game_logo_ui
    
    stop music fadeout 1.5
    play music "audio/waitandchangelevel.mp3" fadein 2.0
    
    scene black with fade
    window hide
    nvl clear
    window show
    
    n "The citadel of Co Loa now stands strong. Roads built in earlier years carry merchants, tools, and knowledge across the region."
    nvl clear
    
    n "Yet Minh knows his time in this land is nearing its end."
    nvl clear
    
    n "One evening, he meets Cao Lo, a quiet craftsman studying strange designs for powerful weapons. Minh realizes that true strength may not lie in weapons alone, but in the knowledge a people carry into the future."
    nvl clear
    
    window hide
    
    stop music fadeout 2.0
    scene bglv3 with Dissolve(2.5)
    play music "audio/bgmusic.mp3" fadein 2.5
    
    show screen game_logo_ui
    show screen level_indicator_ui3 with easeinright
    show screen coin_counter_ui with easeinleft
    show screen stat_bars_ui with easeinleft
    
    show caolo at caolo_pos with easeinright
    caolo_char "Governor, these designs could change warfare. With the right knowledge, our defenses would become far stronger."
    hide caolo with easeoutright
    
    show villageartisan at vil_pos3 with easeinleft
    villageartisan_char "My lord, people in the villages struggle with illness and poor tools. If we knew better ways to make glass or soap, our lives could change."
    hide villageartisan with easeoutleft
    
    m "A fortress may protect a kingdom for a time. But knowledge can protect generations. If I must leave this era, what should I leave behind?"
    
    "Using Cao Lo as a bridge, Minh began sharing knowledge from beyond this age — the making of glass, to see the world more clearly, and soap, to protect the health of the people."

    call screen scenario_screen(
        "What knowledge will you leave behind?",
        "Spread glass and soap making to village craftsmen.",
        "Teach only the Repeating Crossbow to protect the military.",
        "Sell exclusive rights to foreign merchants.",
        "insposit9.png"
    )
    
    $ choice = _return

    if choice == "trust":
        $ trust += 20
        $ loyalty -= 15
        $ last_lost = "loyalty"
        $ trust_choice_count += 1
        show screen attribute_popup("Trust", 20, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Loyalty", 15, "-", "#ff0000", 300) as popup_2

        if loyalty <= 25:
            jump arrested

    elif choice == "loyalty":
        $ loyalty += 20
        $ trust -= 15
        $ last_lost = "trust"
        $ trust_choice_count = 0
        show screen attribute_popup("Loyalty", 20, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Trust", 15, "-", "#ff0000", 300) as popup_2
    elif choice == "coins":
        $ xu_coins += 40
        $ trust -= 20
        $ last_lost = "trust"
        $ trust_choice_count = 0
        show screen attribute_popup("Coins", 40, "+", "#00ff00", 220) as popup_1
        show screen attribute_popup("Trust", 20, "-", "#ff0000", 300) as popup_2

    "Long after Minh is gone, the walls of Co Loa will remain. But the true legacy of this era will depend on what knowledge he chooses to leave behind."
label arrested:
    # Simple jump to situation_10 (arrest holding screen)
    jump situation_10


label situation_10:
    # --- ARREST HOLDING SCREEN (60 SECOND DETENTION) ---
    # NOTE: Do NOT change current_situation here - we need it to continue to the right next situation
    hide screen coin_counter_ui
    hide screen stat_bars_ui
    hide screen level_indicator_ui
    hide screen level_indicator_ui2
    hide screen level_indicator_ui3
    hide screen game_logo_ui

    stop music fadeout 1.5
    play music "audio/waitandchangelevel.mp3" fadein 2.0

    scene black with fade
    window hide
    nvl clear
    window show

    n "Too many times you have chosen trust over order. The court has noticed your sympathy for the people."
    nvl clear

    n "Generals loyal to the current regime grow suspicious of your intentions. They fear your compassion may weaken their control."
    nvl clear

    n "Your days of authority have come to an end... or so they thought."
    nvl clear

    window hide

    stop music fadeout 2.0
    scene black with fade
    pause 1.0

    play music "audio/waitandchangelevel.mp3" fadein 1.0
    scene black with fade

    window show
    n "On a quiet morning, soldiers arrive at your residence."
    n "\"By order of the throne, you are under arrest for treason against the state.\""

    pause 1.0
    window hide

    # --- ARREST SCREEN: 60 SECOND COUNTDOWN WITH BUTTON ---
    # Initialize countdown variables
    $ arrest_countdown_time = 60
    $ arrest_button_enabled = False
    
    # Show screen and wait for player to click Next button
    # The timer displayable in the screen handles the countdown automatically
    $ result = renpy.call_screen("arrest_countdown")
    
    pause 1.0

    # --- BREAK FREE FROM ARREST ---
    scene black with fade
    play music "audio/bgmusic.mp3" fadein 1.0
    window show

    n "A mysterious benefactor intervenes with evidence of your innocence."
    n "The charges are dropped, and you are released."
    nvl clear

    n "Your reputation among the generals has been damaged, but you are free to continue your duties."
    n "You have been given a second chance. Earn back their trust carefully."
    nvl clear

    # Increase loyalty to help recover from arrest status
    $ loyalty += 10
    $ trust_choice_count = 0  # Reset the counter

    show screen attribute_popup("Loyalty", 10, "+", "#00ff00", 220) as popup_1

    pause 1.5

    window hide
    pause 1.0

    # Continue based on which situation triggered arrest
    if current_situation == 1:
        jump situation_2
    elif current_situation == 2:
        jump situation_3
    elif current_situation == 3:
        jump level_2_intro
    elif current_situation == 4:
        jump situation_5
    elif current_situation == 5:
        jump situation_6
    elif current_situation == 6:
        jump level_3_intro
    elif current_situation == 7:
        jump situation_8
    elif current_situation == 8:
        jump situation_9
    elif current_situation == 9:
        jump outro
    else:
        jump situation_2




label outro:

    # Hide the UI or textbox if it's still showing
    window hide
    hide screen coin_counter_ui
    hide screen stat_bars_ui
    hide screen level_indicator_ui3
    hide screen game_logo_ui
    # Branch the ending based on stats
    # Adjust this condition to match your specific variable names and thresholds
    if choice == "trust":
        scene outrotrust
        with fade
        pause

    else:
        scene outroloyalty
        with fade
        pause

    # Continue to the common outro sequence
    scene outro2 
    with dissolve
    pause

    scene outro3 
    with dissolve
    pause

    # You might want a wilder transition here for the time warp, like 'hpunch' or 'pixellate'
    scene outro4 
    with hpunch 
    # Outcome check
    pause
    stop music fadeout 2.0
    if loyalty == trust:
        # fadein 1.0 makes the music swell in smoothly over 1 second
        play music "audio/ending5050.mp3" fadein 1.0 volume 0.5
        scene outcome5050
        with fade

    # 2. Check if loyalty is higher
    elif loyalty > trust:
        play music "audio/endingloyalty.mp3" fadein 1.0 volume 0.5
        scene outcomeloyalty
        with fade

    # 3. If neither of the above is true, trust MUST be higher
    else:
        play music "audio/endingtrust.mp3" fadein 1.0 volume 0.5
        scene outcometrust
        with fade
    pause
    # End the game and return to the main menu
    scene theend with dissolve
    pause
    scene credit with dissolve
    pause

    return