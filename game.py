from time import sleep
from random import randint

print("Año 800 a.C.")
sleep(2)
print("-"*80)
print("Zeus, tu hijo ha regresado")
sleep(2)
print("-"*80)
print("Y trae consigo la destrucción del olimpo!")
print("-"*80)

sleep(3)
vida_jugador= 100
vida_cpu=130
dado_jugador=20
dado_enemigo=10
valor_minimo_ataque1= 3
valor_minimo_ataque2= 9
valor_minimo_ataque3= 15
while True:

    print(f"\nKratos: {vida_jugador} puntos\t\t\tZeus: {vida_cpu} puntos")
    print("Menú Principal")
    print("1.- Espadas del Exilio")
    print("2.- Cestus de Nemea")
    print("3.- Espada del olimpo\n")
    print("                                             ")
    opcion= int(input("Selecciona un arma (1-3) \n:"))

    match opcion:

        case 1:
            tirada= randint(1,dado_jugador)
            if tirada >= valor_minimo_ataque1: #tirada con exito
                daño =5
                vida_cpu -= daño
                print("-"*80)
                print("Kratos no pronunció palabra. Su odio era un motor rugiente.")
                sleep(1)
                print("-"*80)
                print("Con un movimiento seco, las Espadas del Exilio salieron de su espalda, encendidas en un fuego anaranjado que devoraba el aire.")
                sleep(1)
                print("-"*80)
                print("Zeus apenas levantó su guardia cuando el primer golpe impactó: un tajo vertical que dejó un rastro de ceniza en el pecho del dios.")        
        
            else:
                print("-"*80)
                print("Kratos lanzó las cadenas con un rugido, pero esta vez la furia nubló su juicio.")
                sleep(1)
                print("-"*80)
                print("Pero Zeus como el Dios superior mostró su hagilidad y esquivó el ataque.")
        
        case 2:
            tirada= randint(1,dado_jugador)
            if tirada >= valor_minimo_ataque2:
                daño= 10
                vida_cpu -=daño
                #Añadir mensaje de ataque 
                print("Kratos se lanza sobre Zeus con los Cestus de Nemea")
                sleep(1)
                print("-"*80)
                print("Comienza a golpearlo brutalmente con el acero de los puños")
                print("-"*80)
                sleep(1)
                print("Zeus se levanta casi sin aliento")



            else:
                 print("-"*80)
                 print("Pero Zeus como el Dios superior mostró su hagilidad y esquivó el ataque.")
                 print("Fallaste el ataque con los Cestus de Nemea")

        case 3:
            tirada= randint(1,dado_jugador)
            if tirada >= valor_minimo_ataque3:
                daño= 20
                vida_cpu-=daño
                #añadir mensaje ataque

            
            else:
                print("-"*80)
                print("Pero Zeus como el Dios superior mostró su hagilidad y esquivó el ataque.")
                print("Fallaste el ataque con la Espada del olimpo")
        
        case default:
            print("Arma inexistente\n")


    #determinar el fin del ciclo si la vida de la cpu es 0 o menos para terminar el ciclo deben usar break