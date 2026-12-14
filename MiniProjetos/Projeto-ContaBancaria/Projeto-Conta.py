class Conta:
    def __init__(self):
        self.__titular = ""
        self.__saldo = 0
        self.set_titular()
        self.set_saldo()

    def get_titular(self):
        return self.__titular

    def get_saldo(self):
        return self.__saldo

    def set_titular(self):
        nome = input("Digite o nome do titular da conta:")
        if nome >= 2 and nome <= 100:
            self.__titular = nome
        else:
            print("O nome deve conter entre 2 e 100 Caracteres!")

    def set_saldo(self):
        saldo = float(input("Digite o saldo do titular: "))
        if saldo >= 0:
            self.__saldo = saldo
        else:
            print("O saldo deve ser Positivo!")

    def depositar(self):
        dep = float(input("Digite a quantia que deseja depositar: "))
        if dep > 0:
            self.__saldo += dep
        else: 
            print("O Deposito deve ser maior que 0!")

    def extrato(self):
        print(f"Titular: {self.__titular}"
                f"saldo: {self.__saldo}")

class ContaCorrente(Conta):
    def __init__(self):
        super().__init__()
        self.__limite = 0
        self.set_limite()

    def get_limite(self):
        return self.__limite

    def set_limite(self):
        limite = float(input("Digite o limite do titular: "))
        if limite > 0:
            self.__limite = limite
        else:
            print("Limite deve ser maior que 0!")

    def Sacar(self): 
        saque = float(input("Digite a quantia que deseja sacar: "))
        if saque > 0:
            saque -= self.__saldo
            if saque - self.__limite > 0:
                self.__saldo -= saque
            else:
                print("Limite indisponivel!")
        else:
            print("O valor de saque deve ser acima de 0!")

    def extrato(self):
        super().extrato()
        print(f"Limite: {self.__limite}")

class ContaPoupanca(Conta):
    def __init__(self):
        super().__init__()
        self.__Taxa_rendimento = 0
        self.set_rendimento()

    def get_rendimento(self):
        return self.__Taxa_rendimento

    def set_rendimento(self):
        taxa = float(input("Digite a taxa de rendimento do titular: "))
        if taxa > 0 and taxa <= 5:
            self.__Taxa_rendimento = taxa
        else:
            print("A Taxa deve estar entre 0.1 e 5!")

    def render(self):
        self.__saldo *= (1 + self.__Taxa_rendimento / 100)    

    def extrato(self):
        super().extrato()     
        print(f"Taxa de Rendimento: {self.__taxa_rendimento}")