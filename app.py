from flask import Flask
from routes.musicas_routes import musicas_routes
from db import db  # importa o banco do arquivo db.py

app = Flask(__name__)


app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///musicas.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


db.init_app(app)

with app.app_context():
    db.create_all()

app.register_blueprint(musicas_routes)    

@app.route('/')
def home():
    return {'mensagem': 'API de Músicas funcionando com sucesso!'}

if __name__ == '__main__':
    app.run(debug=True)
