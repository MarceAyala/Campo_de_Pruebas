# == Menu interactivo v0.0.3==
perfil = {
    "nombre": "",
    "edad": 0,
    "altura": 0.0,
    "peso": 0,
    "genero": "" 
}

def bienvenida():
    perfil ["nombre"] = input('Ingresa tu nombre: ')
    print('Hola', perfil["nombre"], 'bienvenido al menu interactivo v0.0.3')
    print('Este es un prototipo de menu interactivo que te permite realizar diferentes acciones')
    return perfil["nombre"]

def mostrar_menu():
    print('\n======= MENÚ DE OPERACIONES ======= ')
    print('1. Perfil  ')
    print('2. Salud')
    print('3. Objetivos')
    print('4. Diario')
    print('5. Historial')
    print('6. Estadísticas')
    print('7. Configuración')
    print('8. Salir')

def completar_perfil():
    while True:                                                                                     #dominar el uso de bucles while y try-except para validar la entrada del usuario
        try:
            perfil["edad"] = int(input('Ingresa tu edad: '))
            if perfil["edad"] <= 0:
                print('Error: La edad tiene que ser mayor a 0.')
                continue
            break
        except ValueError:
            print('Error: Por favor ingresa un número válido para la edad.')

    while True:
        try:
            perfil["altura"] = float(input('Ingresa tu altura (en metros): '))
            if perfil["altura"] <= 0:
                print('Error: La altura tiene que ser mayor a 0.')
                continue
            break
        except ValueError:
            print('Error: Por favor ingresa un número válido para la altura.')

    while True:
        try:
            perfil["peso"] = int(input('Ingrese tu peso (en kg): '))
            if perfil["peso"] <= 0:
                print('Error: El peso tiene que ser mayor a 0.')
                continue
            break
        except ValueError:
            print('Error: Por favor ingresa un número válido para el peso.')

    while True:
        perfil["genero"] = input('Ingrese tu género (M/F): ').strip().upper()                       #practicar el uso de métodos de cadena como strip() y upper() para limpiar y estandarizar la entrada del usuario
        if perfil["genero"] not in ['M', 'F']:
            print('Error: Por favor ingresa "M" para masculino o "F" para femenino.')
            continue
        break

    print('Datos ingresados correctamente')
    return perfil["edad"], perfil["altura"], perfil["peso"], perfil["genero"]

def menu_salud():
    print('\n======= Menú de Salud ======= ')  
    print('1. Sueño')
    print('2. Alimentación')
    print('3. Ejercicio')
    print('4. IMC')
    print('5. Volver al menú principal')

    while True:
        try: 
            opcion_salud = int(input('Selecciona una opción: '))
            if opcion_salud < 1 or opcion_salud > 5:
                print('Opción no válida. Por favor ingresa una opción válida.')
                continue
            break
        except ValueError:
            print('Error: Por favor ingresa un número válido para la opción.')

    if perfil["edad"] <= 0 or perfil["altura"] <= 0 or perfil["peso"] <= 0 or perfil["genero"] not in ['M', 'F']:               #dominar el uso de operadores lógicos para validar que los datos del perfil 
        print('Error: Por favor ingresa tus datos primero en la opción 1 del menú principal.')                                  #sean correctos antes de permitir el acceso al menú de salud
        return                                                                                                                  #cuidado con la estructura de control, ya que si se usa "or" en lugar de "and", se permitiría el acceso al menú de salud aunque uno de los datos del perfil sea incorrecto
    elif perfil["edad"] > 0 and perfil["altura"] > 0 and perfil["peso"] > 0 and perfil["genero"] in ['M', 'F']:                          
        if opcion_salud == 1:                                                                                                   #usa la funcion if datos_invalidos() return a menu_salud() para que si los datos del perfil son incorrectos, se muestre un mensaje de error y se vuelva al menú de salud
            print('Función de Sueño aún no implementada.')                                                                      #y de paso estructurar mejor el codigo así no se repite el mismo mensaje de error en cada opción del menú de salud
        elif opcion_salud == 2:
            print('Función de Alimentación aún no implementada.')
        elif opcion_salud == 3:
            print('Función de Ejercicio aún no implementada.')
        elif opcion_salud == 4:
            calcular_imc()
        elif opcion_salud == 5:
            return
        else:
            print('Opción no válida. Por favor ingresa una opción válida.')


def calcular_imc():
    imc = perfil["peso"] / (perfil["altura"] ** 2)
    print(perfil["nombre"], perfil["genero"], perfil["edad"], 'Tu IMC es:', round(imc, 1))
    print('Clasificación según la OMS:')
    if imc < 18.5:
        print('Flaco')
    elif imc < 24.9:
        print('Peso normal')
    elif imc <= 29.9:
        print('Estas gordito')
    else:
        print('Gordito teton')

def salir():
    print('Gracias por usar el menu interactivo v0.0.3')
    print('Hasta luego', perfil["nombre"], '!')

def main ():
    bienvenida()                                                                #terminar el main 
    while True:
        mostrar_menu()
        opcion = int(input('Selecciona una opción: '))
        if opcion == 1:
            completar_perfil()
        elif opcion == 2:
            menu_salud()
        elif opcion == 3:
            salir()
            break
        else:
            print('Opción no valida')
            print('Por favor ingresa una opción valida')

if __name__ == "__main__":
    main()



