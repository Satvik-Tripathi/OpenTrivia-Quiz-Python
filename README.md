# OpenTrivia API Quiz Game (1st-Sem Project)

This is a console-based quiz game that fetches 10 live multiple-choice trivia questions from the OpenTrivia Database (OTDB) API.

This project was built during my first semester as a CSE student to practice and demonstrate foundational Python concepts, including API consumption, data structures, and user input validation.

## Key Concepts Demonstrated

* **Consuming a REST API:** Uses the `requests` library to connect to the OpenTrivia API and the `json` library to parse the response.
* **Data Structures:** Loops through a list of dictionaries (`data['results']`) and uses a new dictionary (`options`) to map shuffled answers to letters (A, B, C, D).
* **Input Validation:** Uses a `while` loop to ensure the user's choice is one of the valid options before proceeding.
* **Basic Error Handling:** Implements a `try...except` block to gracefully handle network errors if the API cannot be reached.

## Future Improvements (What I'd Do Next)

As a learning project, I've identified a few key areas for improvement:

1.  **Data Cleaning:** The API returns HTML entities (e.g., `&quot;` for `"`). My next step is to learn and implement the `html` library to `unescape()` this data before printing it.
2.  **More Specific Error Handling:** The current `try...except` block is very broad. I plan to refactor this to catch *specific* exceptions, like `requests.exceptions.RequestException`.

## How to Run

1.  Ensure you have Python and the `requests` library installed (`pip install requests`).
2.  Download the `.py` file.
3.  Run from your terminal: `python your_filename.py`
