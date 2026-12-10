from datetime import date

##########################
#PROBLEMAS NAO RESOLVIDOS#
##########################
# Sempre que da erro em algum dos set, ele fala o erro e continua setando os outros deixando o campo em vazio

##########################

def set_data(): #Função caso eu precisa adicionar uma data
    a = int(input("Digite o ano do fim da garantia: "))
    m = int(input("Digite o mes do fim da garantia: "))
    d = int(input("Digite o dia do fim da garantia: "))
    g = date(a,m,d)
    return g



class Produto:
    def __init__(self):
        self.__nome = ""
        self.__preco = 0
        self.__estoque = 0
        self.set_nome()
        self.set_preco()
        self.set_estoque()

    #Puxa algum atributo em especifico
    def get_nome(self):
        return self.__nome

    def get_preco(self):
        return self.__preco

    def get_estoque(self):
        return self.__estoque


    #Seta o nome do produto
    def set_nome(self):
        n = input("Digite o nome do produto: ")
        if len(n) >= 2 and len(n) <= 100:
            self.__nome = n
        else:
            print("O Produto precisa ter entre 2 e 100 Caracteres!")
            
    #Seta o preço do produto
    def set_preco(self):
        p = float(input("Digite o preço do produto: "))
        if p >= 0:
            self.__preco = p
        else:
            print("O Preço deve ser acima ou igual a 0!")

    #Seta o estoque do produto
    def set_estoque(self):
        est = int(input("Digite a quantidade do estoque:"))
        if est >= 0:
            self.__estoque = est
        else:
            print("O estoque deve ser acima ou igual a 0!")
             
             













    #Exibe todos os atributos de um produto
    def exibir(self): 
        print("-" * 80)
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






class ProdutoPerecivel(Produto):
    def __init__(self):
        super().__init__()
        self.__validade = date
        self.set_data_validade()




    #Puxa a data de validade
    def get_data_validade(self):
        return self.__validade



    #Seta a data de validade
    def set_data_validade(self):
        data = set_data()
        if isinstance(data,date):
            self.__validade = data
        else:
            print("validade deve ser um objeto date(aaaa,mm,dd)")



    def esta_vencido(self):
        return date.today() > self.__validade

    def exibir(self):
        super().exibir()
        print(f"Validade: {self.__validade}")








class ProdutoEletronico(Produto):
    def __init__(self):
        super().__init__()
        self.__garantia = date
        self.set_garantia_meses()

    def get_garantia_meses(self):
        return self.__garantia

    def esta_vencida(self):
        return date.today() > self.__garantia

    def set_garantia_meses(self):
        data = set_data()
        if isinstance(data,date):
            self.__garantia = data
        else:
            print("garantia deve ser um objeto date(aaaa,mm,dd)")

    def exibir(self):
        super().exibir()
        print(f"Garantia: {self.__garantia}")









produtos = [] #Cria um vetor para os produtos

while True:
    print("-" * 20) 
    #Te da as opções disponiveis
    op = int(input("1 - Cadastrar Produto\n" \
                "2 - Mudar preço\n"
                "3 - Mudar estoque\n"
                "4 - Mostrar produtos\n"
                "5 - Aplicar Desconto\n"
                "0 - Sair\n"
            "Digite a opção que deseja: "))
    print("-" * 20)














    if op == 1: #Define o tipo de produto que deseja cadastrar
        opp = int(input("1 - Produto\n" 
                    "2 - Perecivel\n" 
                    "3 - Eletronico\n"
                    "Digite o tipo de Produto que deseja cadastrar: \n"))

        


        if opp == 1:
                produtos.append(Produto())            




        elif opp == 2:
                produtos.append(ProdutoPerecivel())




        elif opp == 3:
                produtos.append(ProdutoEletronico())

    if op == 2:
        if len(produtos) >= 1:
            for i in produtos:
                print(f"{i.get_nome()}")
            busca = input("Digite o nome do produto que deseja:")
            for i in produtos:
                if busca == i.get_nome():
                    i.set_preco()
                    
    if op == 3:
        if len(produtos) >= 1:
            for i in produtos:
                print(f"{i.get_nome()}")
            busca = input("Digite o nome do produto que deseja:")
            for i in produtos:
                if busca == i.get_nome():
                    i.set_estoque()





    if op == 4:
        if len(produtos) >= 1:
            for i in produtos:
                i.exibir()
        else:
            print("Não há produtos cadastrados!")