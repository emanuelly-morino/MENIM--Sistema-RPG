from .. import db

class Magia(db.Model):
    __tablename__ = "magias"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    nivel = db.Column(db.Integer, nullable=False, default=0)
    escola = db.Column(db.String(50), nullable=False)
    tempo_conjuracao = db.Column(db.String(50), nullable=False, default="1 ação")
    alcance = db.Column(db.String(50), nullable=False, default="Pessoal")
    componentes = db.Column(db.JSON, nullable=False, default=list)
    duracao = db.Column(db.String(80), nullable=False, default="Instantânea")
    concentracao = db.Column(db.Boolean, nullable=False, default=False)
    ritual = db.Column(db.Boolean, nullable=False, default=False)
    descricao = db.Column(db.Text, nullable=False, default="")
    classes = db.Column(db.JSON, nullable=False, default=list)
