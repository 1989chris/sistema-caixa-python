print("=== Sistema de Caixa ===")

total = 0

while True:
    produto = input("Digite o nome do produto (ou 'sair' para finalizar): ")

    if produto.lower() == "sair":
        break

    preco = float(input("Digite o preço do produto: R$ "))
    total += preco

print(f"\nTotal da compra: R$ {total:.2f}")

if total >= 100:
    desconto = total * 0.10
    total_final = total - desconto
    print(f"Desconto aplicado: R$ {desconto:.2f}")
    print(f"Total com desconto: R$ {total_final:.2f}")
else:
    print("Compra finalizada sem desconto.")
