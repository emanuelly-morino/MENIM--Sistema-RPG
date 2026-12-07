from flask import Blueprint, jsonify, request
from ..rules.attributes import modifier, proficiency_bonus
from ..rules.combat import armor_class, max_hp, passive_perception
from ..rules.spellcasting import spell_dc, spell_attack
from ..rules.validation import validate_attributes

calculo_bp=Blueprint("calculos",__name__,url_prefix="/api/v1")

@calculo_bp.post("/calculos/atributos")
def atributos():
    data=request.get_json(silent=True) or {}
    try:
        validate_attributes(data)
        return jsonify(data={k:{"valor":v,"modificador":modifier(v)} for k,v in data.items()})
    except ValueError as e: return jsonify(error={"message":str(e)}),400

@calculo_bp.post("/calculos/ca")
def ca():
    d=request.get_json(silent=True) or {}
    return jsonify(data={"classe_armadura":armor_class(d.get("destreza",10),d.get("armadura"),d.get("escudo",False))})

@calculo_bp.post("/calculos/pv")
def pv():
    d=request.get_json(silent=True) or {}
    try:
        return jsonify(data={"pv_maximos":max_hp(d["dado_vida"],d["constituicao"],d.get("nivel",1))})
    except (KeyError,ValueError) as e: return jsonify(error={"message":str(e)}),400

@calculo_bp.post("/calculos/pericias")
def pericias():
    d=request.get_json(silent=True) or {}
    atributo=d.get("atributo",10); nivel=d.get("nivel",1); prof=d.get("proficiente",False)
    return jsonify(data={"bonus":modifier(atributo)+(proficiency_bonus(nivel) if prof else 0)})

@calculo_bp.post("/calculos/magias")
def magias():
    d=request.get_json(silent=True) or {}
    nivel=d.get("nivel",1); atributo=d.get("atributo",10)
    return jsonify(data={"cd_magia":spell_dc(nivel,atributo),"ataque_magico":spell_attack(nivel,atributo)})

@calculo_bp.post("/personagens/validar")
def validar():
    d=request.get_json(silent=True) or {}
    erros=[]
    if not d.get("nome","").strip(): erros.append("O nome é obrigatório")
    if not d.get("raca_id"): erros.append("Escolha uma raça")
    if not d.get("classe_id"): erros.append("Escolha uma classe")
    if not d.get("antecedente_id"): erros.append("Escolha um antecedente")
    return jsonify(data={"valido":not erros,"erros":erros}), 200 if not erros else 400
