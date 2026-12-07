from .attributes import proficiency_bonus, modifier

def spell_dc(level, casting_attribute):
    return 8 + proficiency_bonus(level) + modifier(casting_attribute)

def spell_attack(level, casting_attribute):
    return proficiency_bonus(level) + modifier(casting_attribute)
