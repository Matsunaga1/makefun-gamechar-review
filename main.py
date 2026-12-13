# A game character rates the player holding the controller.

clauses = [
    "★☆☆☆☆ Died 41 times to the same pit",
    "because he refuses to read tutorials,",
    "then blamed my hitbox.",
    "I have respawned in places that have no name.",
    "Send a different player.",
]

text = clauses[0]
for clause in clauses[1:]:
    text += " " + clause

with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(text)
