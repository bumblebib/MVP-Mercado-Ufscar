from .BaseRepo import BaseRepo
from app.models.user import User

class UserRepo(BaseRepo):

    def verificar_usuario(self, email, senha):
        usuario = (email, senha)
        query = "SELECT id_usuario, nome, email, perfil FROM Usuario WHERE email = %s AND senha = %s"
        rows = self.buscar(query, usuario)
        if not rows:
            return []
        return [User(**row) for row in rows]

    def verificar_perfil(self, id):
        id_usuario = (id,)
        query = "SELECT perfil FROM Usuario WHERE id_usuario = %s"
        row = self.buscar(query, id_usuario)
        if not row:
            return None
        return row[0]['perfil']

    def listar_usuarios(self):
        query = "SELECT id_usuario, nome, email, perfil FROM Usuario"
        rows = self.buscar(query)
        if not rows:
            return None
        return [User(**row) for row in rows]

    def buscar_id(self, user_id):
        user_id = (user_id,)
        query = "SELECT id_usuario, nome, email, perfil FROM Usuario WHERE id_usuario = %s"
        rows = self.buscar(query, user_id)
        if not rows:
            return None
        return User(**rows[0])  # agora rows[0] contém todos os campos


    def buscar_usuario(self, user_name):
        user_name = (f"%{user_name}%",)
        query = "SELECT id_usuario, nome, email, perfil FROM Usuario WHERE nome LIKE %s"
        rows = self.buscar(query, user_name)
        if not rows:
            return None
        return [User(**row) for row in rows]


