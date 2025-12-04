class Transaction:
    def __init__(self, id_movimentacao, id_produto, id_usuario, tipo, valor_total, data, quantidade, observacao):
        self.id = id_movimentacao
        self.id_produto = id_produto
        self.id_usuario = id_usuario
        self.tipo = tipo
        self.valor_total = valor_total
        self.data = data
        self.quantidade = quantidade
        self.observacao = observacao

    def get_id_movimentacao(self):
        return self.id

    def get_id_produto(self):
        return self.id_produto

    def get_id_usuario(self):
        return self.id_usuario

    def get_tipo(self):
        return self.tipo

    def get_valor_total(self):
        return self.valor_total

    def get_data(self):
        return self.data

    def get_quantidade(self):
        return self.quantidade

    def get_observacao(self):
        return self.observacao

