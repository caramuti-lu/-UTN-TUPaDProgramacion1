#consigna1 

nombre= input ("cliente: ").strip()

while not nombre.isalpha(): 
    print ("error,ingrese un nombre no vacio y solo con letras ")
    nombre= input ("cliente: ").strip()


cantidad= input ("ingrese la cantidad de productos: ").strip()

while not cantidad.isdigit() or int (cantidad) == 0: 

    print("error, ingrese un numero entero positivo mayor a 0 ")
    cantidad= input ("ingrese la cantidad de productos: ").strip()

cantidad = int(cantidad)

total_sin_descuento= 0 
total_con_descuento= 0 

for i in range (cantidad): 
    precio= input (f" producto { i+1} - precio: ")


    while not precio.isdigit(): 
        print("error ingrese un numero ")
        precio = input (f" producto {i+1} - precio: ")

    precio= int (precio)

    total_sin_descuento += precio
    descuento= input ("descuento (s/n)  ").lower()

    while descuento != "s" and descuento != "n":
        print (" error ingrese 's' O 'n' " )
        descuento = input("descuento (s/n): ").lower()

    if descuento == "s": 
        precio_final= precio* 0.9
    else: precio_final= precio

    total_con_descuento+= precio_final

ahorro=total_sin_descuento - total_con_descuento
promedio= total_con_descuento / cantidad 

print ( f" total sin descuento : $ {total_sin_descuento}")
print ( f" total con decuento: $ { total_con_descuento}")

print ( f" ahorro: $ {ahorro}")
print ( f" promedio por producto: $ {promedio: .2f}")



# consigna2 

usuario_correcto="alumno"
clave_correcta= "python123"

intentos= 0

while intentos <3: 
    print(f"intento {intentos+1}  /3")

    usuario= input("usuario: ")
    clave= input ("clave: ")

    if usuario == usuario_correcto and clave == clave_correcta: 

        print("acceso concedido. ")
        break 

    else: 

        print("error: credenciales invalidas.")
        intentos +=1

if intentos == 3: 
    print ("cuenta bloqueada")


else:
    opcion= input ("\n1) estado 2) cambiar clave) mensaje 4) salir \nOpcion: ") 
    while opcion != "4":

        while not opcion.isdigit():
            print("error: ingrese un numero valido")
            opcion= input("opcion: ")

        if int(opcion) <1 or int (opcion)> 4:
            print("error:opcion fuera de rango")

        else:

            match opcion: 
                case "1":
                    print("inscripto")

                case "2":
                    nueva= input("nueva clave: ")

                    while len(nueva) < 6:
                        print("error:minimo 6 caracteres")
                        nueva= input("nueva clave")

                    confirmar=input("confirmar clave")

                    if nueva== confirmar: 
                        clave_correcta=nueva 
                        print("clave cambiada correctamente")

                    else: 
                        print("error: no coinciden")

                case "3":
                    print("segui, vas a lograrlo")

        opcion= input("opcion: ")
    print("programa finalizado")




#consigna3

operador = input("Nombre del operador: ")


while not operador.isalpha():
    print("Error: solo letras.")
    operador = input("Nombre del operador: ")

#turnos dias libres

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""


#menu

opcion = input("\n1) Reservar 2) Cancelar 3) Ver día 4) Resumen 5) Salir\nOpción: ")

while opcion != "5":

    # validar que sea número
    while not opcion.isdigit():
        print("Error: ingrese un número.")
        opcion = input("Opción: ")

    # validar rango
    if int(opcion) < 1 or int(opcion) > 5:
        print("Error: opción fuera de rango.")
    
    else:

        match opcion:

            #reservar
            case "1":
                dia = input("Día (1=Lunes, 2=Martes): ")

                while dia != "1" and dia != "2":
                    print("Error: ingrese 1 o 2.")
                    dia = input("Día (1=Lunes, 2=Martes): ")

                nombre = input("Nombre paciente: ")

                while not nombre.isalpha():
                    print("Error: solo letras.")
                    nombre = input("Nombre paciente: ")

                if dia == "1":
                    # Ver repetido
                    if nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4:
                        print("Ya existe ese turno.")
                    
                    # guardar en primer espacio libre
                    elif lunes1 == "":
                        lunes1 = nombre
                    elif lunes2 == "":
                        lunes2 = nombre
                    elif lunes3 == "":
                        lunes3 = nombre
                    elif lunes4 == "":
                        lunes4 = nombre
                    else:
                        print("No hay turnos disponibles.")

                else:
                    if nombre == martes1 or nombre == martes2 or nombre == martes3:
                        print("Ya existe ese turno.")
                    
                    elif martes1 == "":
                        martes1 = nombre
                    elif martes2 == "":
                        martes2 = nombre
                    elif martes3 == "":
                        martes3 = nombre
                    else:
                        print("No hay turnos disponibles.")


            #cancelar
            case "2":
                dia = input("Día (1=Lunes, 2=Martes): ")

                while dia != "1" and dia != "2":
                    print("Error: ingrese 1 o 2.")
                    dia = input("Día (1=Lunes, 2=Martes): ")

                nombre = input("Nombre paciente: ")

                while not nombre.isalpha():
                    print("Error: solo letras.")
                    nombre = input("Nombre paciente: ")

                if dia == "1":
                    if lunes1 == nombre:
                        lunes1 = ""
                    elif lunes2 == nombre:
                        lunes2 = ""
                    elif lunes3 == nombre:
                        lunes3 = ""
                    elif lunes4 == nombre:
                        lunes4 = ""
                    else:
                        print("No encontrado.")
                else:
                    if martes1 == nombre:
                        martes1 = ""
                    elif martes2 == nombre:
                        martes2 = ""
                    elif martes3 == nombre:
                        martes3 = ""
                    else:
                        print("No encontrado.")


            #ver agenda del dia
            case "3":
                dia = input("Día (1=Lunes, 2=Martes): ")

                if dia == "1":
                    print("\nLunes:")
                    print("Turno 1:", lunes1 if lunes1 != "" else "(libre)")
                    print("Turno 2:", lunes2 if lunes2 != "" else "(libre)")
                    print("Turno 3:", lunes3 if lunes3 != "" else "(libre)")
                    print("Turno 4:", lunes4 if lunes4 != "" else "(libre)")
                else:
                    print("\nMartes:")
                    print("Turno 1:", martes1 if martes1 != "" else "(libre)")
                    print("Turno 2:", martes2 if martes2 != "" else "(libre)")
                    print("Turno 3:", martes3 if martes3 != "" else "(libre)")


          
            case "4":

                #contar ocupados lunes
                ocupados_lunes = 0
                if lunes1 != "": ocupados_lunes += 1
                if lunes2 != "": ocupados_lunes += 1
                if lunes3 != "": ocupados_lunes += 1
                if lunes4 != "": ocupados_lunes += 1

                #contar ocupados martes
                ocupados_martes = 0
                if martes1 != "": ocupados_martes += 1
                if martes2 != "": ocupados_martes += 1
                if martes3 != "": ocupados_martes += 1

                #calcular disponibles
                disponibles_lunes = 4 - ocupados_lunes
                disponibles_martes = 3 - ocupados_martes

                print("\n--- RESUMEN ---")
                print(f"Lunes: {ocupados_lunes} ocupados / {disponibles_lunes} libres")
                print(f"Martes: {ocupados_martes} ocupados / {disponibles_martes} libres")

              
                if ocupados_lunes > ocupados_martes:
                    print("Día con más turnos: Lunes")
                elif ocupados_martes > ocupados_lunes:
                    print("Día con más turnos: Martes")
                else:
                    print("Empate en cantidad de turnos")

  
    opcion = input("\nOpción: ")

print("Sistema cerrado.")

#co9nsigna4

#nombre
nombre=input("nombre del agente: ")
while not nombre.isalpha():

    print("error: solo letras ")
    nombre=input("nombre del agente: ")

#variables

energia= 100
tiempo=12
cerraduras_abiertas=0
alarma=False
codigo_parcial= ""
racha_forzar= 0 


#juego

while energia> 0 and tiempo>0 and cerraduras_abiertas<3:

    #bloqueo por alarma

    if alarma and tiempo <=3: 
        print("sistema bloqueado por alarma")
        break 

#estado 
    print(f"\nEnergia: {energia} | tiempo: {tiempo} | cerraduras: {cerraduras_abiertas} | alarma: {alarma}")

    opcion= input("  1) forzar  2) hackear       3) descansar\nOpcion: ")

#validad numero

    while not opcion.isdigit():
        print("error")
        opcion= input("opcion ")

#menu - forzar
    match opcion:

        case "1":
            energia -=20
            tiempo -=2
            racha_forzar +=1 

            if racha_forzar == 3:
                print ("la cerradura se trabo, alarma activada")
                alarma = True
                continue 

#riesgo energia baja

            if energia <40:
                riesgo= input("riesgo! elegi 1-3: ")

                while not riesgo.isdigit() or int (riesgo) <1 or int (riesgo) >3: 
                    riesgo=input("error, elegi 1-3: ")
            
                if riesgo == "3":
                    alarma =True
                    print("se activo la alarma")

#abrir sin alarma
            if not alarma: 
                cerraduras_abiertas +=1
                print("abriste una cerradura")

#hackear

        case "2":
            energia -=10
            tiempo -=3
            racha_forzar= 0

            for i in range (4):
                print(f" prgreso { i+1 } / 4")
                codigo_parcial += "A"
#abrir si llega a 8 letras

            if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3: 
                cerraduras_abiertas += 1 
                print(" codigo completo! se abrio una cerradura")

#descansar

        case "3":
            energia +=15
            tiempo -=1
            racha_forzar=0

            if energia >100: 
                energia =100

            if alarma:
                energia -=10
                print("la alarma te desgasto mas")

        case _:
            print(" opcion invalida")

#final

if cerraduras_abiertas ==3:
    print( " victoria!!! abriste la boveda! ")

elif energia <=0 or tiempo <=0: 
    print(" derrota: sin recursos")

elif alarma and tiempo <=3:
    print(" derrota: bloqueo por alarma")



#consigna 5


#nombre

nombre=input(" nombre del gladiador: ")

while not nombre.isalpha():
    print("error: solo se permiten letras")
    nombre= input("nombre del gladiador: ")

#variables
vida_jugador=100
vida_enemigo=100
pociones=3
danio_base=15
danio_enemigo=12
turno_jugador=True

#combate

while vida_jugador > 0 and vida_enemigo > 0:
    print(f"/n{ nombre }: { vida_jugador}  puntos de vida | enemigo: { vida_enemigo} puntos de vida | pociones: {pociones}")


#turno jugador

    opcion= input( " 1) ataque pesado  2) rafaga veloz    3) curar  \nopcion:  ")

#validar numero
    while not opcion.isdigit():
        print ("error")
        opcion= input ("opcion: ")

#validar rango 

    while int(opcion) <1 or int(opcion) >3:
        print("error: opcion invalida")
        opcion=input("opcion: ")

#acciones

#ataque pesado

    if opcion == "1": 
        danio= danio_base

#critico
        if vida_enemigo<20: 
            danio= danio_base * 1.5

        vida_enemigo = vida_enemigo- danio 
        print(f" ¡atacaste por {danio} de daño!")

#rafaga veloz
    elif opcion == "2":
        for i in range(3):
            vida_enemigo -=5
            print(" > golpe conectado por 5 de daño ")

#curar
    elif opcion =="3":
        if pociones > 0: 
            vida_jugador +=30
            pociones -=1
            print("te curaste 30 puntos de vida")

        else:
            print("¡no te quedan mas pociones!")

#turno enemigo
    if vida_enemigo>0:
        vida_jugador-=danio_enemigo
        print(" ¡el enemigo te ataco por 12 de daño!")

#final

if vida_jugador > 0:
    print(f"victoria! {nombre} has ganado la batalla!")
else:
    print(f"has caido en combate")