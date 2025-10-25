from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Musica(db.Model):
    __tablename__ = 'musicas'

    id = db.Column(db.Integer, primary_key=True)
    Titulo = db.Column(db.String(100), nullable=False)
    Artista = db.Column(db.String(100), nullable=False)
    Genero = db.Column(db.String(50), nullable=False)
    Ano = db.Column(db.Integer, nullable=False)

    def json(self):
        return {
            'id': self.id,
            'Titulo': self.Titulo,
            'Artista': self.Artista,
            'Genero': self.Genero,
            'Ano': self.Ano
        }
