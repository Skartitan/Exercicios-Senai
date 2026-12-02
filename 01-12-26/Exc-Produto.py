class Produto:
    def __init__(self,nome,preco,estoque):
        self.__nome = nome
        self.__preco = []
        self.__estoque = []
        self.set_preco(preco)
        self.set_estoque(estoque)

    #Puxa algum atributo em especifico
    def get_nome(self):
        return self.__nome

    def get_preco(self):
        return self.__preco

    def get_estoque(self):
        return self.__estoque
    #
    
    #Muda o preço de um produto
    def set_preco(self,preco):
        if preco >= 0:
            self.__preco = preco
        else:
            print("Preço não pode ser negativo!")

    #Muda o estoque de um produto
    def set_estoque(self,estoque):
        if estoque >= 0:
            self.__estoque = estoque
        else:
            print("O estoque não pode negativo!")

    def exibir(self): #Exibe todos os atributos de um produto
        print(f"Nome: {self.__nome}")
        print(f"Preço: {self.__preco}")
        print(f"Estoque: {self.__estoque}")

produtos = [] #Salva os produtos cadastrados em um vetor

while True:
    #Te da as opções disponiveis
    op = int(input("1 - Cadastrar item\n" \
                   "0 - Sair\n"
               "Digite a opção que deseja: "))

    if op == 1:
        n = input("Digite o nome do item: ")
        p = int(input("Digite o preço do item: "))
        est = int(input("Digite a quantidade do estoque: "))
        produtos.append(Produto(n,p,est))

    elif op == 0:
        break