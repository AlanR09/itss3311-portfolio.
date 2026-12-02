 
# =========================================================
# ITSS 3311 - Assignment 6: Hero Builder Part 2
# Student Name: Alan
# Date: 10/12/2026
# File: hero_builder_part2.py
#
# Description:
# Extends A5's Hero Builder with regex-validated input and
# file-based save/load for a single hero.
# Uses: regex (re), file I/O (open), functions from A5
# ======================================================



import random
import re


def create_hero(name, role="Warrior"):
    return name + " the " + role


def roll_damage(weapon, bonus=0):
    base_damage = random.randint(1, 10)
    total_damage = base_damage + bonus

    return weapon + " deals " + str(base_damage) + " + " + str(bonus) + " bonus = " + str(total_damage) + " damage!"


def level_up(current_level, xp_earned=50):
    xp_needed = current_level * 100

    if xp_earned >= xp_needed:
        return current_level + 1
    else:
        return current_level


def validate_name(name):
    # fullmatch() requires every character to be a letter or a space.
    return re.fullmatch(r"[A-Za-z ]+", name) is not None


def validate_hero_id(hero_id):
    return re.fullmatch(r"[A-Za-z]{3}[0-9]{3}", hero_id) is not None


def validate_email(email):
    return re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", email) is not None


filename = "saved_hero.txt"

try:
    with open(filename, "r") as file:
        saved_data = file.readlines()

    saved_name = saved_data[0].strip()
    saved_role = saved_data[1].strip()
    saved_id = saved_data[2].strip()
    saved_email = saved_data[3].strip()

    answer = input("Saved hero found. Load " + saved_name + "? (Y/N): ")

    if answer.upper() == "Y":
        print("Welcome back, " + saved_name + " the " + saved_role
              + "! (ID: " + saved_id + ", Email: " + saved_email + ")")

    else:
        saved_data = None

except FileNotFoundError:
    print("No saved hero found. Let's create one!")
    saved_data = None


if saved_data is None or answer.upper() != "Y":
    name = input("Enter hero name: ")

    while not validate_name(name):
        print("Invalid name -- letters and spaces only. Try again.")
        name = input("Enter hero name: ")

    hero_id = input("Enter hero ID (3 letters + 3 digits, e.g. ZAR123): ")

    while not validate_hero_id(hero_id):
        print("Invalid hero ID -- enter 3 letters followed by 3 digits.")
        hero_id = input("Enter hero ID (3 letters + 3 digits, e.g. ZAR123): ")

    email = input("Enter guild email: ")

    while not validate_email(email):
        print("Invalid email -- enter a valid email address.")
        email = input("Enter guild email: ")

    use_default = input("Use default role (Warrior)? (Y/N): ")

    if use_default.upper() == "Y":
        role = "Warrior"
        hero_description = create_hero(name)
    else:
        role = input("Enter role: ")
        hero_description = create_hero(name, role)

    
    with open(filename, "w") as file:
        file.write(name + "\n")
        file.write(role + "\n")
        file.write(hero_id + "\n")
        file.write(email + "\n")

    print(hero_description + " has entered the realm!")
    print("Hero saved!")