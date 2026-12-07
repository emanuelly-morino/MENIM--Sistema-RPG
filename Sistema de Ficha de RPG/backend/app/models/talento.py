from .. import db

class Talento(db.Model):
    __tablename__ = "talentos"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False, unique=True)
    tipo = db.Column(db.String(50), nullable=False, default="Talento")
    descricao = db.Column(db.Text, nullable=False, default="")
    requisitos = db.Column(db.JSON, nullable=False, default=dict)
    nivel_minimo = db.Column(db.Integer, nullable=False, default=4)
    atributos_modificados = db.Column(db.JSON, nullable=False, default=dict)
