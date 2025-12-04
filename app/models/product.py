class Product:
    def __init__(self, id_produto, nome, categoria, validade, saldo, status, preco):
        self.id_produto = id_produto
        self.nome = nome
        self.categoria = categoria
        self.validade = validade
        self.saldo = saldo
        self.status = status
        self.preco = preco

    def get_id_produto(self):
        return self.id_produto
    def get_nome(self):
        return self.nome
    def get_categoria(self):
        return self.categoria
    def get_validade(self):
        return self.validade
    def get_saldo(self):
        return self.saldo
    def get_status(self):
        return self.status
    def get_preco(self):
        return self.preco