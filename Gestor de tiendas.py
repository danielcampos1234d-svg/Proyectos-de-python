#Gestor de inventario para una tienda gamer🥵
print('=====Bien venido a este gestor de archivos de tu tienda=====')


#Menu de agregar tus productos, ver reportes y salir
productos1 = []
def productos_nuevos(productos):
    print("===Ingrese los productos que desea añadir===")
    producto = input("Nombre del producto que desea añadir:  ")
    while True:
        try:
            precio = int(input('ingrese el precio del producto: '))
            if precio <= 0:
                print('Error: El precio debe ser mayor a 0')
            else:
               break
        except ValueError:
            print('SOLO NUMEROS')
    while True:
        try:
            cantidad = int(input('ingrese la cantidad de productos q tiene de el: '))
            if cantidad <0 :
                print('Error: La cantidad debe ser mayor a 0')
            else:
                break
        except ValueError:
            print('SOLO NUMEROS')            
    cosas = {
        "producto" : producto,
        'precio': precio,
        "cantidad": cantidad
    }
    productos1.append(cosas)

def reportes(tus_productos):
    if len(productos1) == 0:
        print('No hay productos todabia')
    else:          
        while True:
            print('1.total gastado de productos')
            print('2.productos con pocas unidades')
            print('3.productos del mas caro al barato')
            print('4.salir')
            opciones2 = input('seleccione un reporte:')
            if opciones2 == '1':
                total = 0 
                for o in productos1:
                    total += o['precio'] * o['cantidad']
                print(f'tu total invertido es :${total}')    
            elif opciones2 == '2':
                productos_escasos = list(filter(lambda x:x['cantidad']< 5,productos1))
                if len(productos_escasos) == 0:
                    print("No hay productos escasos")
                else:
                    print('productos por agotarse')
                    for p in productos_escasos:
                        print(f"Los productos por agotarse son {p['producto']},{p['cantidad']}")
            elif opciones2 == '3':
                Mas_caro = sorted(productos1,key=lambda x:x['precio'],reverse=True)
                for i in Mas_caro:
                    print(f"Tus productos mas caros son: {i['producto']},{i['precio']} ")   
            else:
                print('==saliendo==')
                break         


while True:
    print("1. agregar productos")
    print('2.ver reportes (consultar tus productos)')
    print('3.salir')

    Opcion = input('ingrea una opcion: ')

    if Opcion =='1':
        productos_nuevos(productos1)
    elif Opcion == '2':
        reportes(productos1)
    elif Opcion == '3':
        print('gracias por usar este programa')
        break
    else:
        print('opcion no valida prueve con 1,2 y 3.')       