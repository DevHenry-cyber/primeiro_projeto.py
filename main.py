print("### CALCULADORA DE JUROS COMPOSTOS ###")

nome = input("Digite seu nome completo: ")
print(f"Olá {nome}, seja muito bem-vindo à sua calculadora de juros compostos! Vamos cuidar da sua aposentadoria.")

dinheiro_inicial = int(input("Diga quanto você quer investir: "))
tempo = int(input("Quantos meses você quer investir: "))
taxa = float(input("Qual a taxa mensal de retorno do seu investimento: "))
aporte = int(input("Quanto você consegue aportar por mês?: "))
salario_desejado = int(input("Qual salário mensal você deseja receber ao se aposentar: "))

tempo_decorrido = 0

while tempo_decorrido < tempo:

    if tempo_decorrido == 0:
        montante = dinheiro_inicial * (1 + taxa) ** 1
        montante = round(montante, 2)
        tempo_decorrido = tempo_decorrido + 1

    else:
        montante = (montante + aporte) * (1 + taxa) ** 1
        montante = round(montante, 2)
        tempo_decorrido = tempo_decorrido + 1

print("---------------------------------------------------")

print(f"Parabéns {nome}, ao final você terá: {montante}")

salario_mensal = montante * taxa
salario_mensal = round(salario_mensal, 2)

if salario_mensal >= salario_desejado:
    print(f"Parabéns! Você pode se aposentar tranquilamente, seu salário mensal será de: R${salario_mensal}")

elif salario_mensal < salario_desejado:
    print(f"Infelizmente se aposentar agora não será possível... Seu salário mensal é de: R${salario_mensal}")
