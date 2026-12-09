# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 5: Hero Builder Toolkit
# Student Name: Alan Reyes
# Date: 10/04/2026
# Description:
# A menu-driven RPG toolkit: create a hero, roll for damage,
# and level up. No recursion anywhere in this program.
# Uses: functions, parameters, default parameters, return values
# =========================================================
import random

def create_hero(name, role="Warrior"):
    return name + " the " + role + " has entered the realm!"


def roll_damage(weapon, bonus=0):
    base_damage = random.randint(1, 10)
    total_damage = base_damage + bonus

    return weapon + " deals " + str(base_damage) + " + " + str(bonus) + " bonus = " + str(total_damage) + " damage!"
 

def level_up(current_level, xp_earned=50):
    xp_needed = current_level * 100

    # The player levels up only when their XP is enough for their current level.
    if xp_earned >= xp_needed:
        return current_level + 1
    else:
        return current_level


playing = True

while playing:
    print()
    print("1) Create a Hero")
    print("2) Roll for Damage")
    print("3) Level Up")
    print("Q) Quit")

    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Enter hero name: ")

        use_default = input("Use default role (Warrior)? (Y/N): ")

        if use_default.upper() == "Y":
            result = create_hero(name)
        else:
            role = input("Enter role: ")
            result = create_hero(name, role)

        print(result)

    elif choice == "2":
        weapon = input("Enter weapon: ")

        use_default = input("Use default bonus (0)? (Y/N): ")

        if use_default.upper() == "Y":
            result = roll_damage(weapon)
        else:
            bonus = int(input("Enter bonus: "))
            result = roll_damage(weapon, bonus)

        print(result)

    elif choice == "3":
        current_level = int(input("Enter current level: "))

        use_default = input("Use default XP gain (50)? (Y/N): ")

        if use_default.upper() == "Y":
            new_level = level_up(current_level)
        else:
            xp_earned = int(input("Enter XP earned: "))
            new_level = level_up(current_level, xp_earned)

        if new_level > current_level:
            print("Level up! You are now level " + str(new_level) + ".")
        else:
            print("Not enough XP to level up. Still level " + str(new_level) + ".")

    elif choice.upper() == "Q":
        playing = False
        print("Farewell, adventurer!")

    else:
        print("Invalid choice. Please try again.")