import os

os.system("cls")

def analisar_numeros():
    numeros = []
    
    print("--- Entrada de Dados ---")
    for i in range(5):
        num = int(input(f"Digite o {i+1}º número: "))
        numeros.append(num)

    qtd_pares = 0
    qtd_impares = 0
    qtd_positivos = 0
    qtd_negativos = 0
    soma_pares = 0
    soma_impares = 0
    
    for num in numeros:
        if num % 2 == 0:
            qtd_pares += 1
            soma_pares += num
        else:
            qtd_impares += 1
            soma_impares += num

        if num > 0:
            qtd_positivos += 1
        elif num < 0:
            qtd_negativos += 1

    quantidade_inserida = len(numeros)
    soma_geral = sum(numeros)
    maior_numero = max(numeros)
    menor_numero = min(numeros)

    media_pares = (soma_pares / qtd_pares) if qtd_pares > 0 else 0
    media_impares = (soma_impares / qtd_impares) if qtd_impares > 0 else 0
    media_geral = soma_geral / quantidade_inserida

    numeros_invertidos = numeros[::-1]

    print("\n--- Estatísticas dos Números ---")
    print(f"Quantidade de números inseridos: {quantidade_inserida}")
    print(f"Quantidade de pares: {qtd_pares}")
    print(f"Quantidade de ímpares: {qtd_impares}")
    print(f"Quantidade de positivos: {qtd_positivos}")
    print(f"Quantidade de negativos: {qtd_negativos}")
    print(f"Maior número: {maior_numero}")
    print(f"Menor número: {menor_numero}")
    print(f"Média de números pares: {media_pares:.2f}")
    print(f"Média de números ímpares: {media_impares:.2f}")
    print(f"Média de todos os números: {media_geral:.2f}")
    print(f"Números lidos na ordem inversa: {numeros_invertidos}")

if __name__ == "__main__":
    analisar_numeros()