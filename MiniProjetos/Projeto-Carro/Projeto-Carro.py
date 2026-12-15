class Carro:
    def __init__(self,marca,modelo,velocidade,consumo):
        self.__marca = ""
        self.__modelo = ""
        self.__velocidade = 0.0
        self.__consumo = 0.0
        self.set_marca(marca)
        self.set_modelo(modelo)
        self.set_velocidade(velocidade)
        self.set_consumo(consumo)

    def get_marca(self): return self.__marca
    def get_modelo(self): return self.__modelo
    def get_velocidade(self): return self.__velocidade
    def get_consumo(self): return self.__consumo

    def set_marca(self,marca):
        if len(marca) >= 2 and len(marca) <= 100:
            self.__marca = marca

    def set_modelo(self,modelo):
        if len(modelo) >= 2 and len(modelo) <= 100:
            self.__modelo = modelo

    def set_velocidade(self,velocidade):
        if velocidade != 0:
            print("A velocidade deve inicial deve ser 0!")

    def set_consumo(self,consumo):
        if consumo > 0:
            self.__consumo = consumo

    def acelerar(self,vel):
        if vel > 0:
            self.__velocidade += vel
            print(f"O carro acelerou {vel} e esta a uma velocidade de: {self.__velocidade}(Km/h)")

    def freiar(self,vel):
        if vel > 0:
            self.__velocidade -= vel
            if self.__velocidade < 0:
                self.__velocidade = 0
        print(f"O carro freio {vel} e esta a uma velocidade de: {self.__velocidade}(Km/h)")

    def exibir(self):
        print(f"Marca: {self.__marca}\n"
              f"Modelo: {self.__modelo}\n"
              f"Velocidade: {self.__velocidade}\n"
              f"consumo(Km/L): {self.__consumo}")

class CarroAutomatico(Carro):
    def __init__(self, marca, modelo, velocidade, consumo,marcha):
        super().__init__(marca, modelo, velocidade, consumo)
        self.__marcha = ""
        self.set_marcha(marcha)

    def get_marcha(self): return self.__marcha

    def set_marcha(self,marcha):
        if marcha == "P":
            self.__marcha = marcha 
        else:
            print("A Marcha inicial deve ser (P)")

    def trocar_marcha(self,troca):
        if troca == "D":
            self.__marcha = "D"
        elif troca == "N":
            self.__marcha = "N"
        if self.__velocidade == 0 and troca == "P":
            self.__marcha = "P"
        elif self.__velocidade == 0 and troca == "R":
            self.__marcha = "R"

    def set_consumo(self,consumo):
        super().set_consumo(consumo)
        self._Carro__consumo *= 1.20


    def exibir(self):
        super().exibir()
        print(f"Marcha: {self.__marcha}")

c = Carro("Gol","Quadrado",0,200)
print("-" * 80)
c.exibir()
print("-" * 80)
c.acelerar(250)
print("-" * 80)
c.freiar(140)
print("-" * 80)
ca = CarroAutomatico("Gol","Automatico",0,100,"P")
ca.exibir()
