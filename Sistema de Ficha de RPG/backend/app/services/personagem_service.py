from .. import db
from ..models import Personagem
from ..rules.attributes import apply_racial_bonuses, modifier, proficiency_bonus
from ..rules.combat import armor_class, max_hp, passive_perception
from ..rules.validation import validate_attributes

ATTRIBUTE_MAP = {
    "forca": "Força", "destreza": "Destreza", "constituicao": "Constituição",
    "inteligencia": "Inteligência", "sabedoria": "Sabedoria", "carisma": "Carisma"
}
ATTRIBUTE_KEYS_BY_LABEL = {label: key for key, label in ATTRIBUTE_MAP.items()}

def character_payload(character):
    attr = {key: getattr(character, key) for key in ATTRIBUTE_MAP}
    dex_mod = modifier(character.destreza)
    skill_bonuses = {}
    from ..models import Pericia
    skills_by_name = {skill.nome: skill for skill in Pericia.query.all()}
    for skill_name in character.pericias_selecionadas or []:
        skill = skills_by_name.get(skill_name)
        if skill:
            attribute_key = ATTRIBUTE_KEYS_BY_LABEL.get(skill.atributo)
            if attribute_key is None:
                raise ValueError(f"Atributo inválido na perícia {skill.nome}: {skill.atributo}")
            base = modifier(attr[attribute_key])
            skill_bonuses[skill_name] = base + proficiency_bonus(character.nivel)
    return {
        "id": character.id,
        "nome": character.nome,
        "nome_jogador": character.nome_jogador,
        "idade": character.idade,
        "altura": character.altura,
        "peso": character.peso,
        "alinhamento": character.alinhamento,
        "aparencia": character.aparencia,
        "personalidade": character.personalidade,
        "ideais": character.ideais,
        "vinculos": character.vinculos,
        "defeitos": character.defeitos,
        "historia": character.historia,
        "avatar": character.avatar,
        "nivel": character.nivel,
        "experiencia": character.experiencia,
        "raca": {"id": character.raca.id, "nome": character.raca.nome} if character.raca else None,
        "classe": {"id": character.classe.id, "nome": character.classe.nome, "dado_vida": character.classe.dado_vida} if character.classe else None,
        "antecedente": {"id": character.antecedente.id, "nome": character.antecedente.nome} if character.antecedente else None,
        "atributos": attr,
        "modificadores": {key: modifier(value) for key, value in attr.items()},
        "derivados": {
            "pv_maximos": character.pv_maximos,
            "pv_atuais": character.pv_atuais,
            "pv_temporarios": character.pv_temporarios,
            "classe_armadura": armor_class(character.destreza),
            "iniciativa": dex_mod,
            "deslocamento": character.raca.deslocamento if character.raca else 30,
            "bonus_proficiencia": proficiency_bonus(character.nivel),
            "percepcao_passiva": passive_perception(character.sabedoria, "Percepção" in (character.pericias_selecionadas or []), character.nivel),
        },
        "pericias": skill_bonuses,
        "pericias_selecionadas": character.pericias_selecionadas,
        "inventario": character.inventario,
        "magias_selecionadas": character.magias_selecionadas,
        "talentos_selecionados": character.talentos_selecionados,
    }

def create_character(data):
    if not isinstance(data, dict):
        raise ValueError("O corpo da requisição deve ser um objeto JSON")
    required = {"nome", "raca_id", "classe_id", "antecedente_id"}
    missing = required - data.keys()
    if missing:
        raise ValueError("Campos obrigatórios: " + ", ".join(sorted(missing)))
    if not isinstance(data["nome"], str) or not data["nome"].strip():
        raise ValueError("O nome do personagem é obrigatório")

    values = {key: data.get(key, 10) for key in ATTRIBUTE_MAP}
    validate_attributes(values)

    from ..models import Antecedente, ClasseRPG, Pericia, Raca
    raca = db.session.get(Raca, data["raca_id"])
    classe = db.session.get(ClasseRPG, data["classe_id"])
    antecedente = db.session.get(Antecedente, data["antecedente_id"])
    if not raca:
        raise ValueError("Raça inválida")
    if not classe:
        raise ValueError("Classe inválida")
    if not antecedente:
        raise ValueError("Antecedente inválido")

    pericias_escolhidas = data.get("pericias_selecionadas", []) or []
    if not isinstance(pericias_escolhidas, list) or any(
        not isinstance(item, str) for item in pericias_escolhidas
    ):
        raise ValueError("pericias_selecionadas deve ser uma lista de textos")
    if len(set(pericias_escolhidas)) != len(pericias_escolhidas):
        raise ValueError("Não selecione a mesma perícia mais de uma vez")
    if len(pericias_escolhidas) > classe.quantidade_pericias:
        raise ValueError(f"Escolha no máximo {classe.quantidade_pericias} perícias da classe")

    skills_existentes = {skill.nome for skill in Pericia.query.all()}
    if any(skill not in skills_existentes for skill in pericias_escolhidas):
        raise ValueError("Uma ou mais perícias selecionadas não existem")
    skills_da_classe = set(classe.pericias_disponiveis or [])
    if any(skill not in skills_da_classe for skill in pericias_escolhidas):
        raise ValueError("Uma ou mais perícias não estão disponíveis para esta classe")
    skills_do_antecedente = list(antecedente.pericias or [])
    if set(pericias_escolhidas).intersection(skills_do_antecedente):
        raise ValueError("Uma perícia concedida pelo antecedente não pode ser escolhida novamente")

    values = apply_racial_bonuses(values, raca.bonus_atributos)
    nivel = max(1, min(20, int(data.get("nivel", 1))))
    pv = max_hp(classe.dado_vida, values["constituicao"], nivel)

    inventario = data.get("inventario", []) or []
    magias = data.get("magias_selecionadas", []) or []
    talentos = data.get("talentos_selecionados", []) or []
    for field, value in (("magias_selecionadas", magias),
                         ("talentos_selecionados", talentos)):
        if not isinstance(value, list) or any(not isinstance(item, str) for item in value):
            raise ValueError(f"{field} deve ser uma lista de textos")
    if not isinstance(inventario, list) or any(not isinstance(item, dict) for item in inventario):
        raise ValueError("inventario deve ser uma lista de objetos")

    character = Personagem(
        nome=data["nome"].strip(),
        nome_jogador=data.get("nome_jogador", ""),
        idade=data.get("idade"),
        altura=data.get("altura"),
        peso=data.get("peso"),
        alinhamento=data.get("alinhamento"),
        aparencia=data.get("aparencia", ""),
        personalidade=data.get("personalidade", ""),
        ideais=data.get("ideais", ""),
        vinculos=data.get("vinculos", ""),
        defeitos=data.get("defeitos", ""),
        historia=data.get("historia", ""),
        avatar=data.get("avatar"),
        nivel=nivel,
        experiencia=data.get("experiencia", 0),
        pv_maximos=pv,
        pv_atuais=pv,
        pv_temporarios=int(data.get("pv_temporarios", 0)),
        pericias_selecionadas=list(dict.fromkeys(skills_do_antecedente + pericias_escolhidas)),
        inventario=inventario,
        magias_selecionadas=magias,
        talentos_selecionados=talentos,
        raca_id=raca.id,
        classe_id=classe.id,
        antecedente_id=data["antecedente_id"],
        **values
    )
    db.session.add(character)
    db.session.commit()
    return character
