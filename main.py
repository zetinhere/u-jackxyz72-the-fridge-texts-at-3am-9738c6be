#!/usr/bin/env python3
"""The Fridge Texts at 3AM: pick the strongest fridge text by scoring.

Judge criteria, in order: clearly a fridge texting its owner at 3am,
funny, relatable, fresh, tight. Candidates are scored on concrete
kitchen detail, a visual scene, fridge personality (dry / needy /
observant), a surprise turn, and length; obvious puns are penalised.
Deterministic, no network.
"""
import os

CANDIDATES = [
    "u up? the leftover noodles have been asking about u since tuesday and honestly i need them gone",
    "you opened me three times hoping new food would spawn. i respect the faith. it's still just pickles.",
    "hey, third time tonight. nothing new spawned, but the pickles are flattered",
    "i'm not saying the yogurt expired, i'm saying it has lore now",
    "the spinach you bought to become a new person just asked if you're ever coming back",
    "you put hot soup straight in me again. i'm a fridge, not a sauna with shelves",
    "please stop putting the empty milk carton back. i know. the carton knows. we all know.",
    "i have seen you eat shredded cheese by the handful at 3am. your secret is safe. the bag is not.",
    "you told yourself 'just water.' we both know you're here for the cake you hid behind the lettuce",
    "the cake behind the lettuce says hi. great hiding spot, by the way. very 'new year, new me'",
    "i'm not judging the 3am noodles. i'm judging that you ate them standing up with the door open like a raccoon",
    "close my door, you're letting the cold out and the whole kitchen can see you eating cheese like a raccoon",
    "that leftover has outlived two of your talking stages. it's 3am, throw it out and go to bed",
    "i kept the kale cold for your new life. you're here at 3am for cheese. i support both versions of you, barely",
    "u up? i've been holding your secrets and your leftovers at 38 degrees and frankly both are starting to turn",
    "i saw you eat the last slice and blame your roommate. put a nice magnet on me and this stays between us",
    "the leftovers have formed a union and the soup is demanding to be eaten or released. it's 3am. negotiate",
    "u up? i've been humming to myself for six hours and the ice just dropped like it pays rent",
    "i'm not haunted, i'm just humming at 3am while keeping your leftovers and your secrets cold",
    "u up? you only come when you're hungry, i keep everything cold for you, and somehow i'm the one with the cold shoulder",
    "the mystery container has been here since before your last relationship. it's 3am. let it go.",
    "3am again: door wide open, shredded cheese by the handful, lit like a raccoon caught mid-crime. take the bag. i won't tell.",
    # Revision: the strongest scene (door open, cheese handful, raccoon
    # light) plus the neediest fridge turn found so far -- a magnet bribe
    # for silence -- instead of a plain "i won't tell".
    "3am. door open, shredded cheese by the handful, lit like a raccoon mid-crime. buy me a magnet and i saw nothing.",
    "3am. i saw the shredded-cheese handful, door wide open, you lit like a raccoon. buy me a magnet and i'll never tell.",
    "it's 3am, close my door -- you're air-conditioning the kitchen while eating shredded cheese in my light like a raccoon",
]

SPECIFIC = ["cheese", "pickles", "lettuce", "kale", "spinach", "yogurt",
            "noodles", "soup", "milk carton", "leftovers", "cake", "ice"]
VISUAL = ["raccoon", "door open", "door wide open", "handful", "lit like",
          "standing up", "behind the lettuce", "humming"]
PERSONALITY = ["u up", "i won't tell", "your secret", "i saw", "i know",
               "flattered", "i support", "barely", "negotiate", "let it go",
               "buy me a magnet", "i saw nothing", "close my door"]
SURPRISE = ["spawn", "lore", "union", "talking stages", "magnet",
            "pays rent", "haunted", "sauna", "new person"]
OBVIOUS = ["cold shoulder", "cool. literally", "chill out", "ice to meet"]


def score(text: str) -> float:
    low = text.lower()
    s = 0.0
    if "3am" in low:
        s += 3.0
    s += 1.2 * sum(w in low for w in SPECIFIC)
    s += 1.6 * sum(w in low for w in VISUAL)
    s += 1.4 * sum(w in low for w in PERSONALITY)
    s += 1.8 * sum(w in low for w in SURPRISE)
    s -= 2.5 * sum(w in low for w in OBVIOUS)
    # Tight lines land harder; ideal roughly 70-130 chars.
    s -= abs(len(text) - 100) / 25.0
    if len(text) > 160:
        s -= 100.0
    return s


def main() -> None:
    ranked = sorted(CANDIDATES, key=lambda t: (-score(t), len(t), t))
    best = ranked[0]
    assert 1 <= len(best) <= 160 and best.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(best)


if __name__ == "__main__":
    main()
