class Aluno:
    def __init__(self):
        self.__nome = ""
        self.__idade = 0
        self.__peso = 0
        self.__mensalidade = 0

    def get_nome(self):
        return self.__nome

    def get_peso(self):
        return self.__peso

    def get_mensalidade(self):
        return self.__mensalidade

    def set_nome(self):
        if len(nome) >= 2 and len(nome) <= 100:
            nome = input("Digite o nome do aluno: ")
