#!/usr/bin/env python3
"""Estimate password strength locally. Nothing is stored or sent anywhere."""
import getpass
import math
import string


def score_password(password: str) -> dict:
    """Return a simple 0-4 score, entropy estimate, and improvement tips."""
    if not password:
        return {"score": 0, "label": "empty", "entropy_bits": 0, "tips": ["Enter a password."]}

    pools = 0
    if any(c.islower() for c in password):
        pools += 26
    if any(c.isupper() for c in password):
        pools += 26
    if any(c.isdigit() for c in password):
        pools += 10
    if any(c in string.punctuation for c in password):
        pools += len(string.punctuation)

    entropy = round(len(password) * math.log2(pools), 1) if pools else 0
    tips = []
    if len(password) < 12:
        tips.append("Use at least 12 characters; longer is better.")
    if pools < 62:
        tips.append("Mix lowercase, uppercase, numbers, and symbols.")
    if password.lower() in {"password", "123456", "qwerty", "letmein"}:
        tips.append("This is a commonly guessed password.")

    if entropy < 40 or tips and "commonly guessed" in tips[-1]:
        score, label = 1, "weak"
    elif entropy < 60:
        score, label = 2, "fair"
    elif entropy < 80:
        score, label = 3, "strong"
    else:
        score, label = 4, "very strong"
    return {"score": score, "label": label, "entropy_bits": entropy, "tips": tips}


if __name__ == "__main__":
    result = score_password(getpass.getpass("Password to check (hidden): "))
    print(f"{result['label']} ({result['score']}/4), ~{result['entropy_bits']} bits")
    for tip in result["tips"]:
        print("-", tip)
