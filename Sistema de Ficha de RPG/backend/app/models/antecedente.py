from .. import db

class Antecedente(db.Model):
    __tablename__ = "antecedentes"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(80), nullable=False, unique=True)
    descricao = db.Column(db.Text, nullable=False, default="")
    pericias = db.Column(db.JSON, nullable=False, default=list)
    ferramentas = db.Column(db.JSON, nullable=False, default=list)
    idiomas_adicionais = db.Column(db.Integer, nullable=False, default=0)
    equipamentos = db.Column(db.JSON, nullable=False, default=list)
    caracteristica = db.Column(db.String(120), nullable=False, default="")
