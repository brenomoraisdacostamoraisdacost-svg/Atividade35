# O usuário informa sua categoria de cliente (bronze, prata, ouro, diamante) e o valor da compra.
# Bronze: sem desconto
# Prata: 5%
# Ouro: 10%
# Diamante: 15%
# Calcule e mostre o valor final com desconto.

categoria = str(input("IDigite sua categoria: "))
valor = float(input("Digite o valor da compra "))
if categoria == "Bronze":
    desconto = 0
elif categoria == "Prata":
    desconto = 0.05
elif categoria == "Ouro":
    desconto = 0.10
elif categoria == "Diamante":
    desconto = 0.15
valor_final = valor - (valor*desconto) 
print(f"O valor final(desconto): {valor_final:.2f}")