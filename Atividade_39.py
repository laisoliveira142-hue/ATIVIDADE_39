# Sistema de Pedidos Online
# Peça o valor total do pedido e o método de entrega: "retirada" ou "entrega".

# Se for entrega e o valor for menor que R$ 50, cobre taxa de R$ 10.

# Caso contrário, o frete é grátis.
# Mostre o valor final a pagar.
valor = float(input("insira o valor total: "))
entrega = str(input("Insira o metodo de entrega: "))
valor_entrega = valor+10
if valor < 50:
    if entrega == "entrega":
        print(valor_entrega)
if valor > 50:
    if entrega == "entrega":
        print(valor, "Frete gratis")
if entrega == "retirada":
    print(valor)