# Siddharth Venkataraman
# November 4, 2026
# ITSS 3311 Assignment 7 - Hero Builder Part 3
# Demonstrates defensive programming through exception handling
# Debug note: Caught negative inputs in get_rounds() passing through during manual terminal testing, fixed by adding `if val < 0: raise ValueError` to trigger the except block.
# AI help: Used for syntax errors on try/except/finally handling and also to format assertions to check for expected exceptions

import random


def roll_damage(weapon, bonus):
    assert bonus >= 0, "Bonus can't be negative"
    base_damage = random.randint(1, 10)
    total_damage = base_damage + bonus
    return base_damage, total_damage


def level_up(current_level, xp):
    levels_gained = xp // 100
    return current_level + levels_gained


def get_level():
    while True:
        try:
            val = int(input("Enter hero level (1-20): "))
            if val < 1 or val > 20:
                raise ValueError("Out of range")
            return val
        except ValueError:
            print("Invalid level. Enter a whole number from 1 to 20.")


def get_rounds():
    while True:
        try:
            val = int(input("Rounds fought (0 if the hero fled): "))
            if val < 0:
                raise ValueError("Negative rounds")
            return val
        except ValueError:
            print("Invalid rounds. Enter a whole number, 0 or more.")


def average_damage(total, rounds):
    assert total >= 0, "Total damage can't be negative"
    try:
        return total / rounds
    except ZeroDivisionError:
        return 0.0


def load_hero(filename="hero.txt"):
    try:
        f = open(filename, "r")
        line = f.readline().strip()
        f.close()
        parts = line.split(",")
        if len(parts) != 4:
            raise ValueError("Corrupt hero data format")
    except FileNotFoundError:
        print("No saved hero found. Using a guest hero.")
        return None
    except ValueError:
        print("Save file is damaged. Using a guest hero.")
        return None
    else:
        return {"name": parts[0], "role": parts[1]}
    finally:
        print("Guild records check complete.")


def run_battle(weapon, bonus, rounds):
    total_damage = 0
    for r in range(1, rounds + 1):
        base, total = roll_damage(weapon, bonus)
        total_damage += total
        print(f"Round {r}: {weapon} deals {base} + {bonus} bonus = {total} damage!")
    return total_damage


def print_report(hero, level, rounds, total_damage, avg_damage, new_level):
    print("\n===== BATTLE REPORT =====")
    print(f"Hero: {hero['name']} the {hero['role']}")
    print(f"Level: {level}")
    print(f"Rounds fought: {rounds}")
    print(f"Total damage: {total_damage}")
    print(f"Average damage per round: {avg_damage}")
    if new_level > level:
        print(f"LEVEL UP! {hero['name']} is now level {new_level}!")
    print("=========================")


def test_zero_rounds():
    result = average_damage(10, 0)
    assert result == 0 or result == 0.0, "Zero rounds should return 0"


def test_negative_total_damage():
    caught = False
    try:
        average_damage(-5, 2)
    except AssertionError:
        caught = True
    assert caught, "Should raise AssertionError on negative total"


def test_level_up_boundary():
    assert level_up(1, 99) == 1
    assert level_up(1, 100) == 2
    assert level_up(2, 200) == 4


def run_tests():
    test_zero_rounds()
    test_negative_total_damage()
    test_level_up_boundary()
    print("All tests passed!\n")


def main():
    run_tests()
    print("Welcome to Hero Builder Part 3: Battle Report!")

    hero = load_hero("hero.txt")
    if hero is None:
        hero = {"name": "Guest", "role": "Warrior"}

    level = get_level()
    rounds = get_rounds()

    weapon = "Sword"
    bonus = level // 5

    total_damage = run_battle(weapon, bonus, rounds)
    avg_damage = average_damage(total_damage, rounds)

    xp_earned = total_damage * 10
    new_level = level_up(level, xp_earned)

    print_report(hero, level, rounds, total_damage, avg_damage, new_level)


if __name__ == "__main__":
    main()
