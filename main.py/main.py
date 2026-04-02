# Projeto Food Delivery
# Autor: Luiz (903119)
# Curso: ADS - 1º semestre

# Simulação simples de pedidos de comida

# Lista de opções disponíveis
menu = {
    1: "Pizza",
    2: "Hamburguer",
    3: "Sushi",
    4: "Salada"
}

print("=== Bem-vindo ao Food Delivery ===")
print("Cardápio:")

# Mostrar opções
for codigo, prato in menu.items():
    print(f"{codigo} - {prato}")

# Escolha do usuário
opcao = int(input("Digite o número do prato desejado: "))

if opcao in menu:
    print(f"Você escolheu: {menu[opcao]}")
    print("Pedido realizado com sucesso!")
else:
    print("Opção inválida. Tente novamente.")

