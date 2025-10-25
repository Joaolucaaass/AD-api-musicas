from flask import make_response, json
from models.musicas_model import Musica, db

# GET - listar todas as músicas
def get_musicas():
    musicas = Musica.query.all()
    musicas_list = [musica.json() for musica in musicas]
    response = make_response(json.dumps(musicas_list, ensure_ascii=False, sort_keys=True), 200)
    response.headers['Content-Type'] = 'application/json'
    return response

# GET por ID
def get_musica_by_id(musica_id):
    musica = Musica.query.get(musica_id)
    if not musica:
        response = make_response(json.dumps({'mensagem': 'Música não encontrada!'}, ensure_ascii=False), 404)
        response.headers['Content-Type'] = 'application/json'
        return response
    response = make_response(json.dumps(musica.json(), ensure_ascii=False, sort_keys=True), 200)
    response.headers['Content-Type'] = 'application/json'
    return response

# POST - criar nova música
def create_musica(musica_data):
    if not all(key in musica_data for key in ('Titulo', 'Artista', 'Genero', 'Ano')):
        response = make_response(json.dumps({'mensagem': 'Campos obrigatórios: Titulo, Artista, Genero, Ano'}, ensure_ascii=False), 400)
        response.headers['Content-Type'] = 'application/json'
        return response

    nova_musica = Musica(
        Titulo=musica_data['Titulo'],
        Artista=musica_data['Artista'],
        Genero=musica_data['Genero'],
        Ano=musica_data['Ano']
    )
    db.session.add(nova_musica)
    db.session.commit()

    response = make_response(json.dumps({
        'mensagem': 'Música criada com sucesso!',
        'musica': nova_musica.json()
    }, ensure_ascii=False, sort_keys=True), 201)
    response.headers['Content-Type'] = 'application/json'
    return response

# PUT - atualizar música existente
def update_musica(musica_id, musica_data):
    musica = Musica.query.get(musica_id)
    if not musica:
        response = make_response(json.dumps({'mensagem': 'Música não encontrada!'}, ensure_ascii=False), 404)
        response.headers['Content-Type'] = 'application/json'
        return response

    if not all(key in musica_data for key in ('Titulo', 'Artista', 'Genero', 'Ano')):
        response = make_response(json.dumps({'mensagem': 'Campos obrigatórios: Titulo, Artista, Genero, Ano'}, ensure_ascii=False), 400)
        response.headers['Content-Type'] = 'application/json'
        return response

    musica.Titulo = musica_data['Titulo']
    musica.Artista = musica_data['Artista']
    musica.Genero = musica_data['Genero']
    musica.Ano = musica_data['Ano']
    db.session.commit()

    response = make_response(json.dumps({
        'mensagem': 'Música atualizada com sucesso!',
        'musica': musica.json()
    }, ensure_ascii=False, sort_keys=True), 200)
    response.headers['Content-Type'] = 'application/json'
    return response

# DELETE - apagar música
def delete_musica(musica_id):
    musica = Musica.query.get(musica_id)
    if not musica:
        response = make_response(json.dumps({'mensagem': 'Música não encontrada!'}, ensure_ascii=False), 404)
        response.headers['Content-Type'] = 'application/json'
        return response

    db.session.delete(musica)
    db.session.commit()
    response = make_response(json.dumps({'mensagem': 'Música deletada com sucesso!'}, ensure_ascii=False), 200)
    response.headers['Content-Type'] = 'application/json'
    return response
