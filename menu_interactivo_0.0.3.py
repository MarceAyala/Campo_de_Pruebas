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
            break                                                                                      #agregar una funcion que te permita ver tu perfil sin necesidad de ingresar datos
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

    while True:
            try: 
                opcion_salud = int(input('Selecciona una opción: '))
                if opcion_salud < 1 or opcion_salud > 6:
                    print('Opción no válida. Por favor ingresa una opción válida.')
                    continue
                break
            except ValueError:
                print('Error: Por favor ingresa un número válido para la opción.')

    print('\n======= Menú de Salud ======= ')
    print('1. Peso')  
    print('2. Sueño')
    print('3. Alimentación')
    print('4. Ejercicio')
    print('5. IMC')
    print('6. Volver al menú principal')

    if perfil["edad"] <= 0 or perfil["altura"] <= 0 or perfil["peso"] <= 0 or perfil["genero"] not in ['M', 'F']:               #dominar el uso de operadores lógicos para validar que los datos del perfil 
        print('Error: Por favor ingresa tus datos primero en la opción 1 del menú principal.')                                  #sean correctos antes de permitir el acceso al menú de salud
        return                                                                                                             #cuidado con la estructura de control, ya que si se usa "or" en lugar de "and", se permitiría el acceso al menú de salud aunque uno de los datos del perfil sea incorrecto
    elif perfil["edad"] > 0 and perfil["altura"] > 0 and perfil["peso"] > 0 and perfil["genero"] in ['M', 'F']:
        if opcion_salud == 1:
            peso()
            print('Función de Peso aún no implementada.')                          
        elif opcion_salud == 2: 
            sueño()                                                                                                  #usa la funcion if datos_invalidos() return a menu_salud() para que si los datos del perfil son incorrectos, se muestre un mensaje de error y se vuelva al menú de salud
            print('Función de Sueño aún no implementada.')                                                                      #y de paso estructurar mejor el codigo así no se repite el mismo mensaje de error en cada opción del menú de salud
        elif opcion_salud == 3:
            alimentacion()
            print('Función de Alimentación aún no implementada.')
        elif opcion_salud == 4:
            ejercicio()
            print('Función de Ejercicio aún no implementada.')
        elif opcion_salud == 5:
            calcular_imc()
        elif opcion_salud == 6:
            return

def peso():
    print('Función de Peso aún no implementada.')

def sueño():
    print('Función de Sueño aún no implementada.')

def alimentacion():
    print('Función de Alimentación aún no implementada.')   


def ejercicio():
    print('Función de Ejercicio aún no implementada.')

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

def objetivos():
    print('\n======= Menú de Objetivos ======= ')
    print('1. Objetivo de peso')                                                    #en versiones posteriores fusionar las funciones de objetivos de peso, ejercicio, alimentación, sueño 
    print('2. Objetivo de ejercicio')                                               #en una sola función que reciba un parámetro para determinar el tipo de objetivo a mostrar
    print('3. Objetivo de alimentación')
    print('4. Objetivo de sueño')
    print('5. Objetivos laborales')
    print('6. Objetivos personales')
    print('7. Volver al menú principal')

    while True:
        try:
            opcion_objetivos = int(input('Seleciona una opción: '))
            if opcion_objetivos < 1 or opcion_objetivos > 7:
                print('Opción no válida. Por favor ingresa una opción válida.')
                continue
            break
        except ValueError:
            print('Por favor, ingresa un número válido.')

    if opcion_objetivos == 1:
        print('Función de Objetivo de peso aún no implementada.')
    elif opcion_objetivos == 2:
        print('Función de Objetivo de ejercicio aún no implementada.')
    elif opcion_objetivos == 3:
        print('Función de Objetivo de alimentación aún no implementada.')
    elif opcion_objetivos == 4:
        print('Función de Objetivo de sueño aún no implementada.')
    elif opcion_objetivos == 5:
        print('Función de Objetivos laborales aún no implementada.')
    elif opcion_objetivos == 6:
        print('Función de Objetivos personales aún no implementada.')
    elif opcion_objetivos == 7:
        return
    
def objetivos_peso():
    print('Función de Objetivo de peso aún no implementada.')

def objetivos_ejercicio():
    print('Función de Objetivo de ejercicio aún no implementada.')

def objetivos_alimentacion():
    print('Función de Objetivo de alimentación aún no implementada.')

def objetivos_sueño():
    print('Función de Objetivo de sueño aún no implementada.')

def objetivos_laborales():
    print('Función de Objetivos laborales aún no implementada.')

def objetivos_personales():
    print('Función de Objetivos personales aún no implementada.')

def diario():
    print('\n======= Menú de Diario ======= ')
    print('1. Registrar actividad')
    print('2. Registrar alimentación')
    print('3. Registrar sueño')
    print('4. Registrar peso')
    print('5. Registrar ejercicio')
    print('6. Volver al menú principal')

    while True:
        try:
            opcion_diario = int(input('Selecciona una opción: '))
            if opcion_diario < 1 or opcion_diario > 6:
                print('Opción no válida. Por favor ingresa una opción válida.')
                continue
            break
        except ValueError:
            print('Por favor, ingresa un número válido.')

    if opcion_diario == 1:
        print('Función de Registrar actividad aún no implementada.')
    elif opcion_diario == 2:
        print('Función de Registrar alimentación aún no implementada.')
    elif opcion_diario == 3:
        print('Función de Registrar sueño aún no implementada.')
    elif opcion_diario == 4:
        print('Función de Registrar peso aún no implementada.')
    elif opcion_diario == 5:
        print('Función de Registrar ejercicio aún no implementada.')
    elif opcion_diario == 6:
        return

def registrar_actividad():
    print('Función de Registrar actividad aún no implementada.')

def registrar_alimentacion():
    print('Función de Registrar alimentación aún no implementada.')

def registrar_sueño():
    print('Función de Registrar sueño aún no implementada.')

def registrar_peso():
    print('Función de Registrar peso aún no implementada.')

def registrar_ejercicio():
    print('Función de Registrar ejercicio aún no implementada.')

def historial():
    print('\n======= Menú de Historial ======= ')
    print('1. Historial de actividad')                                          #combinar opciones de alimentación, sueño, peso, imc en una opción llamada "Historial de salud"
    print('2. Historial de alimentación')                                       #que muestre un resumen de los datos ingresados en el diario de salud
    print('3. Historial de sueño')
    print('4. Historial de peso')
    print('5. Historial de ejercicio')
    print('6. Historial de objetivos')
    print('7: Historial de IMC')
    print('8. Volver al menú principal')

    while True:
        try:
            opcion_historial = int(input('Selecciona una opción: '))
            if opcion_historial < 1 or opcion_historial > 8:
                print('Opción no válida. Por favor ingresa una opción válida.')
                continue
            break
        except ValueError:
            print('Por favor, ingresa un número válido.')

    if opcion_historial == 1:
        historial_actividad()
    elif opcion_historial == 2:
        historial_alimentacion()
    elif opcion_historial == 3:
        historial_sueño()
    elif opcion_historial == 4:
        historial_peso()
    elif opcion_historial == 5:
        historial_ejercicio()
    elif opcion_historial == 6:
        historial_objetivos()
    elif opcion_historial == 7:
        historial_imc()
    elif opcion_historial == 8:
        return

def historial_actividad():
    print('Función de Historial de actividad aún no implementada.')

def historial_alimentacion():
    print('Función de Historial de alimentación aún no implementada.')

def historial_sueño():
    print('Función de Historial de sueño aún no implementada.')

def historial_peso():
    print('Función de Historial de peso aún no implementada.')

def historial_ejercicio():
    print('Función de Historial de ejercicio aún no implementada.')

def historial_objetivos():
    print('Función de Historial de objetivos aún no implementada.')

def historial_imc():
    print('Función de Historial de IMC aún no implementada.')

def estadisticas():
    print('\n======= Menú de Estadísticas ======= ')
    print('1. Estadísticas de actividad')
    print('2. Estadísticas de alimentación')
    print('3. Estadísticas de sueño')
    print('4. Estadísticas de peso')
    print('5. Estadísticas de ejercicio')
    print('6. Estadísticas de objetivos')
    print('7: Estadísticas de IMC')
    print('8. Volver al menú principal')

    while True:
        try:
            opcion_estadisticas = int(input('Selecciona una opción: '))
            if opcion_estadisticas < 1 or opcion_estadisticas > 8:
                print('Opción no válida. Por favor ingresa una opción válida.')
                continue
            break
        except ValueError:
            print('Por favor, ingresa un número válido.')
    if opcion_estadisticas == 1:
        estadisticas_actividad()
    elif opcion_estadisticas == 2:
        estadisticas_alimentacion()
    elif opcion_estadisticas == 3:
        estadisticas_sueño()
    elif opcion_estadisticas == 4:
        estadisticas_peso()
    elif opcion_estadisticas == 5:
        estadisticas_ejercicio()
    elif opcion_estadisticas == 6:
        estadisticas_objetivos()
    elif opcion_estadisticas == 7:
        estadisticas_imc()
    elif opcion_estadisticas == 8:
        return

def estadisticas_actividad():
    print('Función de Estadísticas de actividad aún no implementada.')

def estadisticas_alimentacion():
    print('Función de Estadísticas de alimentación aún no implementada.')

def estadisticas_sueño():
    print('Función de Estadísticas de sueño aún no implementada.')

def estadisticas_peso():
    print('Función de Estadísticas de peso aún no implementada.')

def estadisticas_ejercicio():
    print('Función de Estadísticas de ejercicio aún no implementada.')

def estadisticas_objetivos():
    print('Función de Estadísticas de objetivos aún no implementada.')

def estadisticas_imc():
    print('Función de Estadísticas de IMC aún no implementada.')

def configuracion():
    print('\n======= Menú de Configuración ======= ')
    print('1. Cambiar nombre')
    print('2. Cambiar edad')
    print('3. Cambiar altura')
    print('4. Cambiar genero')
    print('5. Restablecer datos')
    print('6. Volver al menú principal')

    while True:
        try:
            opcion_configuracion = int(input('Selecciona una opción: '))
            if opcion_configuracion < 1 or opcion_configuracion > 6:
                print('Opción no válida. Por favor ingresa una opción válida.')
                continue
            break
        except ValueError:
            print('Por favor, ingresa un número válido.')

    if opcion_configuracion == 1:
        perfil["nombre"] = input('Ingresa tu nuevo nombre: ')
        print('Nombre actualizado correctamente.')
    elif opcion_configuracion == 2:
        perfil["edad"] = int(input('Ingresa tu nueva edad: '))
        print('Edad actualizada correctamente.')
    elif opcion_configuracion == 3:
        perfil["altura"] = float(input('Ingresa tu nueva altura (en metros): '))
        print('Altura actualizada correctamente.')
    elif opcion_configuracion == 4:
        perfil["genero"] = input('Ingresa tu nuevo género: ')
        print('Género actualizado correctamente.')
    elif opcion_configuracion == 5:
        for key in perfil:                                                          #dominar el uso de bucles for para iterar sobre los elementos de un diccionario y restablecer sus valores a None
            if key != "nombre":                                                     #dominar el for loop para restablecer los datos del perfil, excepto el nombre, a sus valores predeterminados
                perfil[key] = None
        print('Datos restablecidos correctamente.')
    elif opcion_configuracion == 6:
        return

def salir():
    print('Gracias por usar el menu interactivo v0.0.3')
    print('Hasta luego', perfil["nombre"], '!')

def main ():
    bienvenida()                                                                #terminar el main 

    while True:
        try:
            mostrar_menu()
            opcion = int(input('Selecciona una opción: '))
            if opcion < 1 or opcion > 8:
                print('Opción no válida. Por favor ingresa una opción válida.')
                continue
            if opcion == 1:
                completar_perfil()
            elif opcion == 2:
                menu_salud()
            elif opcion == 3:
                objetivos()
            elif opcion == 4:
                diario()
            elif opcion == 5:
                historial()
            elif opcion == 6:
                estadisticas()
            elif opcion == 7:
                configuracion()
            elif opcion == 8:
                salir()
                break

        except ValueError:
            print('Error: Por favor ingresa un número válido para la opción.')

if __name__ == "__main__":
    main()



