# O código a seguir é referente ao cálculo do peso de mais de um peixe informado pelo pescador, o quanto ele quiser.
def calcular_multa(peso):
    valor_multa = (peso - limite) * multa
    return valor_multa

limite = 100
multa = 4.00

somaPeixe = 0

while True:
    peso = float(input("Digite o peso do peixe em kG (apenas digite 0 caso queira encerrar.): "))
    somaPeixe += peso
    print(f"O peso atual é: {somaPeixe}")
    if peso == 0:
        break

if somaPeixe > limite:
    print("Limite excedido!")
    print(f"Valor da multa: {calcular_multa(somaPeixe):.2f}")
else:
    print("Tudo certo, nenhuma multa a pagar.")