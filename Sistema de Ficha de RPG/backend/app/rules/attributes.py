def modifier(value):
    return (value - 10) // 2

def proficiency_bonus(level):
    if level < 1 or level > 20:
        raise ValueError("O nível deve estar entre 1 e 20")
    return 2 + (level - 1) // 4

def apply_racial_bonuses(base, bonuses):
    result = dict(base)
    for attribute, bonus in bonuses.items():
        names = {"Força": "forca", "Destreza": "destreza", "Constituição": "constituicao",
                 "Inteligência": "inteligencia", "Sabedoria": "sabedoria", "Carisma": "carisma"}
        key = names.get(attribute)
        if key:
            result[key] = min(20, result[key] + bonus)
    return result
