import random
productos= ['papas', 'coca-cola', 'galletas', 'sanduche', 'doritos']
codigos= ['A1', 'B2', 'C3', 'D4', 'E5']
precios= [5000, 4500, 3000, 10000, 7000]
stock = [2, 4, 5, 10, 3]


while True:
    # mostrar menu
    print('              MENU             ')
    for i in range(len(productos)):g
        print(f'Producto: {productos[i]} | Codigo: {codigos[i]} | Precio: {precios[i]} | Stock: {stock[i]}')
    
    codigo_ingresado = input('\n Ingrese el codigo del producto que desea o escriba "SALIR" para finalizar la interaccion: ').upper()
    if codigo_ingresado == 'SALIR':
        print('Interaccion finalizada')
        break
    elif codigo_ingresado in codigos:
        for i in range(len(codigos)):
            if codigo_ingresado == codigos[i]:
                print(f'Escogiste el producto: {productos[i]}')
                print(f'Precio {precios[i]}')
 
                #comprobar el stock
                if stock[i] > 0:
                    #print(f'stock disponible: {stock[i]}')

                    dinero = int(input('ingrese el dinero: '))
                    if dinero == precios[i]:
                        print('Gracias por su compra')
                        stock[i] -= 1
                    elif dinero > precios[i]:
                        cambio = dinero - precios[i]
                        print('Compra exitosa')
                        print(f'Su cambio es de ${cambio}')
                        stock[i] -=1
                    else:                       
                        print('Dinero insuficiente')
                else:
                    print('Producto agotado, ya no se puede comprar')
    else:
        print('Error al ingresar el codigo \n')            

    
      

