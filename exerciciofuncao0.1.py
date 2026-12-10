def calcular_multa(peso):
    valor_multa = (peso - limite) * multa
    return valor_multa

limite = 100
multa = 4.00

peso = float(input("Digite o peso do peixe em kG: "))

if peso > limite:
    print("Limite excedido!")
    print(f"Valor da multa: {calcular_multa(peso):.2f}")
else:
    print("Tudo certo, nenhuma multa a pagar.")