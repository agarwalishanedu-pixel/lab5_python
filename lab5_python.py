"""
Program Name: Lab 5
My name: Ishan Agarwal
Purpose: Expanding my understanding of loops and if-statements.
Starter Code: None
Date: 02/15/2026
"""

# Basic game setup
max_sticks_pickup = 4
min_sticks_pickup = 1
total_sticks = 13
current_player = "Player 1"

# Game Description and Introduction
print("Welcome to Pick Up Sticks.")
print("")
print("Each player takes turns picking up from 1 to 4 sticks, from a pile of 13 sticks. " \
"Whoever picks up the last stick wins.")
print("")

while total_sticks>0:

    print(f"There are {total_sticks} stick(s) left.")
    print(current_player)
    sticks_pick = int(input(" - How many sticks will you take? "))
    
    # When initial input is invalid, the user will be prompted again until they give a valid input.
    while sticks_pick > max_sticks_pickup or sticks_pick < min_sticks_pickup or sticks_pick >total_sticks:
        print(f"You can't take {sticks_pick} sticks.")
        
        # Challenge of giving more specific feedback 
        if sticks_pick > total_sticks:
            print("You have picked more than sticks available.")
        elif sticks_pick > max_sticks_pickup:
            print("You have picked more than the max number allowed.")
        elif sticks_pick < min_sticks_pickup:
            print("You have picked less than the min number required.")

        sticks_pick = int(input(" - How many sticks will you take? "))

    # Subtracting from total
    total_sticks = total_sticks - sticks_pick

    # Check to see if sticks are left and winner
    if total_sticks == 0:
        print(f"{current_player} wins!")

    # Swap Players if no one has won yet
    if current_player == "Player 1":
        current_player = "Player 2"
    else:
        current_player = "Player 1"

    print("")
