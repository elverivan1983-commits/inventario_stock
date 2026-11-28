productos2=[[11111,"sandia",0,9],[22222,"aguacate",0,14],[33333,"papaya",0,5],[44444,"melon",0,10],[55555,"pera",0,9]];

def mostrar_inventario():

    for i in range(len(productos2)):
        productos2[i][2] = int(input(productos2[i][1] + ": "))

    for i in range(len(productos2)):
        if productos2[i][2] < productos2[i][3]:
            pro = productos2[i][3]-productos2[i][2]
            print("Codigo:",productos2[i][0],"Producto:",productos2[i][1],"toca pedir:", pro,"")
        else:
            print("Codigo:",productos2[i][0],"Producto:",productos2[i][1] + ": Stock completo (No requiere pedido)")

mostrar_inventario()


