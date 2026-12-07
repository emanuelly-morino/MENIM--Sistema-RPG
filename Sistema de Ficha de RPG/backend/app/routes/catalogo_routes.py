from flask import Blueprint, jsonify, request
from .. import db
from ..models import Raca, ClasseRPG, Antecedente, Equipamento, Pericia, Magia, Talento

catalogo_bp = Blueprint("catalogos", __name__, url_prefix="/api/v1")

def paginate(model, transform, args):
    page = args.get("page", 1, type=int)
    per_page = args.get("per_page", 100, type=int)
    pag = model.query.paginate(page=page, per_page=min(per_page, 100), error_out=False)
    return jsonify(data=[transform(x) for x in pag.items],
                   meta={"page": pag.page, "per_page": pag.per_page, "total": pag.total, "pages": pag.pages})

@catalogo_bp.get("/racas")
def racas():
    return paginate(Raca, lambda x: {"id":x.id,"nome":x.nome,"descricao":x.descricao,"tamanho":x.tamanho,
                    "deslocamento":x.deslocamento,"bonus_atributos":x.bonus_atributos,
                    "idiomas":x.idiomas,"tracos":x.tracos,"resistencias":x.resistencias}, request.args)

@catalogo_bp.get("/racas/<int:id>")
def raca(id):
    x = db.session.get(Raca, id)
    return jsonify(data={"id":x.id,"nome":x.nome,"descricao":x.descricao,"tamanho":x.tamanho,
                         "deslocamento":x.deslocamento,"bonus_atributos":x.bonus_atributos,
                         "idiomas":x.idiomas,"tracos":x.tracos,"resistencias":x.resistencias}) if x else (jsonify(error={"message":"Raça não encontrada"}),404)

@catalogo_bp.get("/classes")
def classes():
    return paginate(ClasseRPG, lambda x: {"id":x.id,"nome":x.nome,"descricao":x.descricao,
                    "dado_vida":x.dado_vida,"atributos_prioritarios":x.atributos_prioritarios,
                    "testes_resistencia":x.testes_resistencia,"pericias_disponiveis":x.pericias_disponiveis,
                    "quantidade_pericias":x.quantidade_pericias,"proficiencias_armas":x.proficiencias_armas,
                    "proficiencias_armaduras":x.proficiencias_armaduras,"equipamento_inicial":x.equipamento_inicial,
                    "capacidade_conjuracao":x.capacidade_conjuracao,"atributo_conjuracao":x.atributo_conjuracao}, request.args)

@catalogo_bp.get("/classes/<int:id>")
def classe(id):
    x = db.session.get(ClasseRPG, id)
    if not x: return jsonify(error={"message":"Classe não encontrada"}),404
    return jsonify(data={"id":x.id,"nome":x.nome,"dado_vida":x.dado_vida,
                         "atributos_prioritarios":x.atributos_prioritarios,
                         "testes_resistencia":x.testes_resistencia,
                         "pericias_disponiveis":x.pericias_disponiveis,
                         "quantidade_pericias":x.quantidade_pericias,
                         "capacidade_conjuracao":x.capacidade_conjuracao})

@catalogo_bp.get("/classes/<int:id>/progressao")
def progressao(id):
    x = db.session.get(ClasseRPG, id)
    if not x: return jsonify(error={"message":"Classe não encontrada"}),404
    return jsonify(data={"classe":x.nome,"niveis":[{"nivel":n,"bonus_proficiencia":2+(n-1)//4} for n in range(1,21)]})

@catalogo_bp.get("/antecedentes")
def antecedentes():
    return paginate(Antecedente, lambda x: {"id":x.id,"nome":x.nome,"descricao":x.descricao,
                    "pericias":x.pericias,"ferramentas":x.ferramentas,
                    "equipamentos":x.equipamentos,"caracteristica":x.caracteristica}, request.args)

@catalogo_bp.get("/antecedentes/<int:id>")
def antecedente(id):
    x=db.session.get(Antecedente,id)
    return jsonify(data={"id":x.id,"nome":x.nome,"pericias":x.pericias,"equipamentos":x.equipamentos}) if x else (jsonify(error={"message":"Antecedente não encontrado"}),404)

@catalogo_bp.get("/equipamentos")
def equipamentos():
    query = Equipamento.query
    categoria = request.args.get("categoria")
    if categoria: query = query.filter(Equipamento.categoria.ilike(f"%{categoria}%"))
    page=request.args.get("page",1,type=int); per_page=request.args.get("per_page",100,type=int)
    pag=query.paginate(page=page,per_page=min(per_page,100),error_out=False)
    return jsonify(data=[{"id":x.id,"nome":x.nome,"categoria":x.categoria,"descricao":x.descricao,
                          "peso":x.peso,"custo":x.custo,"moeda":x.moeda,"dano":x.dano,
                          "tipo_dano":x.tipo_dano,"classe_armadura":x.classe_armadura,
                          "tipo_armadura":x.tipo_armadura,"propriedades":x.propriedades} for x in pag.items],
                   meta={"page":pag.page,"per_page":pag.per_page,"total":pag.total,"pages":pag.pages})

@catalogo_bp.get("/equipamentos/<int:id>")
def equipamento(id):
    x=db.session.get(Equipamento,id)
    return jsonify(data={"id":x.id,"nome":x.nome,"categoria":x.categoria,"peso":x.peso,
                         "dano":x.dano,"tipo_dano":x.tipo_dano,"classe_armadura":x.classe_armadura}) if x else (jsonify(error={"message":"Equipamento não encontrado"}),404)

@catalogo_bp.get("/pericias")
def pericias():
    return paginate(Pericia, lambda x: {"id":x.id,"nome":x.nome,"atributo":x.atributo,"descricao":x.descricao}, request.args)

@catalogo_bp.get("/pericias/personagem/<int:id>")
def pericias_personagem(id):
    from ..models import Personagem
    x=db.session.get(Personagem,id)
    if not x: return jsonify(error={"message":"Personagem não encontrado"}),404
    return jsonify(data=x.pericias_selecionadas)

@catalogo_bp.get("/magias")
def magias():
    query=Magia.query
    classe=request.args.get("classe"); nivel=request.args.get("nivel",type=int)
    if nivel is not None: query=query.filter(Magia.nivel==nivel)
    items=[x for x in query.all() if not classe or classe in (x.classes or [])]
    page=request.args.get("page",1,type=int); per_page=request.args.get("per_page",100,type=int)
    start=(page-1)*per_page
    subset=items[start:start+per_page]
    return jsonify(data=[{"id":x.id,"nome":x.nome,"nivel":x.nivel,"escola":x.escola,
                    "tempo_conjuracao":x.tempo_conjuracao,"alcance":x.alcance,"componentes":x.componentes,
                    "duracao":x.duracao,"concentracao":x.concentracao,"ritual":x.ritual,
                    "descricao":x.descricao,"classes":x.classes} for x in subset],
                   meta={"page":page,"per_page":per_page,"total":len(items),"pages":(len(items)+per_page-1)//per_page})

@catalogo_bp.get("/magias/<int:id>")
def magia(id):
    x=db.session.get(Magia,id)
    return jsonify(data={"id":x.id,"nome":x.nome,"nivel":x.nivel,"descricao":x.descricao,
                         "componentes":x.componentes,"concentracao":x.concentracao}) if x else (jsonify(error={"message":"Magia não encontrada"}),404)

@catalogo_bp.get("/talentos")
def talentos():
    return paginate(Talento, lambda x: {"id":x.id,"nome":x.nome,"tipo":x.tipo,"descricao":x.descricao,
                    "requisitos":x.requisitos,"nivel_minimo":x.nivel_minimo,
                    "atributos_modificados":x.atributos_modificados}, request.args)

@catalogo_bp.get("/talentos/<int:id>")
def talento(id):
    x=db.session.get(Talento,id)
    return jsonify(data={"id":x.id,"nome":x.nome,"descricao":x.descricao}) if x else (jsonify(error={"message":"Talento não encontrado"}),404)
