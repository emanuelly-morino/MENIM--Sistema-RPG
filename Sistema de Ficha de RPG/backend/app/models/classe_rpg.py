from .. import db

class ClasseRPG(db.Model):
    __tablename__ = "classes"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(80), nullable=False, unique=True)
    descricao = db.Column(db.Text, nullable=False, default="")
    dado_vida = db.Column(db.Integer, nullable=False)
    atributos_prioritarios = db.Column(db.JSON, nullable=False, default=list)
    testes_resistencia = db.Column(db.JSON, nullable=False, default=list)
    pericias_disponiveis = db.Column(db.JSON, nullable=False, default=list)
    quantidade_pericias = db.Column(db.Integer, nullable=False, default=2)
    proficiencias_armas = db.Column(db.JSON, nullable=False, default=list)
    proficiencias_armaduras = db.Column(db.JSON, nullable=False, default=list)
    equipamento_inicial = db.Column(db.JSON, nullable=False, default=list)
    capacidade_conjuracao = db.Column(db.Boolean, nullable=False, default=False)
    atributo_conjuracao = db.Column(db.String(10))

