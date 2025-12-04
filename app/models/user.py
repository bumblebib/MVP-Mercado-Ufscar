from flask_login import UserMixin

class User(UserMixin):
    def __init__(self, id_usuario, nome, email, perfil):
        self.id = id_usuario
        self.nome = nome
        self.email = email
        self.perfil = perfil


    def get_id(self):
        return str(self.id)

    def get_nome(self):
        return self.nome

    def get_email(self):
        return self.email

    def get_perfil(self):
        return self.perfil
