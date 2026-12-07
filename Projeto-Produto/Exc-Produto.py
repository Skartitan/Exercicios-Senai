from datetime import date

class Produto: #NÃO FAÇO A MENOR IDEIA PQ PRECISA FICAR ASSIM, MAS NAO MEXE NESSA POHAAAAAAAAAAAAAAAAAAAAAAAAA, Talvez seja pq eu defino la embaixo e nao aq
    def __init__(self,nome,preco,estoque):
        self.__nome = nome
        self.__preco = preco
        self.__estoque = estoque

    #Puxa algum atributo em especifico, FINALMENTE ENTENDI COMO FUNFA ISSO, FORA DA FUNÇÂO USO ESSA BUDEGA QUE PENSEI QUE ERA INUTIL
    def get_nome(self):
        return self.__nome

    def get_preco(self):
        return self.__preco

    def get_estoque(self):
        return self.__estoque
    #
    
    #Muda o preço de um produto, KARALHOOOOOOOOOOOOOOOOOOOOOOOOOOOOOO
    def set_preco(self):
            mud = float(input("Digite o preço que deseja colocar: "))
            if mud >= 0:
                d = input(f"Tem certeza que deseja alterar {mud}? (-s- para confirmar)")
                if d == "s":
                    self.__preco = mud
                    print(f"O novo valor do produto é: {self.__preco:.2f}") 
                else:
                    print("O preço não foi alterado!")
            else:
                print("Preço não pode ser negativo!")

    #Muda o estoque de um produto
    def set_estoque(self):
        mud = int(input("Digite a quantidade do estoque que deseja colocar: "))
        if mud >= 0:
            d = input(f"Tem certeza que deseja alterar o estoque para {mud}? (-s- para confirmar)")
            if d == "s":
                self.__estoque = mud
                print(f"O novo estoque do produto é: {self.__estoque}")
            else:
                print(f"O Estoque não foi alterado!")
        else:
            print("O estoque não pode negativo!")

    #Exibe todos os atributos de um produto
    def exibir(self): 
        print(f"Nome: {self.__nome}")
        print(f"Preço: {self.__preco:.2f}")
        print(f"Estoque: {self.__estoque}")

    #Aplica Desconto no produto desejado
    def desconto(self):
        des = float(input("Digite o desconto que deseja: "))
        if des >= 0 and des <= 100:
                d = input(f"Tem certeza que deseja aplicar {des}% de desconto? (-s- para confirmar)")
                if d == "s":
                    precoD = self.__preco *(des / 100)
                    self.__preco -= precoD
                    print(f"Desconto de {des}% Aplicado!")
                else:
                    print("Desconto não aplicado!")
        else:
            print("Digite um valor válido para o desconto!")

#Classe com herança
class ProdutoPerecivel(Produto):
    def __init__(self, nome, preco, estoque,data_validade):
        super().__init__(nome, preco, estoque)
        self.__validade = data_validade

    #Puxa a data de validade
    def get_data_validade(self):
        return self.__validade

    #Muda a data de validade
    def set_data_validade(self,data):
        if isinstance(data, date):
            self.__validade = data
        else:
            print("validade deve ser um objeto date(aaaa,mm,dd)")

    def esta_vencido(self):

        return date.today() > self.__validade

    def exibir(self):
        super().exibir()
        print(f"Validade: {self.__validade}")
        if self.esta_vencido():
            print("Produto Vencido!")
        else:
            print("Produto dentro do prazo.")

class ProdutoEletronico(Produto):
    def __init__(self, nome, preco, estoque,garantia_meses):
        super().__init__(nome, preco, estoque)
        self.__garantia = garantia_meses

    def get_garantia_meses(self):
        return self.__garantia

    def set_garantia_meses(self,data):
        if isinstance(data, date):
            self.__garantia = data
        else:
            print("garantia deve ser um objeto date(aaaa,mm,dd)")

    def exibir(self):
        super().exibir()
        print(f"Garantia: {self.__garantia}")      

produtos = [] #Cria um vetor para os produtos

while True:
    #Te da as opções disponiveis
    print("-" * 20)
    op = int(input("1 - Cadastrar Produto\n" \
                "2 - Mudar preço\n"
                "3 - Mudar estoque\n"
                "4 - Mostrar produtos\n"
                "5 - Aplicar Desconto\n"
                "0 - Sair\n"
            "Digite a opção que deseja: "))
    print("-" * 20)

    #So adiciona novos produtos, nem tão simples
    if op == 1:
        opp = int(input("1 - Produto\n" 
                    "2 - Perecivel\n" 
                    "3 - Eletronico\n"
                    "Digite o tipo de Produto que deseja cadastrar: \n"))
        
        n = input("Digite o nome do item: ")
        p = float(input("Digite o preço do item: "))
        est = int(input("Digite a quantidade do estoque: "))
        if len(n) >= 2 and len(n) <= 100 and p >= 0 and est >= 0:
            if opp == 1:
                    produtos.append(Produto(n,p,est))            
            elif opp == 2:
                a = int(input("Digite o ano do fim da garantia: "))
                m = int(input("Digite o mes do fim da garantia: "))
                d = int(input("Digite o dia do fim da garantia: "))
                g = date(a,m,d)
                produtos.append(ProdutoPerecivel(n,p,est,g))

            elif opp == 3:
                a = int(input("Digite o ano do fim da garantia: "))
                m = int(input("Digite o mes do fim da garantia: "))
                d = int(input("Digite o dia do fim da garantia: "))
                g = date(a,m,d)
                produtos.append(ProdutoEletronico(n,p,est,g))
   
    elif op == 2:
        if len(produtos) >= 1:
            p = input("Digite o nome do produto que deseja fazer a mudança: ")
            print("-" * 20)   
            for i in produtos: 
                if i.get_nome() == p:
                    i.set_preco()
                    break
            else:
                print("Digite o nome de um produto cadastrado!")
        else:
            print("Não há produtos cadastrados!")

    #Muda o estoque do produto através do nome
    elif op == 3:
        if len(produtos) >= 1:
            p = input("Digite o nome do produto que deseja fazer a mudança: ")
            print("-" * 20)
            for i in produtos:
                if i.get_nome() == p:
                    i.set_estoque()
                    break
            else:
                print("Digite o nome de um produto cadastrado!")
        else:
            print("Não há produtos cadastrados!")


    #Exibi a lista de produtos cadastrados
    elif op == 4:
        if len(produtos) >= 1:
            for i in produtos:
                i.exibir()
        else:
            print("Não há produtos cadastrados!")

    elif op == 5:
        if len(produtos) >= 1:
            p = input("Digite o nome do produto que deseja aplicar o desconto: ")
            print("-" * 20)
            for i in produtos:
                if i.get_nome() == p:
                    i.desconto()
                    break
            else:
                print("Digite o nome de um produto cadastrado!")

    elif op == 0:
        break

    else:
        print("Digite uma opção Válida!")