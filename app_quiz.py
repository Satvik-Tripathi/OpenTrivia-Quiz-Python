"""
OpenTrivia API Quiz Game

This is a console-based quiz game that fetches 10 quiz questions.

It shows:
- How to get data from an API (using 'requests')
- How to use loops and lists
- How to get user input
- How to keep score
"""

import requests
import random 

# --- 1. Get the Data from the API ---

# This is the API URL.
api_url = "https://opentdb.com/api.php?amount=10&category=9&difficulty=medium&type=multiple"

print("Contacting OpenTrivia Database...")
print("Loading questions...\n")

# A 1st-sem student might use a very broad 'try...except'
# just to make sure the program doesn't crash if the internet is off.
try:
    response = requests.get(api_url)
    data = response.json()
    question_list = data['results']
except:
    print("!! ERROR: Could not get questions from the internet.")
    print("Please check your internet connection and try again.")
    exit() # Stop the program if we can't get questions

# --- 2. Initialize Game Variables ---
score = 0
question_number = 1

# --- 3. The Main Game Loop ---

# Loop through each question in the list we got from the API
for question_data in question_list:
    
    # --- 4. Get the data for *this* question ---
    
    # Get the text from the dictionary
    question = question_data['question']
    correct_answer = question_data['correct_answer']
    incorrect_answers = question_data['incorrect_answers']
        
    print("\n" + "="*40) # Prints a separator
    print(f"Question {question_number} of 10:")
    print(question)
    print("="*40)

    # --- 5. Combine, Shuffle, and Print Answers ---
    
    # 1. Create a list that holds all 4 answers
    all_answers = incorrect_answers + [correct_answer]
    
    # 2. Shuffle the list
    random.shuffle(all_answers)

    # 3. Assign them to letters (this dictionary is a good approach!)
    options = {
        'A': all_answers[0],
        'B': all_answers[1],
        'C': all_answers[2],
        'D': all_answers[3]
    }

    # 4. Print the options for the user
    for letter, answer in options.items():
        print(f"   {letter}. {answer}")
    
    # --- 6. Get and Check the User's Answer ---
        
    user_guess = "" # Create an empty variable to hold the guess
    
    # Keep looping *until* the user gives a valid letter
    while user_guess not in ['A', 'B', 'C', 'D']:
        user_guess = input("\nEnter your choice (A, B, C, or D): ").upper()
        
        if user_guess not in ['A', 'B', 'C', 'D']:
            print("That's not a valid option! Please type A, B, C, or D.")

    # --- 7. Check if the guess is correct ---
    
    # Now we know 'user_guess' is 'A', 'B', 'C', or 'D'
    # Get the full answer text (e.g., "Paris") that matches the letter
    chosen_answer_text = options[user_guess]

    # Check if the text matches the correct answer
    if chosen_answer_text == correct_answer:
        print(f"\nCorrect! ✅ The answer was: {correct_answer}")
        score = score + 1 # Using 'score = score + 1' is common for beginners
    else:
        print(f"\nNope! ❌ The correct answer was: {correct_answer}")
        
    # Increment the question number
    question_number = question_number + 1


# --- 7. End of Game ---
print("\n" + "="*40)
print(f"🎉 Game Over! 🎉")
print(f"Your final score is: {score} out of 10")
print("="*40)