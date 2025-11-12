

# # print->imrpime algo na tela
# print("Bom dia")


# # variaveis 
# nome = "Vini"
# inteiro = 16
# dinheiro = 4.50

# booleana = True # ou False - Falso

# print(booleana)

# # ler alguma infromaçao - input 
# nome = input("Informe um nome: ")

# # bibliotecas -  importar um conjunto de codigo proto
# import os 

# # funçoes - trecho de codigo que pode ser reutilizado 

# # def NOME():
# def boas_vindas():
#     print("Seja bem-vindo")
#     print("Esta é a minha função")
    
# boas_vindas()
# boas_vindas()
# boas_vindas()
# boas_vindas()
# boas_vindas()

# # uma funçaão pode recebr informçoes (parametros/argumentos)
# # dar boas vindas com o nome da pessoa 
# def boas_vindas(algum_nome, algum_sobrenome):
#     print("Seja bem vindo,", algum_nome, algum_sobrenome)
    
# sobrenome = input("Informe seu sobrenome: ")

# boas_vindas("vini", "Santos")
# boas_vindas(nome, sobrenome)

# # funçao que recebe dois numeros e mostra a soma deles
# numero1 = float(input("informe o numero 1: "))
# numero2 = float(input("Infrome o numero 2: "))

# def somar(algum_numero1, algum_numero2):
#     print("O resultado da soma é:", algum_numero1 + algum_numero2)
    
# somar(numero1, numero2)    

# def subtrair(algum_numero, algum_numero):
#     print("O resultado da subtração é:", algum_numero - algumnumero2)

try:
    numero1 = int(input("Informe o numero1: "))
    numero2 = int(input("Infrome o numero2: "))
# except ValueError:
#     print("Deu ruim!")
except Exception as e:
    print("Deu muito ruim!")    

# exception - exceçoes

# metodo principal
def main():
    print("Principal")

if __name__ == '__main__':
    main()