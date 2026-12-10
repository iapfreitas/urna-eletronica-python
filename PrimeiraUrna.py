# Import para limpar a tela
import os

# [ Urna Eletrônica ]

# Contadores de votos
votos_lula = 0
votos_putin = 0
votos_xijinping = 0
votos_murmu = 0

votos_nulos = 0
votos_branco = 0

total_votos = 0

#--------------------------------------#

while True:

    print("\nURNA ELETRÔNICA")
    print("1 - Lula")
    print("2 - Putin")
    print("3 - Xi JinPing")
    print("4 - Murmu")
    print("5 - Voto Nulo")
    print("6 - Voto em Branco")
    print("0 - Encerrar votação")

    voto = int(input("\nDigite o número do seu candidato: "))

    if voto == 0:
        break

    elif voto == 1:
        votos_lula += 1
        total_votos += 1
        os.system("cls")
        print("Voto em Lula registrado com sucesso!")

    elif voto == 2:
        votos_putin += 1
        total_votos += 1
        os.system("cls")
        print("Voto em Putin registrado com sucesso!")

    elif voto == 3:
        votos_xijinping += 1
        total_votos += 1
        os.system("cls")        
        print("Voto em Xi JinPing registrado com sucesso!")

    elif voto == 4:
        votos_murmu += 1
        total_votos += 1
        os.system("cls")
        print("Voto em Murmu registrado com sucesso!")

    elif voto == 5:
        votos_nulos += 1
        total_votos += 1
        os.system("cls")
        print("Voto nulo registrado com sucesso!")

    elif voto == 6:
        votos_branco += 1
        total_votos += 1
        os.system("cls")
        print("Voto em branco registrado com sucesso!")

    else:
        print("Número inválido. Tente novamente.")

# Resultado da votação

print("\nRESULTADOS DA VOTAÇÃO:")

print("\nVotos para Lula:", votos_lula)
print("Votos para Putin:" , votos_putin)
print("Votos para Xi JinPing: ", votos_xijinping)
print("Votos para Murmu: ", votos_murmu)

print("\nVotos nulos:", votos_nulos)
print("Votos em branco:", votos_branco)

print("\nTotal de votos:", total_votos)

# Porcentagem de votos

if total_votos > 0:

    porcentagem_nulos = round((votos_nulos / total_votos) * 100)
    porcentagem_branco = round((votos_branco / total_votos) * 100)

else:
    porcentagem_nulos = 0
    porcentagem_branco = 0

print("Votos nulos:", porcentagem_nulos, "%")
print("Votos em branco:", porcentagem_branco, "%")

# Contagem para vencedor

if total_votos == 0:
    print("\nNenhum voto foi registrado.")

else:
# Descobre apenas qual foi a maior quantidade de votos
    mais_votos = votos_lula

    if votos_putin > mais_votos:
        mais_votos = votos_putin

    if votos_xijinping > mais_votos:
        mais_votos = votos_xijinping

    if votos_murmu > mais_votos:
        mais_votos = votos_murmu

# Verifica se ninguém pontuou ou quem atingiu a pontuação máxima
    if mais_votos == 0:
        print("\nNenhum candidato recebeu votos.")

    else:
        qtd_vencedores = 0
        nomes_vencedores = ""

        if votos_lula == mais_votos:
            qtd_vencedores += 1
            nomes_vencedores += "Lula "

        if votos_putin == mais_votos:
            qtd_vencedores += 1
            nomes_vencedores += "Putin "

        if votos_xijinping == mais_votos:
            qtd_vencedores += 1
            nomes_vencedores += "Xi JinPing "

        if votos_murmu == mais_votos:
            qtd_vencedores += 1
            nomes_vencedores += "Murmu "

# Exibe o resultado conforme a quantidade de vencedores
    if qtd_vencedores == 1:
        print("\nCandidato eleito à Presidência:", nomes_vencedores)
        print("Quantidade de votos:", mais_votos)

    else:
        print("\nHouve empate entre os candidatos:", nomes_vencedores)
        print("Quantidade de votos de cada:", mais_votos)
