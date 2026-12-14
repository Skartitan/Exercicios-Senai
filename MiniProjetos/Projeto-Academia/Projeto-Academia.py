turma = []

class Aluno:
    def __init__(self):
        self.__nome = ""
        self.__idade = 0
        self.__peso = 0
        self.__mensalidade = 0
        self.set_nome()
        self.set_idade()
        self.set_peso()
        self.set_mensalidade()

    def get_nome(self):
        return self.__nome

    def get_idade(self):
        return self.__idade

    def get_peso(self):
        return self.__peso

    def get_mensalidade(self):
        return self.__mensalidade

    def set_nome(self):
        nome = input("Digite o nome do aluno: ")
        if len(nome) >= 2 and len(nome) <= 100:
            self.__nome = nome
        else:
            print("O nome deve conter entre 2 e 100 Caracteres!")

    def set_idade(self):
        idade = int(input("Digite a idade do aluno: "))
        if idade >= 14 and idade <= 80:
            self.__idade = idade
        else:
            print("O aluno deve conter entre 14 e 80 anos!")


    def set_peso(self):
        peso = float(input("Digite o peso do aluno: "))
        if peso > 0:
            self.__peso = peso

    def set_mensalidade(self):
        mensalidade = float(input("Digite o valo da mensalidade do aluno: "))
        if mensalidade > 0:
            self.__mensalidade = mensalidade

    def exibir_ficha(self):
        print(f"Nome: {self.__nome}"
              f"Idade: {self.__idade}"
              f"Peso: {self.__peso}"
              f"Mensalidade: {self.__mensalidade}")

    def aplicar_desconto(self):
        desconto = int(input("Digite a porcentagem de Desconto: "))
        if desconto > 0 and desconto <= 50:
            self.__mensalidade *= (1 - desconto / 100)
        else:
            print("O desconto deve ser entre 1 e 50 porcento!")