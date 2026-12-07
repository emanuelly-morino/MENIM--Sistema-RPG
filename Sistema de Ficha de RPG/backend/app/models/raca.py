from .. import db

class Raca(db.Model):
    __tablename__ = "racas"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(80), nullable=False, unique=True)
    descricao = db.Column(db.Text, nullable=False, default="")
    tamanho = db.Column(db.String(30), nullable=False, default="Médio")
    deslocamento = db.Column(db.Integer, nullable=False, default=30)
    bonus_atributos = db.Column(db.JSON, nullable=False, default=dict)
    idiomas = db.Column(db.JSON, nullable=False, default=list)
    tracos = db.Column(db.JSON, nullable=False, default=list)
    resistencias = db.Column(db.JSON, nullable=False, default=list)

    def obter_deslocamento(self):
        return self.deslocamento

