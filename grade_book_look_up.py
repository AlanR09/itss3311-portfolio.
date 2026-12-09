#==================================================================
#ITSS 3311 - Assignment 4: Student Grade Book Lookup
# Student Name:Alan Reyes 
# Date: 09/19/2026
# Description: Looks up a student in a grade book dictionary. If found,reports stats. If not found, offers to add the student and their scores. 
# uses: dictionaries, lists, sum(), len(), max(), sorted()
#===================================================================
grade_book = {"Maria": [88, 92, 79], "John": [75, 84, 91], "Sarah": [95, 87, 90], "Ammar": [55,76,89,98], "Lily": [100, 95, 98], "David": [65, 70, 72], "Emily": [85, 90, 88], "Michael": [78, 82, 80], "Sophia": [92, 94, 96], "Daniel": [60, 65, 70]}
name = input("Enter a student's name: ")#this just asks the user to enter a students name 
if name in grade_book:
    scores = grade_book[name]#this will get the scores for the student that was entered by the user
    average = sum(scores) / len(scores)#this just calculates the average score of the student
    highest = max(scores)
    minimum = min(scores)
    above_average = 0
    for score in scores:
        if score > average:
            above_average += 1
    sorted_scores = sorted(scores, reverse=True)#this will sort the scores from highest to lowest
    print()
    print(name + ":", scores)#this will print the students name and their scores
    print("Average:", round(average, 2))
    print("Highest:", highest)
    print("Minimum:", minimum)
    print("Scores above average:", above_average)
    print("Sorted (highest to lowest):", sorted_scores)
else:#this line of code will run if the student is not found in the grade book
    print(name + " is not in the grade book, check your spelling.")  
    answer = input("Would you like to add " + name + "? Enter Y or N: ")#this will ask the user if they want to add the student to the grade book
    if answer.upper() == "Y":
        raw_scores = input("Enter " + name + "'s scores, separated by commas: ")#this asks the user to enter the students name
        pieces = raw_scores.split(",")#this will split the scores that were entered by the user into a list
        scores = []
        for piece in pieces:
            scores.append(int(piece.strip()))#this will convert the scores that were entered by the user into integers and add them to a list
        grade_book[name] = scores
        print(name + " added!")
        average = sum(scores) / len(scores)
        highest = max(scores)
        minimum = min(scores)
        above_average = 0
        for score in scores:
            if score > average:
                above_average += 1
        sorted_scores = sorted(scores, reverse=True)
        print()
        print(name + ":", scores)
        print("Average:", round(average, 2))
        print("Highest:", highest)
        print("Minimum:", minimum)
        print("Scores above average:", above_average)
        print("Sorted (highest to lowest):", sorted_scores)
    else:
        print("No student was added.")