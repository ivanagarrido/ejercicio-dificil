total1= 0
total2= 0

pregunta= input("¿quiere comida (si,no)?\n ").strip().lower()

print("=== CLIENTE 1 ===")
if pregunta == "si":
    tamanio = input("¿que tamaño quiere (chico-$1500, mediano-$2500, grande-$3500)?\n ").strip().lower()
    if tamanio=="chico":
        total1 += 1500
    elif tamanio=="mediano":
        total1 +=2500
    elif tamanio=="grande":
        total1 +=3500
    else:
        total1 += 2500
        print("advertencia: tamaño no reconocido, se le cobrara el precio estandar")                 

pregunta = input("¿quiere bebida (si,no)?\n ").strip().lower()
if pregunta=="si":
    temperatura= input("fria o caliente\n ").strip().lower()
    if temperatura=="fria":
        total1 +=800
    elif temperatura=="caliente":
        total1 +=1000
    else:
        total1 += 800
        print("advertencia: tipo no reconocido se le cobrara el precio estandar,1000")    

print("subtotal cliente 1:", total1)        


print("=== CLIENTE 2 ===")
pregunta= input("¿quiere comida (si,no)?\n ").strip().lower()
if pregunta == "si":
    tamanio = input("¿que tamaño quiere (chico-$1500, mediano-$2500, grande-$3500)?\n ").strip().lower()
    if tamanio=="chico":
        total2 += 1500
    elif tamanio=="mediano":
        total2 +=2500
    elif tamanio=="grande":
        total2 +=3500
    else:
        total2 += 2500
        print("advertencia: tamaño no reconocido, se le cobrara el precio estandar")                 

pregunta = input("¿quiere bebida (si,no)?\n ").strip().lower()
if pregunta=="si":
    temperatura= input("fria o caliente\n ").strip().lower()
    if temperatura=="fria":
        total2 +=800
    elif temperatura=="caliente":
        total2 +=1000
    else:
        total2 += 800
        print("advertencia: tipo no reconocido se le cobrara el precio estandar,1000")    

print("subtotal cliente 2:", total2)   

total = total1 + total2
print("\n=== total del turno ===")

print ("total del turno:", total)
if total > 8000:
    print("¡turno de alto consumo! total supera los $8000  ")
