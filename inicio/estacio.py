escolha = input ("Escolha uma opção de função de 1 ou 2:")
if escolha == "1":
    def func1(x):
        return x + 1
    s = func1(10)

else:
    def func2(x)
        return x + 2
    s = func2(10)

def calcula_imc (peso, altura):
    return peso * 100 / (altura * 2)

peso = eval(input("Digite o peso em centímetros:"))
altura = eval(input("Digite a altura em centímetros:"))
calcula_imc (peso, altura)
imc = calcula_imc (peso, altura)
print ("IMC = ",imc)
