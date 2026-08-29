# == Menu interactivo v0.0.2 ==

nombre = ""
edad = 0
altura = 0.0
peso = 0

def bienvenida():
    global nombre                                                                                   #En la version 0.0.2 se agrego la funcion "global"
    nombre = input('Ingresa tu nombre: ')
    print('Hola', nombre, 'bienvenido al menu interactivo v0.0.2')
    print('Este es un prototipo de menu interactivo que te permite realizar diferentes acciones')

def mostrar_menu():
    print('Menu de Opciones:')
    print('1. Ingresar datos personales  ')
    print('2. Calcular IMC')
    print('3. Salir')

def ingresar_datos():
    global edad, altura, peso                                                                       #Cambiar la funcion "global" por "return" en la version 0.0.3
    edad = int(input('Ingresa tu edad: '))                                                          #Agregar funciones para que en caso de que ingresen datos incorrectos 
    altura = float(input('Ingresa tu altura: '))                                                    #se les pida que ingresen nuevamente los datos
    peso = int(input('Ingrese tu peso: '))
    print('Datos ingresados correctamente')

def calcular_imc():
    if altura <= 0:
        print('Error: La altura tiene que ser mayor a 0.')
        print('Por favor ingresa tus datos primero.')
    elif peso <= 0:
        print('Error: El peso tiene que ser mayor a 0.')
        print('Por favor ingresa tus datos primero.')
    elif edad <= 0:
        print('Error: La edad tiene que ser mayor a 0.')
        print('Por favor ingresa tus datos primero.')
    else:
        imc = peso / (altura ** 2)
        print(nombre, edad, 'Tu IMC es:', round(imc, 1))
        print('Clasificación segun la OMS:')
        if imc < 18.5:                                                                              #Para el imc es mejor empezar por el dato mas bajo y luego ir subiendo
            print('Flaco')                                                                          #ya que si el imc es 17.5, no entraria en ninguna condicion y no se mostraria nada
        elif imc < 24.9:                                                                            #ademas de que si el imc es 17.5, entraria en la condición de "imc < 24.9" 
            print('Peso normal')                                                                    #y se mostraria "peso normal" en lugar de "flaco" que es lo correcto.
        elif imc <= 29.9:                                                                            #por eso es mejor empezar por el dato mas bajo y luego ir subiendo
            print('Estas gordito')                                                                  #de 24.9 para arriba tiene que se <= y no solo < ya que si el imc es 24.9, entraria en la condición 
        else:                                                                                       #de "imc < 29.9" y se modraria "Estas gordito" en lugar de "Peso normal" que es lo correcto.
            print('Gordito teton')

def salir():
    print('Gracias por usar el menu interactivo v0.0.2')
    print('Hasta luego', nombre, '!')

def main ():
    bienvenida()
    while True:
        mostrar_menu()
        opcion = int(input('Selecciona una opción: '))
        if opcion == 1:
            ingresar_datos()
        elif opcion == 2:
            calcular_imc()
        elif opcion == 3:
            salir()
            break
        else:
            print('Opción no valida')
            print('Por favor ingresa una opción valida')

if __name__ == "__main__":
    main()



