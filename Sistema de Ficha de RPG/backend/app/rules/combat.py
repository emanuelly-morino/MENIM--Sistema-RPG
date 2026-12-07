from .attributes import modifier, proficiency_bonus

def armor_class(dexterity, armor=None, shield=False):
    ca = 10 + modifier(dexterity)
    if armor:
        kind = armor.get("tipo_armadura")
        base = armor.get("classe_armadura", 10)
        if kind == "leve":
            ca = base + modifier(dexterity)
        elif kind == "media":
            ca = base + min(2, modifier(dexterity))
        elif kind == "pesada":
            ca = base
    if shield:
        ca += 2
    return ca

def max_hp(hit_die, constitution, level):
    con_mod = modifier(constitution)
    if level < 1:
        raise ValueError("O nível deve ser pelo menos 1")
    return hit_die + con_mod + (level - 1) * ((hit_die // 2 + 1) + con_mod)

def passive_perception(wisdom, proficient=False, level=1):
    bonus = modifier(wisdom) + (proficiency_bonus(level) if proficient else 0)
    return 10 + bonus
