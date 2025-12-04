from .BaseRepo import BaseRepo
from app.models.transaction import Transaction

class TransactionRepo(BaseRepo):

    def listar_movimentacoes(self):
        query = "SELECT * FROM Movimentacao ORDER BY data DESC"
        rows = self.buscar(query, None)
        if not rows:
            return None
        return [Transaction(**row) for row in rows]

    def inserir_movimentacao(self, id_produto, qtd, id_usuario, observacao = None):
        """
            Usa a procedure alterar_saldo para fazer entrada, saída ou ajuste no estoque.
            qtd : se a quantidade for positiva é uma entrada, se a quantidade for negativa é saída
            observacao : opcional observacao da movimentacao
        """
        query = 'alterar_saldo'
        dados = (id_produto, qtd, id_usuario, observacao)
        return self.escrever(query, dados)