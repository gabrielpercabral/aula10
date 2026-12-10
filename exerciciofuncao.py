# Declaração de função
def calcular_soma(num1, num2):
    resultado = num1 + num2

    return resultado

# Criação da lista para salvar as somas
resultados = []

# Repetição FOR para fazer as chamadas da função
for i in range(3):
    # Chamada da função passando seus parâmetros(valores)
    resultado = calcular_soma(int(input(f"Digite o primeiro valor do {i+1}º par: ")),
                      int(input(f"Digite o segundo valor do {i+1}º par:  ")))
    # Cada resultado é salvo na lista
    resultados.append(resultado)

# Repetição FOR para printar cada resultado utilizando a LISTA
for i in range(3):
    print(f"O valor dos resultados do {i+1}° par é: {resultados[i]}")