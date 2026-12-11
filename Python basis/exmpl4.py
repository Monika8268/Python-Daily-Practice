
def create_character(name, strength, intelligence, charisma):

    if not isinstance(name, str):
        return "The character name should be a string"

    if name == "":
        return "The character should have a name"

    if len(name) > 10:
        return "The character name is too long"

    if " " in name:
        return "The character name should not contain spaces"

    stats = [strength, intelligence, charisma]

    if not all(isinstance(stat, int) and not isinstance(stat, bool) for stat in stats):
        return "All stats should be integers"


    if any(stat < 1 for stat in stats):
        return "All stats should be no less than 1"

    if any(stat > 4 for stat in stats):
        return "All stats should be no more than 4"

    if strength + intelligence + charisma != 7:
        return "The character should start with 7 points"

    strength_bar = "●" * strength + "○" * (10 - strength)
    intelligence_bar = "●" * intelligence + "○" * (10 - intelligence)
    charisma_bar = "●" * charisma + "○" * (10 - charisma)

    return (
        f"{name}\n"
        f"STR {strength_bar}\n"
        f"INT {intelligence_bar}\n"
        f"CHA {charisma_bar}"
    )

print(create_character("ren", 4, 2, 1))
