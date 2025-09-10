def Main():

    import random

    Enemies = ["Piranha Plant" , "Stack of Goombas", "Trio of Koopas", "Bob-Ombs"]
    Koopas = ["Jim", "Jake", "Jeff"]
    Success = "You successfully escaped"
    
    Direction = input("Enter a Warp Pipe ( Red (R), Blue (B), Green(G), Yellow(Y) ): ").upper()

    # RED PIPE ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    if Direction == "R":
        print("You entered the Red Pipe.")
        Movement = input("There was a ",Enemies[0],"you must select an option, (Jump (J), Wait (W)): ").upper()
        if Movement == "J":  
            print("You Jumped and got bitten by a venus guy trap!")
        elif Movement == "W":
            print("You waited for the Piranha plant to move, then acted accordingly.")
            print(Success)
            exit()
        else:
            print("Invalid Input")

    # BLUE PIPE ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    elif Direction == "B":
        print("You entered the Blue Pipe.")
        Movement = input("There was a ",Enemies[1]," You must select an option, (Jump (J), Run (R)): ").upper()
        if Movement == "J":
            for i in range(5):
                print("You Jumped on Goomba #" + str(i + 1))
            print("All the Goombas are defeated,")
            print(Success)
            exit()
        elif Movement == "R":
            print("You ran away safely!")
            print(Success)
            exit()
        else:
            print("Invalid Input")

    # GREEN PIPE ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    elif Direction == "G":
        print("You entered the Green Pipe.")
        Movement = input("You ran into a ",Enemies[2],", you must select an option, (Jump Once (1), Jump Twice (2)): ").upper()
        
        if Movement == "1":
            print("You jump once on the oversized Turtle", Koopas[0], "His shell went flying knocking out", Koopas[1], "and", Koopas[2], "and bouncing off the wall!\nAnd back into you!")
        elif Movement == "2":
            print("You jump once on the oversized Turtle", Koopas[0], "His shell went flying knocking out", Koopas[2], "and", Koopas[1], "and bouncing off the wall! \nYou jump again dodging the speed shell!")
            print(Success)
            exit()
        else:
            print("Invalid Input")
        
    # YELLOW PIPE ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    elif Direction == "Y":
        print("You entered the Yellow Pipe.")    
        print("There's", Enemies[3], "all around you, all you can do is take a gamble. (Safe = 5 or Higher)")
        Num = random.randint(1, 10)
        print("You Rolled: ", Num)
        if Num <= 4:
            print("You got blown up into ashes")
        else:
            print("You got Luck! The Bob-Ombs blew up but nothing happened, they were duds.")
            print(Success)
            exit()

    else:
        print("Invalid Input.")

    print("Game Over")

Main()
