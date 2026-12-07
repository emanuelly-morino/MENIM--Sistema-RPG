from .personagem_routes import personagem_bp
from .catalogo_routes import catalogo_bp
from .calculo_routes import calculo_bp

def register_routes(app):
    app.register_blueprint(personagem_bp)
    app.register_blueprint(catalogo_bp)
    app.register_blueprint(calculo_bp)
