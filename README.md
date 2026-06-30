# Simple Rule-Based Chatbot

A beginner-friendly Python chatbot that responds to common greetings and questions using predefined rules. Built as part of the CodeAlpha Python internship program.

---

## Project Overview

This chatbot runs entirely in the Python console and uses simple `if-elif` logic to match what the user types and return a relevant response. There are no APIs, no machine learning, and no external libraries involved — just clean, readable Python.

---

## Features

- Greets the user with a welcome message on startup
- Recognizes common inputs like greetings, questions, and farewells
- Handles uppercase and lowercase input the same way
- Strips extra spaces from user input
- Responds politely to any unrecognized input
- Keeps the conversation going until the user types `bye`

---

## Technologies Used

- **Language:** Python 3.x
- **Libraries:** None (standard library only)
- **Interface:** Console / Terminal

---

## Python Concepts Used

- `if-elif-else` statements
- Functions
- `while` loops
- `input()` and `print()` for I/O
- String methods (`.strip()`, `.lower()`)
- `__name__ == "__main__"` guard

---

## Folder Structure

```
chatbot/
│── main.py           # Main chatbot script
│── README.md         # Project documentation
│── requirements.txt  # No external dependencies
```

---

## How to Run

1. Make sure Python 3 is installed on your system.
2. Open a terminal and navigate to the project folder:

```bash
cd path/to/chatbot
```

3. Run the chatbot:

```bash
python main.py
```

No installation or setup needed.

---

## Sample Output

```
----------------------------------------
       Simple Rule-Based Chatbot
----------------------------------------

Bot:
  Hello! I'm your chatbot.
  Type 'bye' anytime to exit.

----------------------------------------
You:
  hello

Bot:
  Hi! Nice to meet you.

----------------------------------------
You:
  how are you

Bot:
  I'm doing well, thanks for asking!

----------------------------------------
You:
  what is your name

Bot:
  I'm a simple Python chatbot.

----------------------------------------
You:
  bye

Bot:
  Goodbye! Have a great day!
```

---

## Learning Outcomes

By building this project, you will learn how to:

- Organise Python code into reusable functions
- Use `while` loops to keep a program running
- Handle user input safely using string methods
- Apply `if-elif` logic to drive program behaviour
- Structure a small Python project with proper files and documentation
