import ast
import datetime as dt
import operator
import random
import re


BOT_NAME = "Dost AI"

GREETINGS = [
    "Hello! Main Dost AI hoon. Aap kaise hain?",
    "Namaste! Aaj main aapki kya help kar sakta hoon?",
    "Hi! Aapse baat karke accha laga.",
]

JOKES = [
    "Programmer ne chai kyun nahi pi? Kyunki usme Java nahi thi!",
    "Computer doctor ke paas kyun gaya? Kyunki usme virus tha!",
    "Python ko chashma kyun nahi chahiye? Kyunki woh clearly code dekhta hai!",
]

SAFE_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def calculate(expression):
    """Safely calculate a basic arithmetic expression."""
    if len(expression) > 100:
        raise ValueError("Expression bahut lamba hai.")

    def evaluate(node):
        if isinstance(node, ast.Expression):
            return evaluate(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in SAFE_OPERATORS:
            left = evaluate(node.left)
            right = evaluate(node.right)
            return SAFE_OPERATORS[type(node.op)](left, right)
        if isinstance(node, ast.UnaryOp) and type(node.op) in SAFE_OPERATORS:
            return SAFE_OPERATORS[type(node.op)](evaluate(node.operand))
        raise ValueError("Sirf basic maths expressions allowed hain.")

    parsed = ast.parse(expression, mode="eval")
    return evaluate(parsed)


def get_response(message, user_name=None):
    text = message.strip().lower()

    if not text:
        return "Kuch likhiye, main sun raha hoon.", user_name

    if re.search(r"\b(bye|exit|quit|alvida)\b", text):
        return "Bye! Phir milenge. Apna khayal rakhna.", user_name

    if "mera naam kya" in text or "what is my name" in text:
        if user_name:
            return f"Aapka naam {user_name} hai.", user_name
        return "Aapne abhi apna naam nahi bataya.", user_name

    name_match = re.search(
        r"(?:mera naam|my name is|mujhe)\s+([a-zA-Z]+)(?:\s+hai|\s+kehte hain)?",
        text,
    )
    if name_match:
        user_name = name_match.group(1).title()
        return f"Aapse milkar khushi hui, {user_name}!", user_name

    if re.search(r"\b(hello|hi|hey|namaste|hii)\b", text):
        greeting = random.choice(GREETINGS)
        if user_name:
            greeting = f"Hello {user_name}! Aaj main aapki kya help kar sakta hoon?"
        return greeting, user_name

    if "tumhara naam" in text or "your name" in text:
        return f"Mera naam {BOT_NAME} hai.", user_name

    if re.search(r"\b(time|samay|waqt)\b", text):
        now = dt.datetime.now().strftime("%I:%M %p")
        return f"Abhi time {now} hai.", user_name

    if re.search(r"\b(date|tarikh|tareekh|din)\b", text):
        today = dt.datetime.now().strftime("%d %B %Y")
        return f"Aaj ki date {today} hai.", user_name

    if "joke" in text or "mazaak" in text or "mazak" in text:
        return random.choice(JOKES), user_name

    if "kaise ho" in text or "how are you" in text:
        return "Main badhiya hoon! Aap bataiye?", user_name

    if "help" in text or "madad" in text or "kya kar sakte" in text:
        return (
            "Main greeting ka jawab de sakta hoon, aapka naam yaad rakh sakta hoon, "
            "time/date bata sakta hoon, joke suna sakta hoon aur basic maths kar sakta hoon.",
            user_name,
        )

    math_match = re.search(r"(?:calculate|solve|hisaab|math)\s*[:\-]?\s*(.+)", text)
    expression = math_match.group(1) if math_match else text
    if re.fullmatch(r"[\d\s+\-*/%.()]+", expression):
        try:
            answer = calculate(expression)
            return f"Jawab: {answer}", user_name
        except (ValueError, SyntaxError, ZeroDivisionError, OverflowError):
            return "Is maths expression ko solve nahi kar paaya.", user_name

    return (
        "Maaf kijiye, main abhi ye samajh nahi paaya. 'help' likhkar meri abilities dekhiye.",
        user_name,
    )


def main():
    print("=" * 50)
    print(f"{BOT_NAME}: Namaste! Main ek free offline chatbot hoon.")
    print("Baat band karne ke liye 'bye' likhiye.")
    print("=" * 50)

    user_name = None
    while True:
        try:
            message = input("Aap: ")
        except (EOFError, KeyboardInterrupt):
            print(f"\n{BOT_NAME}: Bye! Phir milenge.")
            break

        response, user_name = get_response(message, user_name)
        print(f"{BOT_NAME}: {response}")

        if re.search(r"\b(bye|exit|quit|alvida)\b", message.lower()):
            break


if __name__ == "__main__":
    main()
