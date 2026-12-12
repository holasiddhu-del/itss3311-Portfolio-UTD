# ==================================
# A4 Student Gradebook
# Siddharth Venkataraman
# 9/21/26
# A gradebook program that looks at existing students and allows addinga new student, max score, their average, score count, copy of their grades

# 1 - Setting up gradebook
grade_book = {
    "Steve": [88, 92, 79],
    "Chris": [95, 84, 91],
    "Rohan": [78, 85, 88]
}

# 2 - Student name Prompt
name = input("Enter a student's name:")

# 3 - See if student exists or needs to be added
if name in grade_book:
    scores = grade_book[name]
else:
    print(f"{name} is not in the grade book.")
    choice = input(f"Would you like to add {name}? Enter Y or N: ")

    if choice.upper() == "Y":
        raw_scores = input(f"Enter {name}'s scores, seperated by commas:")
    # Split text at each comma and invert each string slice
    # into an integer so math functions can use them
        scores = []
        for piece in raw_scores.split(","):
            scores.append(int(piece.strip()))

        grade_book[name] = scores
        print(f"{name} added!")
    else:
        scores = None

# 4 - Display report if scores are availabe
if scores is not None:

    average_score = sum(scores) / len(scores)
    highest_score = max(scores)

    # Count how many scores are above the average
    above_average_count = 0
    for score in scores:
        if score > average_score:
            above_average_count += 1
    # Create new list (high to low)
    sorted_score = sorted(scores, reverse=True)

    # Print report with sample output
    print(f"{name}: {scores}")
    print(f"  Average: {average_score:.2f}")
    print(f"  Highest: {highest_score}")
    print(f"  Scores above average: {above_average_count}")
    print(f"  Sorted (highest to lowest): {sorted_score}")



