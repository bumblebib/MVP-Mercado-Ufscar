import unittest
from app.repositories.user_repository import UserRepo

class TestUserRepository(unittest.TestCase):

    def setUp(self):
        self.repo = UserRepo()


    def test_login(self):
        # testa se consegue realizar o login com um usuario e senha
        email = "ana.souza@email.com"
        password = "senha123"
        print("\n----- teste de Login com usuario valido -----")
        result = self.repo.verificar_usuario(email, password)
        self.assertIsInstance(result, list)
        print(f"Login realizado para usuario com o id {result.pop(0).get_id()}")

    def testar_falha_login(self):
        # teste de login com usuario inválido, deve retornar falso
        print("\n----- teste de Login com usuario inválido -----")
        result = self.repo.verificar_usuario("", "")
        self.assertFalse(result)
        print("Não é possível fazer login com usuário inválido. ")

    def testar_buscar_perfil(self):
        #teste de buscar o tipo de perfil do usuário
        id = 1
        print("\n----- teste para verificar o perfil do usuario -----")
        result = self.repo.verificar_perfil(id)
        self.assertIsInstance(result, str)
        print(f"Perfil encontrado: {result}")

    def test_buscar_usuario_nome(self):
        nome = "Ana"
        print("\n ------- teste para encontrar usuário com um nome -----------")
        result = self.repo.buscar_usuario(nome)
        self.assertIsInstance(result, list)
        print(f"Usuário encontrado com nome: {result.pop(0).get_nome()}")