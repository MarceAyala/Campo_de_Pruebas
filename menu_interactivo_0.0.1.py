#Campo de pruebas nuclear   
 
Edad: 28
Altura: 1.80
Peso: 72

def mostar_menu():
    print('Menu de Opciones:')
    print('1. Saludar')
    print('2. Edad')
    print('3. Altura')    
    print('4. Peso')
    print('5. Salir')

def Saludar():
    nombre = input('Ingresa tu nombre: ')
    print('Hola', nombre)

def Edad():
    Edad = int(input('Ingresa tu edad: '))
    print('Tu edad es', Edad)
    if Edad >= 18:
        print('Eres mayor de edad')
    else:
        print('Eres menor de edad')        

def Altura():
    Altura = float(input('Ingresa tu altura: '))
    print('Tu altura es', Altura)
    if Altura >= 1.70:
       print('Eres alto')
    else:
        print('Eres bajo')                

def Peso():
    Peso = int(input('Ingresa tu peso: '))
    print('Tu peso es', Peso)
    if Peso >= 80:
        print('Estas gordito')
    else:
        print('Estas en forma') 

def main():
    while True:
        mostar_menu()
        opcion = int(input('Selecciona una opción: '))
        if opcion == 1:
            Saludar()
        elif opcion == 2:
            Edad()
        elif opcion == 3:
            Altura()
        elif opcion == 4:
            Peso()
        elif opcion == 5:
            print('chau!')
            break
        else:
            print('Opción no valida')

if __name__ == "__main__":
    main()


