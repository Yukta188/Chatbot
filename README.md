# DetectiveBot: The Case of the Missing Project File
A text-based Python chatbot that works as your detective partner. Search the lab, question suspects and name the culprit, who is chosen at random for each case.

## Objectives
Practise conversational flow, input handling and program control in Python.

## Key features
- Greetings, common questions, thanks and goodbyes
- Replayable mystery with a clue notebook
- Handles capitals, punctuation, blank and unsupported input

## Technologies
Python 3 (standard library only): variables, functions, dictionaries, lists, `if-elif-else`, `while` loop, `random`, `unittest`.

## Setup (Windows)
    python -m venv venv
    venv\Scripts\activate
    python chatbot.py

## Run tests
    python -m unittest -v

## Commands
`search desk|chair|door`, `ask riya|kabir|meera`, `notes`, `accuse <name>`, `new case`, `help`, `exit`

## Sample output
    You: hello
    Chatbot: Hello, Detective Rahul! Ready to investigate?

![Screenshot](screenshots/output.png)

## Repository
https://github.com/YOUR_USERNAME/Simple-Python-Chatbot
