productos = ["sandia","aguacate","papaya","melon","pera"]
codigo= [11111,22222,33333,44444,55555]
minimo = [9,14,5,10,9]
stock = []

for i in range(len(productos)):
    stock.append(int(input(productos[i] + ": ")))


for i in range(len(productos)):
    if stock[i] < minimo[i]:
        print("Codigo:",codigo[i],"Producto:",productos[i],"toca pedir:", minimo[i]-stock[i],"")
    else:
        print("Codigo:",codigo[i],"Producto:",productos[i] + ": Stock completo (No requiere pedido)")



