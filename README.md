# Free Python Chatbot

Yeh ek simple rule-based offline chatbot hai. Iske liye API key, internet ya kisi
extra Python package ki zaroorat nahi hai.

## Demo

```text
==================================================
Dost AI: Namaste! Main ek free offline chatbot hoon.
Baat band karne ke liye 'bye' likhiye.
==================================================
Aap: hello
Dost AI: Namaste! Aaj main aapki kya help kar sakta hoon?
Aap: mera naam Vishapal hai
Dost AI: Aapse milkar khushi hui, Vishapal!
Aap: calculate 25 * 4
Dost AI: Jawab: 100
```

## Features

- Hindi/Hinglish mein basic conversation
- User ka naam yaad rakhta hai
- Current time aur date batata hai
- Basic maths calculations karta hai
- Jokes sunata hai
- Puri tarah free aur offline chalta hai

## VS Code Mein Kaise Chalayein

1. Python 3 install karein: <https://www.python.org/downloads/>
2. Is project folder ko VS Code mein open karein.
3. VS Code terminal kholein.
4. Yeh command chalayein:

```bash
python chatbot.py
```

Windows par agar `python` kaam na kare, toh yeh try karein:

```bash
py chatbot.py
```

Chat band karne ke liye `bye` likhein.

## Tests Chalayein

```bash
python -m unittest -v
```

## Project Structure

```text
free-python-chatbot/
|-- chatbot.py          # Main chatbot
|-- test_chatbot.py     # Automated tests
|-- requirements.txt    # Dependency information
|-- .gitignore
`-- README.md
```

## Future Improvements

- Desktop graphical interface add karna
- Voice input aur output support
- Aur zyada questions aur responses add karna
- Conversation history save karna
- Weather aur news jaise useful commands add karna

## Note

Yeh machine-learning AI nahi hai. Yeh rules ke basis par jawab deta hai, isliye
beginners ke GitHub project aur Python practice ke liye accha hai.
