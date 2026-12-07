from flask import Blueprint, jsonify, request
from .. import db
from ..models import Personagem
from ..services.personagem_service import create_character, character_payload

personagem_bp = Blueprint("personagens", __name__, url_prefix="/api/v1/personagens")

@personagem_bp.get("")
def listar():
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 20, type=int)
    query = Personagem.query.order_by(Personagem.id.desc())
    pagination = query.paginate(page=page, per_page=min(per_page, 100), error_out=False)
    return jsonify({
        "data": [character_payload(item) for item in pagination.items],
        "meta": {"page": pagination.page, "per_page": pagination.per_page, "total": pagination.total,
                 "pages": pagination.pages}
    })

@personagem_bp.get("/<int:id>")
def obter(id):
    item = db.session.get(Personagem, id)
    if not item:
        return jsonify(error={"message": "Personagem não encontrado"}), 404
    return jsonify(data=character_payload(item))

@personagem_bp.post("")
def criar():
    data = request.get_json(silent=True) or {}
    try:
        item = create_character(data)
        return jsonify(data=character_payload(item)), 201
    except (ValueError, TypeError) as error:
        return jsonify(error={"message": str(error)}), 400

@personagem_bp.put("/<int:id>")
def atualizar(id):
    item = db.session.get(Personagem, id)
    if not item:
        return jsonify(error={"message": "Personagem não encontrado"}), 404
    data = request.get_json(silent=True) or {}
    campos = ["nome", "nome_jogador", "idade", "altura", "peso", "alinhamento", "aparencia",
              "personalidade", "ideais", "vinculos", "defeitos", "historia", "avatar", "nivel",
              "experiencia", "pv_atuais", "pv_temporarios", "pericias_selecionadas",
              "inventario", "magias_selecionadas", "talentos_selecionados"]
    for campo in campos:
        if campo in data:
            setattr(item, campo, data[campo])
    for campo in ["forca", "destreza", "constituicao", "inteligencia", "sabedoria", "carisma"]:
        if campo in data:
            setattr(item, campo, data[campo])
    db.session.commit()
    return jsonify(data=character_payload(item))

@personagem_bp.patch("/<int:id>")
def alterar(id):
    return atualizar(id)

@personagem_bp.delete("/<int:id>")
def excluir(id):
    item = db.session.get(Personagem, id)
    if not item:
        return jsonify(error={"message": "Personagem não encontrado"}), 404
    db.session.delete(item)
    db.session.commit()
    return "", 204

@personagem_bp.post("/<int:id>/duplicar")
def duplicar(id):
    item = db.session.get(Personagem, id)
    if not item:
        return jsonify(error={"message": "Personagem não encontrado"}), 404
    copia = Personagem(
        nome=item.nome + " (cópia)", nome_jogador=item.nome_jogador,
        idade=item.idade, altura=item.altura, peso=item.peso, alinhamento=item.alinhamento,
        aparencia=item.aparencia, personalidade=item.personalidade, ideais=item.ideais,
        vinculos=item.vinculos, defeitos=item.defeitos, historia=item.historia,
        avatar=item.avatar, nivel=item.nivel, experiencia=item.experiencia,
        forca=item.forca, destreza=item.destreza, constituicao=item.constituicao,
        inteligencia=item.inteligencia, sabedoria=item.sabedoria, carisma=item.carisma,
        pv_maximos=item.pv_maximos, pv_atuais=item.pv_atuais,
        pv_temporarios=item.pv_temporarios,
        pericias_selecionadas=list(item.pericias_selecionadas or []),
        inventario=list(item.inventario or []),
        magias_selecionadas=list(item.magias_selecionadas or []),
        talentos_selecionados=list(item.talentos_selecionados or []),
        raca_id=item.raca_id, classe_id=item.classe_id, antecedente_id=item.antecedente_id)
    db.session.add(copia)
    db.session.commit()
    return jsonify(data=character_payload(copia)), 201

@personagem_bp.get("/<int:id>/exportar")
def exportar(id):
    item = db.session.get(Personagem, id)
    if not item:
        return jsonify(error={"message": "Personagem não encontrado"}), 404
    return jsonify(data=character_payload(item))
