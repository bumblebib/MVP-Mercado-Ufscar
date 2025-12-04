from .BaseRepo import BaseRepo
from app.models.product import Product

class ProductRepo(BaseRepo):

    def listar_produtos(self):
        query = "SELECT id_produto, nome, categoria, validade, saldo, status, preco FROM Produto ORDER BY nome"
        rows = self.buscar(query, None)
        if not rows:
            return None
        return [Product(**row) for row in rows]


    def listar_data_validade(self):
        query = "SELECT id_produto, nome, categoria, validade, saldo, status, preco FROM Produto ORDER BY validade"
        rows = self.buscar(query, None)
        if not rows:
            return None
        return [Product(**row) for row in rows]

    def buscar_produto(self, nomeProduto):
        query = "SELECT id_produto, nome, categoria, validade, saldo, status, preco FROM Produto WHERE nome LIKE %s"
        dados = (f"%{nomeProduto}%",)
        rows = self.buscar(query, dados)
        if not rows:
            return None
        return [Product(**row) for row in rows]