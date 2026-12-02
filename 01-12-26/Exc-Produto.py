class Produto:
    def __init__(self,nome,preco,estoque):
        self.__nome = nome
        self.__preco = preco
        self.__estoque = estoque

    def get_nome(self):
        return self.__nome

    def get_preco(self):
        return self.__preco

    def get_estoque(self):
        return self.__estoque

    def set_preco(self,preco):
        if preco >= 0:
            self.__preco = preco
        else:
            print("Preço não pode ser negativo!")

    def set_estoque(self,estoque):
        if estoque >= 0:
            self.__estoque = estoque
        else:
            print("O estoque não pode negativo!")

    def exibir(self):
        print(f"Nome: {self.__nome}")
        print(f"Preço: {self.__preco}")
        print(f"Estoque: {self.__estoque}")

P1 = Produto("Macarrão",21,4)
P2 = Produto("Arroz",24,8)
P3 = Produto("Feijão",27,9)

print(P1.get_nome())
