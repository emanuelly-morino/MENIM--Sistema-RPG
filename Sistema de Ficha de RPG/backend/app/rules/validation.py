def validate_attributes(values):
    if set(values) != {"forca", "destreza", "constituicao", "inteligencia", "sabedoria", "carisma"}:
        raise ValueError("Todos os seis atributos são obrigatórios")
    if any(not isinstance(v, int) or v < 1 or v > 20 for v in values.values()):
        raise ValueError("Os atributos devem ser números inteiros entre 1 e 20")
