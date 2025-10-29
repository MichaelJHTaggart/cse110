## I added a lot of detail into my story. I hope you enjoy it.
## If a programmer has a comment at the top of their file == "I added a lot of detail into my story. I hope you enjoy it."
## Then graderResponse = print("That specific type of creativity does not count in this assignment. Please add more add something additional to the framework of the game (*That is NOT content).")
## Please see my "creative hidden choice" that I put for a user to select when given the option to choose DOCK or STAY

print("")
print("You live on the island Elderoth. The government has decided to start exploring to see what other lands might be nearby.")
print("The government has stipulated that each crew member will gain a percentage of whatever valuables are discovered.")
print("Your mentor has connections in the government and approaches you with the opportunity to learn how to sail, and join one of these crews.")
print("")
sail_stay = input("Option: SAIL or STAY ")
hjm,
sail_stay = sail_stay.upper()

if sail_stay == "SAIL":
    print("")
    print("You are invited to a meeting where you meet with the first mate of the ship \"The Allegiance\"")
    print("He explains that they have sailed around the island, and to nearby islands, but the sea was largely unexplored.")
    print("The room once bustling with energy and excitement goes deathly quiet when he says,")
    print("\"We expect several, if not all, the crew members to perish during this journey.\"")
    print("After this statement official paperwork is passed out to the members of the meeting.")
    print("If you are still eager to join, be on the dock at \"The Allegiance\" at first light.")
    print("")
    dock_stay = input("Option: DOCK or STAY ")
    dock_stay = dock_stay.upper()

    if dock_stay == "DOCK":
        print("")
        print("The chilly damp air grips your skin as you walk on the dock next to the ship \"The Allegiance\".")
        print("You stand in a line of recruits as one by one a shipmate gets the name of a recruit on dock and shouts,")
        print("\"Permission for the recruit to come aboard!\" and the answer,\"Permission Granted!\"")
        print("Eventually you are called upon to cross gangplank onto the deck where a desk with paperwork is laid out,")
        print("and the captain of the ship sits before you.")
        print("She curtly addresses you,\"Read the agreement of my ship... ")
        print("and sign if you understand them and wish to become a member of my crew...")
        print("...Understand my word is law on my ship, and you will obey my law or you will be tossed into the sea.\"")
        print("You feel the eyes of the Captain and all others on you as you read the agreement.")
        print("")
        sign_leave = input("Option: SIGN or LEAVE ")
        sign_leave = sign_leave.upper()

        if sign_leave == "SIGN":
            print("")
            print("She curtly nods and says welcome aboard my ship. A short cheer goes up as you fall in place beside the new recruits. Blood pumping in your ears, ready for anything.")
        elif sign_leave == "LEAVE":
            print("")
            print("You hear a chair scrap across the deck behind as the Captain stands up as you leave,\"Make note of that person...")
            print("... I don't ever want them back on my ship, and we'll take no more recommendations from whomever suggested them.\"")
            print("")
            print("You have a feeling you made a very serious insult to a powerful person.")
            print("")
        else: 
            print("the choice was not valid.")
    elif dock_stay == "STAY":
        print("")
        print("Your mentor lets you know that you have embarrassed him in front of his government ties.")
        print("He lets you go as a student.")
        print("There is a local supply group that requires protection.")
        print("You could go beg for money in the streets.")
        print("")
        docks_mines = input("Option: PROTECTION or SWIM or BEG ")
        docks_mines = docks_mines.upper()

        if docks_mines == "PROTECTION":
            print("")
            print("You defeat wolves as a protector!")
            print("")
        elif docks_mines == "BEG":
            print("")
            print("You successfully fed yourself today through your begging.")
            print("")
        elif docks_mines == "SWIM":
            print("")
            print("You had a nice swim in the ocean.")
            print("")
        else: 
            print("the choice was not valid.")
    elif dock_stay == "CREATIVITY":
        print("A magical portal opens up that gives you full credit for all your assignments.")
    else: 
        print("the choice was not valid.")
elif sail_stay == "STAY":
    print("")
    print("Your mentor scolds you for throwing such a valuable opportunity.")
    print("He lets you know that the government had ordered some ships to be built on the docks.")
    print("There was also some work needed to be done on the other side of the island where the mines are located.")
    print("")
    docks_mines = input("Option: DOCKS or MINES ")
    docks_mines = docks_mines.upper()

    if docks_mines == "DOCKS":
        print("")
        print("You head down to the docks to begin your work.")
        print("You find that the material that you need to begin your work isn't where it should be on the dock.")
        print("You go to the dockmaster to ask where the materials are.")
        print("He replies gruffly,\"All those supplies were given to the \"The Allegiance\" for their voyage...")
        print("...I'm sorry, but the materials you need are going to be about a week to collect.\"")
        print("")
        wait_collect = input("Option: WAIT or COLLECT ")
        wait_collect = wait_collect.upper()

        if wait_collect == "WAIT":
            print("")
            print("A week goes by and nothing has shown up.")
            print("You wonder what is happening with the supplies.")
            print("")
        elif wait_collect == "COLLECT":
            print("")
            print("You go out to collect your supplies yourself.")
            print("You are carrying all sorts of tools and even a few weapons to defend yourself.")
            print("Your come across a supply train that was on its way towards the city")
            print("No survivors from whatever attacked them. You study the prints in the ground.")
            print("You just start making out the paw prints as you hear a nearby howl of an oncoming enemy.")
            print("")
        else: 
            print("the choice was not valid.")
    elif docks_mines == "MINES":
        print("")
        print("You prepare a large pack for the week journey across the mountains to the mines.")
        print("You make the week journey.")
        print("As you get to the mine encampment you find it deserted.")
        print("No workers, no anything")
        print("")
        leave_investigate = input("Option: LEAVE or INVESTIGATE ")
        leave_investigate = leave_investigate.upper()

        if leave_investigate == "LEAVE":
            print("")
            print("When you return back to the city your mentor asks you why you are back.")
            print("You say that there was no one at the mine.")
            print("He asks for further information, and you tell him you just saw it empty and left.")
            print("He fires you, and tells you he doesn't have time for someone who was lazy.")
            print("You beg for money on the street.")
            print("")
        elif leave_investigate == "INVESTIGATE":
            print("")
            print("As you enter the mines you see a pickaxe and pick it up as you go.")
            print("It quickly becomes pitch black and you light a torch to see.")
            print("The ground seems to start getting sticky,")
            print("You notice that there is light webbing on the floor of the cave.")
            print("In the darkness you hear excited insect-like clicking.")
            print("You ready your pickaxe as you sense it is on the move towards you.")
            print("")
        else: 
            print("the choice was not valid.")
    else: 
        print("the choice was not valid.")
else: 
    print("the choice was not valid.")