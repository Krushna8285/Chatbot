import random
import datetime
import re
import ast
import operator as op

responses = {
    "hello": "Hi, welcome! How can I help you?",
    "hi": "Hello! Good to see you.",
    "how are you": "I am doing great! Thank you for asking.",
    "who are you": "I am your smart AI chatbot.",
    "motive me": "Keep going! Every bug you fix makes you a better programmer.",
    "happy": "Great to hear that! Stay happy always.",
    "funcation kya hote he": "Function ek reusable block of code hota hai. Chapter 7 me detail me diya hai.",
    "python": "Python ek simple, powerful programming language hai.",
    "kaise ho": "Main bilkul theek hoon! Aap batao?",
    "kya kar rahe ho": "Main aapke message ka wait kar raha hoon.",
    "good morning": "Good Morning! Have a wonderful day!",
    "good night": "Good Night! Take care and sleep well.",
    "joke": "Why don’t programmers like nature? — Too many bugs! 😄",
    "study tips": "Daily thoda-thoda padhai karo, revision zaroor karo.",
    "motivation": "Failure is not the opposite of success, it's part of success!",
    "thanks": "You’re welcome!",
    "thank you": "You're welcome! Anytime :)",
    "help": "Yes! Ask me anything, I’ll try my best.",
    "programming help": "Sure! Ask your coding question.",
    "name": "Mera naam You Chatbot hai — aapka digital dost!"
}

# safe calculator operators
_allowed_operators = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv,
    ast.Pow: op.pow,
}

def safe_eval(expr):
    def _eval(node):
        if isinstance(node, ast.Num):
            return node.n
        if isinstance(node, ast.BinOp):
            return _allowed_operators[type(node.op)](_eval(node.left), _eval(node.right))
        raise ValueError
    return _eval(ast.parse(expr, mode='eval').body)

def get_response(text):
    lower = text.lower()

    # simple calculator mode
    if "calculate" in lower or "+" in lower or "-" in lower or "*" in lower:
        try:
            expr = re.sub(r"[^0-9\+\-\*/\.\(\)]", "", lower)
            return f"{expr} = {safe_eval(expr)}"
        except:
            pass

    # matching from dictionary
    for key in responses:
        if key in lower:
            return responses[key]

    # fallback
    return "I am still learning, please try something else."
