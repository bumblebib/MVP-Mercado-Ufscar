from flask_login import login_user, logout_user

from app.repositories.user_repository import UserRepo

class UserController:
    def __init__(self):
        self.user_repo = UserRepo()

    def autenticar(self, email, senha):
        user = self.user_repo.verificar_usuario(email, senha)
        if not user:
            return None
        return user[0]

    def login(self, user):
        login_user(user, remember=True)

    def logout(self):
        logout_user()

    def listar_usuarios(self):
        return self.user_repo.listar_usuarios()

    def get_user_id(self, user_id):
        return self.user_repo.buscar_id(user_id)

    def buscar_por_nome(self, nome):
        return self.user_repo.buscar_usuario(nome)