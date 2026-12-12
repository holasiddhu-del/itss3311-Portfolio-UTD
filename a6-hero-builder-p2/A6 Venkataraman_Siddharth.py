##################
# Siddharth Venkataraman
# ITSS A7 - Hero Builder Part
# A RPG Toolkit containing functions to create a hero, roll damage, and check for level ups using parameters and return values

import random
import re

def create_hero(name, role="Warrior"):
    return f"{name} the {role} has entered the world!"

def roll_damage(weapon, bonus=0):
    base_damage = random.randint(1, 10)
    total_damage = base_damage + bonus
    result_message = f"{weapon} deals {base_damage} + {bonus} bonus = {total_damage} damage!"
    return total_damage, result_message

def level_up(current_level, xp_earned=50):
    xp_needed = current_level * 100
    if xp_earned >= xp_needed:
        return current_level + 1
    return current_level

def main():
    playing = True
 # Role selection
    while playing:
        print("\n1) Create a Hero")
        print("2) Roll for Damage")
        print("3) Level Up")
        print("Q) Quit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            name = input("Enter hero name: ").strip()
            use_default = input("Use default role (Warrior)? (Y/N): ").strip().lower()

            if use_default == "y":
                hero_desc = create_hero(name)
            else:
                custom_role = input("Enter role: ").strip()
                hero_desc = create_hero(name, custom_role)

            print(hero_desc)

        elif choice == "2":
            weapon = input("Enter weapon:").strip()
            use_default = input("Use default bonus (0)? (Y/N): ").strip().lower()

            if use_default == "y":
                total, msg = roll_damage(weapon)

            else:
                custom_bonus = int(input("Enter bonus: ").strip())
                total, msg = roll_damage(weapon, custom_bonus)

            print(msg)

        elif choice == "3":
            current_level = int(input("Enter current level: ").strip())
            use_default = input("Use default XP gain (50)? (Y/N): ").strip().lower()

            if use_default == "y":
                new_level = level_up(current_level)
            else:
                custom_xp = int(input("Enter XP earned: ").strip())
                # Calls level_up overriding the default xp_earned
                new_level = level_up(current_level, custom_xp)

            if new_level > current_level:
                print(f"Congratulations! You leveled up to level {new_level}!")
            else:
                print(f"Not enough XP to level up. Still level {current_level}.")

        elif choice.upper() == "Q":
            print("Farewell, adventurer!")
            playing = False

        else:
            print("Invalid selection. Please choose 1, 2, 3, or Q.")


if __name__ == "__main__":
    main()
# Validate ID - 3 letters + 3 digits 
while True:
    hero_id = input("Enter hero ID (3 letters + 3 digits, e.g. ZAR123): ").strip()
    if re.fullmatch(r"[A-Za-z]{3}\d{3}", hero_id):
        break
    print("Invalid ID -- must be 3 letters followed by 3 digits. Try again.")

# standard email pattern
while True:
    hero_email = input("Enter guild email: ").strip()
    if re.fullmatch(r"[\w.-]+@[\w.-]+\.[A-Za-z]{2,}", hero_email):
        break
    print("Invalid email format. Try again.")

print(f"Input received: '{hero_name}'")
SAVE_FILE = "saved_hero.txt"

save_found = False
try:
    with open(SAVE_FILE, "r") as file:
        lines = [line.strip() for line in file.readlines()]
        if len(lines) >= 4:
            save_found = True
            saved_name, saved_role, saved_id, saved_email = lines[:4]
except FileNotFoundError:

    pass
# Save hero attributes to file
with open(SAVE_FILE, "w") as file:
    file.write(f"{hero_name}\n")   
    file.write(f"{hero_role}\n")
    file.write(f"{hero_id}\n")
    file.write(f"{hero_email}\n")
print("Hero saved")

if __name__ == "__main__":
    main()

print(f"Total damage: {total}")


