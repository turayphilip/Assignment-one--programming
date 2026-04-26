try:
    score1 = float(input("Enter score 1: "))
    score2 = float(input("Enter score 2: "))
    score3 = float(input("Enter score 3: "))
    
    # 1. calculate the average of 3 scores
    average = (score1 + score2 + score3) / 3
    
    # 2. determine grade using if/elif/else
    if average >= 90:
        grade = "A"
    elif average >= 80:
        grade = "B"
    elif average >= 70:
        grade = "C"
    elif average >= 60:
        grade = "D"
    else:
        grade = "F"
    
    # 3. Display results
    print(f"Test Scores: {score1}, {score2}, {score3}")
    print(f"Average Score: {average:.2f}")
    print(f"Letter Grade: {grade}")

except ValueError:
    print("Error: Please enter valid numbers only")
