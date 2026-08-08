# Rule-Based AI ChatBot

A simple command-line chatbot built in Python. It uses a dictionary of pre-set questions and answers to respond to the user, and lets the user update their name or age during the conversation.

This project was completed as Project 1 for the AI Internship at Decode Labs.

## What it does

- Asks for the user's name and age when the program starts, using a single `info()` function
- Answers a fixed set of questions (like "hello", "my name?", "bye")
- Lets the user change their saved name or age mid-conversation by typing something with the word "change" in it
- Cleans up user input (lowercase, extra spaces removed) so the matching works even if punctuation or spacing is off
- Ends the conversation when the user types "quit"

## How to run it

1. Make sure Python is installed on your system
2. Save the script as `chatbot.py`
3. Open a terminal in that folder and run:
   ```
   python chatbot.py
   ```
4. Enter your name and age when asked
5. Type any of the supported questions to get a response, or type "quit" to exit

## Supported questions

- `hello`
- `my name?`
- `my age?`
- `i like you`
- `what are you doing?`
- `bye`
- `change my name` or `change my age` (updates your saved info)

## Tech used

- Python 3
- Built-in `input()` for interaction
- Dictionary-based response lookup (no AI model, purely rule-based matching)
- A single `info()` function with switches (`first`, `name`, `age`) to control whether it's collecting info for the first time or updating one specific value

## Notes

This is a rule-based system, not a machine learning model. It matches user input directly against a fixed dictionary of keys, so it only understands the exact phrases listed above (after cleaning). All name/age data is stored and updated directly inside the `Data` dictionary, so there's no risk of the saved info and the bot's answers going out of sync.
