# Chamada da função com parâmetros (valores que virão do código principal)
def somar_numeros(num1, num2):
    resultado = num1 + num2
    # Retorno do valor para o código principal poder utilizar
    return resultado

# Chamada da função passando os valores para os parâmetros (OBRIGATÓRIO quando a função possui parâmetros)
total = somar_numeros(float(input("Digite o primeiro valor: ")),
                      (float(input("Digite o segundo valor: "))))

print(f"O valor da soma dos dois números é: {total}")