# ---------------------------------------------------------
# Project: Simple Grade Calculator
# Description: A basic Python script that takes user input 
#              and calculates a grade based on marks.
# ---------------------------------------------------------

# Ask the user to enter their exam score
# We use int() to convert the input into a number
score = int(input("Enter your marks (0-100): "))

# Determine the grade using conditional statements
if score >= 90:
    result = "A+"
    feedback = "Excellent performance!"
elif score >= 80:
    result = "A"
    feedback = "Great job!"
elif score >= 70:
    result = "B"
    feedback = "Good effort, keep it up."
elif score >= 60:
    result = "C"
    feedback = "You passed, but can do better."
else:
    result = "F"
    feedback = "Better luck next time. Don't give up!"

# Display the final results to the user
print("\n--- Final Report ---")
print(f"Grade: {result}")
print(f"Feedback: {feedback}")
print("--------------------")
