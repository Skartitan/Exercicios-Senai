class Aluno:
    def __init__(self,nome,idade,peso,mensalidade):
        self.__nome = nome
        self.__idade = idade
        self.__peso = peso
        self.__mensalidade = mensalidade

    def get_nome(self):
        return self.__nome

    def get_peso(self):
        return self.__peso

    def get_mensalidade(self):
        return self.__mensalidade

    def set_nome(self):
        n = input("Digite o nome do aluno: ")
        i = int(input())