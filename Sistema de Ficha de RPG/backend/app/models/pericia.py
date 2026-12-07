from .. import db

class Pericia(db.Model):
    __tablename__ = "pericias"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(80), nullable=False, unique=True)
    atributo = db.Column(db.String(20), nullable=False)
    descricao = db.Column(db.Text, nullable=False, default="")
