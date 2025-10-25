from flask import Blueprint, request
from controllers.musicas_controller import (
    get_musicas,
    get_musica_by_id,
    create_musica,
    update_musica,
    delete_musica
)

musicas_routes = Blueprint('musicas_routes', __name__)

# Rota para listar todas as músicas
@musicas_routes.route('/musicas', methods=['GET'])
def musicas_get():
    return get_musicas()

# Rota para buscar música por ID
@musicas_routes.route('/musicas/<int:musica_id>', methods=['GET'])
def musicas_get_by_id(musica_id):
    return get_musica_by_id(musica_id)

# Rota para criar nova música
@musicas_routes.route('/musicas', methods=['POST'])
def musicas_post():
    return create_musica(request.json)

# Rota para atualizar música
@musicas_routes.route('/musicas/<int:musica_id>', methods=['PUT'])
def musicas_put(musica_id):
    musica_data = request.json
    return update_musica(musica_id, musica_data)

# Rota para deletar música
@musicas_routes.route('/musicas/<int:musica_id>', methods=['DELETE'])
def musicas_delete(musica_id):
    return delete_musica(musica_id)
