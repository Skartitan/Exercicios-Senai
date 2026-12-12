from datetime import date

##########################
#PROBLEMAS NAO RESOLVIDOS#
##########################
# Sempre que da erro em algum dos set, ele fala o erro e continua setando os outros deixando o campo em vazio

##########################

produtos = [] #Cria um vetor para os produtos

def set_data(): #Função caso eu precisa adicionar uma data
    a = int(input("Digite o ano do fim da garantia: "))
    m = int(input("Digite o mes do fim da garantia: "))
    d = int(input("Digite o dia do fim da garantia: "))
    g = date(a,m,d)
    return g

def busca_produto():
    for i in produtos:
        print(f"{i.get_nome()}")
    busca = input("Digite o nome do produto que deseja:")
    for i,p in enumerate(produtos):
        if p.get_nome() == busca: 
            return i

def escolha_Tipo():
    opp = int(input(  "1 - Produto\n" 
                "2 - Perecivel\n" 
                "3 - Eletronico\n" 
                "4 - Digital\n" 
                "5 - Alimenticio\n" 
                "6 - Organico\n" 
                "Digite o tipo de Produto que deseja cadastrar: \n"))
    return opp

class Produto:
    def __init__(self):
        self.__nome = ""
        self.__preco = 0
        self.__estoque = 0
        self.set_nome()
        self.set_preco()
        self.set_estoque()

    def get_nome(self):
        return self.__nome

    def get_preco(self):
        return self.__preco

    def get_estoque(self):
        return self.__estoque
    
    def set_nome(self):
        n = input("Digite o nome do produto: ")
        if len(n) >= 2 and len(n) <= 100:
            self.__nome = n
        else:
            print("O Produto precisa ter entre 2 e 100 Caracteres!")
            
    def set_preco(self):
        p = float(input("Digite o preço do produto: "))
        if p >= 0:
            self.__preco = p
        else:
            print("O Preço deve ser acima ou igual a 0!")

    def set_estoque(self):
        est = int(input("Digite a quantidade do estoque:"))
        if est >= 0:
            self.__estoque = est
        else:
            print("O estoque deve ser acima ou igual a 0!")

    def exibir(self): 
        print("-" * 80)
        print(f"Nome: {self.__nome}")
        print(f"Preço: {self.__preco:.2f}")
        print(f"Estoque: {self.__estoque}")

    def desconto(self):
        des = float(input("Digite o desconto que deseja: "))
        if des >= 0 and des <= 100:
                    precoD = self.__preco *(des / 100)
                    self.__preco -= precoD
        else:
            print("Digite um valor válido para o desconto!")

    def Atualizar_At(self):
        At = int(input("1 - Nome\n" 
            "2 - Preço\n" 
            "3 - Estoque\n" 
            "Digite o Atributo que deseja alterar: "))
        self.escolha_At(At)

    def escolha_At(self,At):
        if At == 1:
            self.set_nome()
        elif At == 2:
            self.set_preco()
        elif At == 3:
            self.set_estoque()

class ProdutoPerecivel(Produto):
    def __init__(self):
        super().__init__()
        self.__validade = date
        self.set_data_validade()

    def get_data_validade(self):
        return self.__validade
    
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

    def Atualizar_At(self):
        At = int(input("1 - Nome\n" 
            "2 - Preço\n" 
            "3 - Estoque\n" 
            "4 - Validade\n" 
            "Digite o Atributo que deseja alterar: "))
        self.escolha_At(At)

    def escolha_At(self, At):
        super().escolha_At(At)
        if  At == 4:
            self.set_data_validade()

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

    def Atualizar_At(self):
        At = int(input("1 - Nome\n" 
            "2 - Preço\n" 
            "3 - Estoque\n" 
            "4 - Garantia\n" 
            "Digite o Atributo que deseja alterar: "))
        self.escolha_At(At)

    def escolha_At(self, At):
        super().escolha_At(At)
        if At == 4:
            self.set_garantia_meses()

class ProdutoDigital(Produto):
    def __init__(self):
        super().__init__()
        self.__formato = ""
        self.__tamanho_mb = 0
        self.set_formato()
        self.set_tamanho()

    def get_formato(self):
        return self.__formato

    def get_tamanho(self):
        return self.__tamanho_mb

    def set_formato(self):
        formato = input("Digite o formato do Produto: ")
        if len(formato) > 0:
            self.__formato = formato
        else:
            print("O Formato deve seguir os exemplos: (PDF - MP4 - EXE)")

    def set_tamanho(self):
        tamanho = int(input("Digite o tamanho do Produto: "))
        if tamanho > 0:
            self.__tamanho_mb = tamanho
        else:
            print("O tamanho deve ser maior que 0!")

    def exibir(self):
        super().exibir()
        print(f"Formato: {self.__formato}")
        print(f"Tamanho Mb: {self.__tamanho_mb}")

    def Atualizar_At(self):
        At = int(input("1 - Nome\n" 
            "2 - Preço\n" 
            "3 - Estoque\n" 
            "4 - Formato\n" 
            "5 - Tamanho\n" 
            "Digite o Atributo que deseja alterar: "))
        self.escolha_At(At)

    def escolha_At(self, At):
        super().escolha_At(At)
        if At == 4:
            self.set_formato()
        if At == 5:
            self.set_tamanho()

class ProdutoAlimenticio(Produto):
    def __init__(self):
        super().__init__()
        self.__calorias_por_porcao = 0
        self.set_calorias()

    def get_calorias(self):
        return self.__calorias_por_porcao

    def set_calorias(self):
        calorias = int(input("Digite a calorias do Produto: "))
        if calorias >= 0:
            self.__calorias_por_porcao = calorias
        else:
            print("A calorias não pode ser abaixo de 0!")

    def exibir(self):
        super().exibir()
        print(f"Calorias: {self.__calorias_por_porcao}")

    def Atualizar_At(self):
        At = int(input("1 - Nome\n" 
            "2 - Preço\n" 
            "3 - Estoque\n" 
            "4 - Calorias\n" 
            "Digite o Atributo que deseja alterar: "))
        self.escolha_At(At)

    def escolha_At(self, At):
        super().escolha_At(At)
        if At == 4:
            self.set_calorias()

class ProdutoOrganico(ProdutoAlimenticio):
    def __init__(self):
        super().__init__()
        self.__certificadora = ""
        self.set_certificadora()

    def get_certificadora(self):
        return self.__certificadora

    def set_certificadora(self):
        cert = input("Digite a certificadora do Produto: ")
        if len(cert) > 0:
            self.__certificadora = cert
        else:
            print("A certificadora deve conter pelo menos 1 caractere!")

    def exibir(self):
        super().exibir()
        print(f"Certificadora: {self.__certificadora}")

    def Atualizar_At(self):
        At = int(input("1 - Nome\n" 
            "2 - Preço\n" 
            "3 - Estoque\n" 
            "4 - Calorias\n" 
            "5 - Certificadora\n" 
            "Digite o Atributo que deseja alterar: "))
        self.escolha_At(At)

    def escolha_At(self, At):
        super().escolha_At(At)
        if At == 5:
            self.set_certificadora()
        
while True:
    print("-" * 80) 
    op = int(input("1 - Cadastrar Produto\n" \
                "2 - Atualizar Produto\n"
                "3 - Aplicar Desconto\n"
                "4 - Mostrar produtos\n"
                "0 - Sair\n"
            "Digite a opção que deseja: "))
    print("-" * 80)

    if op == 1: 
        opp = escolha_Tipo()
        print("-" * 80)

        if opp == 1:
            produtos.append(Produto())            
        elif opp == 2:
            produtos.append(ProdutoPerecivel())
        elif opp == 3:
            produtos.append(ProdutoEletronico())
        elif opp == 4:
            produtos.append(ProdutoDigital())
        elif opp == 5:
            produtos.append(ProdutoAlimenticio())
        elif opp == 6:
            produtos.append(ProdutoOrganico())

    if op == 2:
        if len(produtos) > 0:
            i = busca_produto()
            produtos[i].Atualizar_At()
        else:
            print("-" * 80)
            print("Não há Produtos Cadastrados!")

    if op == 3:
        if len(produtos) > 0:
            i = busca_produto()
            produtos[i].desconto()
        else:
            print("-" * 80)
            print("Não há produtos cadastrado!")

    if op == 4:
        if len(produtos) >= 1:
            for i in produtos:
                i.exibir()
        else:
            print("-" * 80)
            print("Não há produtos cadastrados!")