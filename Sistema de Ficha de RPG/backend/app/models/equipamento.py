from .. import db

class Equipamento(db.Model):
    __tablename__ = "equipamentos"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    categoria = db.Column(db.String(50), nullable=False)
    descricao = db.Column(db.Text, default="")
    peso = db.Column(db.Float, nullable=False, default=0)
    custo = db.Column(db.Float, nullable=False, default=0)
    moeda = db.Column(db.String(10), nullable=False, default="po")
    dano = db.Column(db.String(20))
    tipo_dano = db.Column(db.String(30))
    classe_armadura = db.Column(db.Integer)
    tipo_armadura = db.Column(db.String(30))
    propriedades = db.Column(db.JSON, nullable=False, default=list)
