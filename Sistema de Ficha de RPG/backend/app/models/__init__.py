from .raca import Raca
from .classe_rpg import ClasseRPG
from .antecedente import Antecedente
from .equipamento import Equipamento
from .pericia import Pericia
from .magia import Magia
from .talento import Talento
from .personagem import Personagem

from .. import db

def seed_database():
    if Raca.query.count() == 0:
        racas = [
            Raca(nome="Anão", descricao="Resistente e tradicional.", deslocamento=25,
                 bonus_atributos={"Constituição": 2}, idiomas=["Comum", "Anão"],
                 tracos=["Visão no escuro", "Resiliência anã"], resistencias=["Veneno"]),
            Raca(nome="Elfo", descricao="Ágil, atento e longevo.", deslocamento=30,
                 bonus_atributos={"Destreza": 2}, idiomas=["Comum", "Élfico"],
                 tracos=["Visão no escuro", "Sentidos aguçados", "Transe"], resistencias=["Encantamento"]),
            Raca(nome="Halfling", descricao="Pequeno, sortudo e corajoso.", deslocamento=25,
                 bonus_atributos={"Destreza": 2}, idiomas=["Comum", "Halfling"], tracos=["Sortudo"]),
            Raca(nome="Humano", descricao="Adaptável e ambicioso.", deslocamento=30,
                 bonus_atributos={"Força": 1, "Destreza": 1, "Constituição": 1, "Inteligência": 1, "Sabedoria": 1, "Carisma": 1},
                 idiomas=["Comum", "idioma adicional"], tracos=["Versatilidade"]),
            Raca(nome="Draconato", descricao="Descendente de dragões.", deslocamento=30,
                 bonus_atributos={"Força": 2, "Carisma": 1}, idiomas=["Comum", "Dracônico"],
                 tracos=["Arma de sopro", "Resistência dracônica"]),
            Raca(nome="Gnomo", descricao="Inventivo e astuto.", deslocamento=25,
                 bonus_atributos={"Inteligência": 2}, idiomas=["Comum", "Gnômico"], tracos=["Esperteza gnômica"]),
            Raca(nome="Meio-Elfo", descricao="Entre dois mundos.", deslocamento=30,
                 bonus_atributos={"Carisma": 2}, idiomas=["Comum", "Élfico"], tracos=["Visão no escuro"]),
            Raca(nome="Meio-Orc", descricao="Forte e resistente.", deslocamento=30,
                 bonus_atributos={"Força": 2, "Constituição": 1}, idiomas=["Comum", "Orc"], tracos=["Visão no escuro"]),
        ]
        db.session.add_all(racas)

    if ClasseRPG.query.count() == 0:
        common = {
            "Bárbaro": (12, ["Força", "Constituição"], ["Força", "Constituição"], False, None),
            "Bardo": (8, ["Destreza", "Carisma"], ["Destreza", "Carisma"], True, "Carisma"),
            "Bruxo": (8, ["Sabedoria", "Carisma"], ["Sabedoria", "Carisma"], True, "Carisma"),
            "Clérigo": (8, ["Sabedoria"], ["Sabedoria", "Carisma"], True, "Sabedoria"),
            "Druida": (8, ["Sabedoria"], ["Inteligência", "Sabedoria"], True, "Sabedoria"),
            "Guerreiro": (10, ["Força", "Destreza"], ["Força", "Constituição"], False, None),
            "Ladino": (8, ["Destreza"], ["Destreza", "Inteligência"], False, None),
            "Mago": (6, ["Inteligência"], ["Inteligência", "Sabedoria"], True, "Inteligência"),
            "Monge": (8, ["Destreza", "Sabedoria"], ["Força", "Destreza"], False, None),
            "Paladino": (10, ["Força", "Carisma"], ["Sabedoria", "Carisma"], True, "Carisma"),
            "Patrulheiro": (10, ["Destreza", "Sabedoria"], ["Força", "Destreza"], True, "Sabedoria"),
            "Feiticeiro": (6, ["Carisma"], ["Constituição", "Carisma"], True, "Carisma"),
        }
        db.session.add_all(ClasseRPG(
            nome=n, dado_vida=d, atributos_prioritarios=p, testes_resistencia=r,
            pericias_disponiveis=["Atletismo", "Percepção", "Furtividade"],
            quantidade_pericias=2, capacidade_conjuracao=c, atributo_conjuracao=a,
            descricao=f"Classe {n} da edição selecionada."
        ) for n, (d, p, r, c, a) in common.items())

    if Antecedente.query.count() == 0:
        nomes = ["Acólito", "Artista", "Artesão de Guilda", "Charlatão", "Criminoso",
                 "Eremita", "Forasteiro", "Herói do Povo", "Marinheiro", "Nobre",
                 "Órfão", "Sábio", "Soldado"]
        db.session.add_all(Antecedente(nome=n, descricao=f"Antecedente {n}.",
                                       pericias=["Intuição", "Religião"], equipamentos=["Kit básico"],
                                       caracteristica="Conhecimento ou contato específico") for n in nomes)

    if Pericia.query.count() == 0:
        dados = [
            ("Acrobacia", "Destreza"), ("Arcanismo", "Inteligência"), ("Atletismo", "Força"),
            ("Atuação", "Carisma"), ("Enganação", "Carisma"), ("Furtividade", "Destreza"),
            ("História", "Inteligência"), ("Intimidação", "Carisma"), ("Intuição", "Sabedoria"),
            ("Investigação", "Inteligência"), ("Lidar com Animais", "Sabedoria"),
            ("Medicina", "Sabedoria"), ("Natureza", "Inteligência"), ("Percepção", "Sabedoria"),
            ("Persuasão", "Carisma"), ("Prestidigitação", "Destreza"), ("Religião", "Inteligência"),
            ("Sobrevivência", "Sabedoria"),
        ]
        db.session.add_all(Pericia(nome=n, atributo=a) for n, a in dados)

    if Equipamento.query.count() == 0:
        db.session.add_all([
            Equipamento(nome="Cota de couro", categoria="Armadura leve", peso=10, custo=10,
                        classe_armadura=11, tipo_armadura="leve", propriedades=[]),
            Equipamento(nome="Espada longa", categoria="Arma marcial", peso=3, custo=15,
                        dano="1d8", tipo_dano="Cortante", propriedades=["Versátil (1d10)"]),
            Equipamento(nome="Adaga", categoria="Arma simples", peso=1, custo=2,
                        dano="1d4", tipo_dano="Perfurante", propriedades=["Acuidade", "Arremesso"]),
            Equipamento(nome="Escudo", categoria="Escudos", peso=6, custo=10,
                        classe_armadura=2, tipo_armadura="escudo", propriedades=[]),
        ])

    if Magia.query.count() == 0:
        db.session.add_all([
            Magia(nome="Bordão de luz", nivel=0, escola="Evocação", componentes=["V"],
                  duracao="Instantânea", descricao="Um efeito simples de luz.", classes=["Clérigo"]),
            Magia(nome="Mãos mágicas", nivel=0, escola="Conjuração", componentes=["V", "S"],
                  duracao="1 minuto", descricao="Uma mão espectral aparece.", classes=["Bruxo", "Bardo", "Mago", "Feiticeiro"]),
            Magia(nome="Missão", nivel=1, escola="Encantamento", componentes=["V", "S", "M"],
                  duracao="Até ser dissolvida", concentracao=True,
                  descricao="Impõe uma missão mágica a uma criatura.", classes=["Bardo", "Clérigo", "Paladino"]),
            Magia(nome="Mísseis Mágicos", nivel=1, escola="Evocação", componentes=["V", "S"],
                  duracao="Instantânea", descricao="Três dardos de energia atingem alvos visíveis.",
                  classes=["Mago", "Feiticeiro"]),
        ])

    if Talento.query.count() == 0:
        db.session.add_all([
            Talento(nome="Alerta", descricao="Aumenta sua vigilância.", nivel_minimo=4),
            Talento(nome="Atleta", descricao="Melhora a aptidão física.", nivel_minimo=4),
            Talento(nome="Ator", descricao="Melhora representações e enganação.", nivel_minimo=4),
            Talento(nome="Sentinela", descricao="Controla o campo de batalha.", nivel_minimo=4),
            Talento(nome="Resiliente", descricao="Concede proficiência em um teste de resistência.", nivel_minimo=4),
        ])
    db.session.commit()
