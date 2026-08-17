import re
import random


def titulo(n, nombre):
    print(f"\n{'='*10} Ejercicio {n:02d} — {nombre} {'='*10}")


# NIVEL 1 — LA COMARCA
# ============================================================
titulo(1, "El Censo de Bolsón Cerrado")
# Variables descriptivas para la ficha de Frodo
nombre_personaje = "Frodo Bolsón"
edad_personaje = 33
estatura_cm = 106.7
es_portador_del_anillo = True
raza_personaje = "Hobbit"
print("=== FICHA DE PERSONAJE ===")
print(f"Nombre: {nombre_personaje}")
print(f"Raza: {raza_personaje}")
print(f"Edad: {edad_personaje} años")
print(f"Estatura: {estatura_cm} cm")
print(f"Portador del Anillo: {es_portador_del_anillo}")


titulo(2, "Las Constantes de la Tierra Media")
ANILLOS_ELFOS = 3
ANILLOS_ENANOS = 7
ANILLOS_HOMBRES = 9
ANILLO_UNICO = 1
# Total de anillos forjados sumando todas las constantes
total_anillos = ANILLOS_ELFOS + ANILLOS_ENANOS + ANILLOS_HOMBRES + ANILLO_UNICO
print(f"Total de anillos: {total_anillos}")
print(f"Elfos: {ANILLOS_ELFOS/total_anillos*100:.2f}%")
print(f"Enanos: {ANILLOS_ENANOS/total_anillos*100:.2f}%")
print(f"Hombres: {ANILLOS_HOMBRES/total_anillos*100:.2f}%")
print(f"Único: {ANILLO_UNICO/total_anillos*100:.2f}%")


titulo(3, "La Vara de Medir de Gandalf")
altura_gandalf_m = 1.78
altura_gimli_m = 1.37
# Trabajamos en cm para la diferencia
diferencia_cm = (altura_gandalf_m - altura_gimli_m) * 100
veces_gimli_en_gandalf = altura_gandalf_m / altura_gimli_m
promedio_altura = (altura_gandalf_m + altura_gimli_m) / 2
altura_gandalf_pulgadas = (altura_gandalf_m * 100) / 2.54
print(f"Diferencia: {diferencia_cm:.2f} cm")
print(f"Gimli cabe {veces_gimli_en_gandalf:.2f} veces en Gandalf")
print(f"Promedio: {promedio_altura:.2f} m")
print(f"Gandalf en pulgadas: {altura_gandalf_pulgadas:.2f} in")


titulo(4, "El Peso del Anillo")
peso_real_kg = 0.03
# El peso "percibido" según Sam es mil veces el real
peso_percibido_kg = peso_real_kg * 1000
fatiga_diaria_kg = 0.5
dias_viaje = 180
peso_total_fatiga = fatiga_diaria_kg * dias_viaje
potencia = 2 ** 10
print(f"Peso percibido: {peso_percibido_kg} kg")
print(f"Peso acumulado en {dias_viaje} días: {peso_total_fatiga} kg")
# 2**10 = 1024, base de las unidades binarias (KB, direcciones de memoria, etc.)
print(f"2 ** 10 = {potencia} (por eso 1 KB = 1024 bytes en informática)")


titulo(5, "El Segundo Desayuno")
comidas_diarias = 7
costo_comida = 1250
gasto_diario = comidas_diarias * costo_comida
gasto_semanal = gasto_diario * 7
gasto_anual = gasto_diario * 365
monedas_disponibles = 500000
dias_completos = monedas_disponibles // gasto_diario  # división entera
monedas_sobrantes = monedas_disponibles % gasto_diario  # módulo
print(f"Gasto diario: {gasto_diario}")
print(f"Gasto semanal: {gasto_semanal}")
print(f"Gasto anual: {gasto_anual}")
print(f"Días que puede comer con {monedas_disponibles}: {dias_completos}")
print(f"Monedas sobrantes: {monedas_sobrantes}")


titulo(6, "¿Eres digno de portar el Anillo?")
nombre_ingresado = input("Nombre del personaje: ")
edad_ingresada = int(input("Edad del personaje: "))
if edad_ingresada < 33:
    print("Eres demasiado joven, la mayoría de edad hobbit es 33.")
elif edad_ingresada <= 100:
    print("Puedes unirte a la Compañía.")
elif edad_ingresada <= 500:
    print("Eres sabio, serás consejero.")
else:
    print("Eres un Maia o un Elfo. Lidera el Concilio.")


titulo(7, "La Balanza de Mithril")
VALOR_MITHRIL = 1_000_000
VALOR_COMARCA = 850_000
print(f"¿El mithril vale más que la Comarca? {VALOR_MITHRIL > VALOR_COMARCA}")
print(
    f"¿La Comarca vale menos que el mithril? {VALOR_COMARCA < VALOR_MITHRIL}")
print(f"¿Valen lo mismo? {VALOR_MITHRIL == VALOR_COMARCA}")
print(f"¿Son distintos? {VALOR_MITHRIL != VALOR_COMARCA}")
print(f"¿El mithril vale al menos lo mismo? {VALOR_MITHRIL >= VALOR_COMARCA}")


titulo(8, "El Concilio de Elrond")


def entra_al_concilio(edad, usa_arma, usa_magia, es_orco):
    # Debe cumplir las tres condiciones combinadas con and/or/not
    return edad > 18 and (usa_arma or usa_magia) and not es_orco


print(f"Aragorn entra: {entra_al_concilio(87, True, False, False)}")
print(f"Gandalf entra: {entra_al_concilio(2000, False, True, False)}")
print(f"Orco de Mordor entra: {entra_al_concilio(20, True, False, True)}")


titulo(9, "El Ojo de Sauron")


def revisar_ojo(anillo_puesto, distancia_mordor_km):
    if anillo_puesto and distancia_mordor_km < 100:
        return "⚠️ SAURON TE HA VISTO"
    return "Estás a salvo... por ahora."


combinaciones = [(True, 45), (True, 500), (False, 45), (False, 500)]
for puesto, distancia in combinaciones:
    print(
        f"anillo_puesto={puesto}, distancia={distancia} -> {revisar_ojo(puesto, distancia)}")


titulo(10, "El Clima de Caradhras")
temperatura = float(input("Temperatura en Caradhras (°C): "))
if temperatura > 15:
    print("Clima agradable, la Compañía avanza rápido.")
elif temperatura >= 0:
    print("Hace frío, abriguen a los hobbits.")
elif temperatura >= -20:
    print("Ventisca. Saruman está atacando la montaña.")
else:
    print("Imposible cruzar. Vayan por las Minas de Moria.")


titulo(11, "El Salario de un Montaraz")
PAGO_POR_ORCO = 35000
orcos_derrotados = int(input("Cantidad de orcos derrotados: "))
pago_base = orcos_derrotados * PAGO_POR_ORCO
if orcos_derrotados > 100:
    porcentaje_bono = 0.35
elif orcos_derrotados > 50:
    porcentaje_bono = 0.20
else:
    porcentaje_bono = 0
bono = pago_base * porcentaje_bono
print(f"Pago base: {pago_base}")
print(f"Bono: {bono}")
print(f"Total: {pago_base + bono}")


titulo(12, "Conversor de Distancias de la Tierra Media")
KM_POR_LEGUA = 4.828
leguas = float(input("Distancia en leguas: "))
distancia_km = leguas * KM_POR_LEGUA
distancia_m = distancia_km * 1000
dias_hobbit = distancia_km / 30
dias_caballo = distancia_km / 90
print(f"Distancia: {distancia_km:.2f} km ({distancia_m:.0f} m)")
print(f"Días caminando (hobbit): {dias_hobbit:.2f}")
print(f"Días a caballo (Rohan): {dias_caballo:.2f}")
if dias_hobbit > 30:
    print("Necesitarás las Águilas.")


titulo(13, "El Verificador de Palantír")


def usar_palantir(voluntad_fuerte, sangre_real):
    if voluntad_fuerte and sangre_real:
        return "Dominas el Palantír por completo."
    if voluntad_fuerte != sangre_real:  # XOR: exactamente una es verdadera
        return "El Palantír funciona."
    return "Sauron te corrompe."


for v in [(True, True), (True, False), (False, True), (False, False)]:
    print(f"voluntad={v[0]}, sangre_real={v[1]} -> {usar_palantir(*v)}")


# ============================================================
# NIVEL 2 — EL CAMINO
# ============================================================

titulo(14, "La Compañía del Anillo")
compania = ["Frodo", "Sam", "Merry", "Pippin",
            "Aragorn", "Legolas", "Gimli", "Boromir", "Gandalf"]
print(compania)
print(f"Miembros: {len(compania)}")
print(f"Primero: {compania[0]}, Último: {compania[-1]}")
print(f"Los 4 hobbits: {compania[0:4]}")
print(f"Orden inverso: {compania[::-1]}")


titulo(15, "El Registro de Batallas")


def registrar_batalla(nombre, orcos_derrotados):
    print(f"{nombre} derrotó a {orcos_derrotados} orcos.")


for guerrero, orcos in [("Aragorn", 87), ("Legolas", 120), ("Gimli", 43),
                        ("Boromir", 30), ("Éomer", 65)]:
    registrar_batalla(guerrero, orcos)


titulo(16, "La Calculadora de Elrond")


def calcular_dano(ataque, defensa):
    dano = (ataque * 2) - defensa
    return max(dano, 0)


for ataque, defensa in [(50, 20), (10, 40), (30, 30), (80, 10), (5, 5)]:
    print(
        f"ataque={ataque}, defensa={defensa} -> daño={calcular_dano(ataque, defensa)}")


titulo(17, "Contador de Pasos de Sam")
KM_POR_DIA = 27
total_km = 0
for dia in range(1, 11):
    total_km += KM_POR_DIA
    print(f"Día {dia}: {KM_POR_DIA} km (Total: {total_km} km)")


titulo(18, "Las Escaleras de Cirith Ungol")
escalon = 0
while escalon < 20:
    escalon += 1
    if escalon % 5 == 0 and escalon != 20:
        print(f"Frodo descansa en el escalón {escalon}")
print("Has llegado a la cima.")


titulo(19, "El Inventario de Bilbo")
inventario = []
inventario.extend(["Dardo", "Cota de mithril", "Anillo Único", "Pipa", "Mapa"])
inventario.remove("Anillo Único")
inventario.insert(0, "Libro rojo")
print(f"¿Tiene Dardo? {'Dardo' in inventario}")
inventario.sort()
print(f"Inventario ordenado: {inventario}")


titulo(20, "El Ejército de Rohan")
tropas = [120, 340, 87, 500, 210, 65, 430]
total = 0
aldea_mas = tropas[0]
indice_mas = 0
aldea_menos = tropas[0]
indice_menos = 0
for i, cantidad in enumerate(tropas):
    total += cantidad
    if cantidad > aldea_mas:
        aldea_mas, indice_mas = cantidad, i
    if cantidad < aldea_menos:
        aldea_menos, indice_menos = cantidad, i
promedio = total / len(tropas)
print(f"Total: {total}")
print(f"Más tropas: {aldea_mas} (índice {indice_mas})")
print(f"Menos tropas: {aldea_menos} (índice {indice_menos})")
print(f"Promedio: {promedio:.2f}")


titulo(21, "El Filtro de Gandalf")


def filtrar_aliados(personajes):
    aliados = [n for n, es_aliado in personajes if es_aliado]
    enemigos = [n for n, es_aliado in personajes if not es_aliado]
    return aliados, enemigos


personajes_21 = [("Legolas", True), ("Saruman", False),
                 ("Éowyn", True), ("Grima", False)]
aliados_res, enemigos_res = filtrar_aliados(personajes_21)
print(f"Aliados: {aliados_res}")
print(f"Enemigos: {enemigos_res}")


titulo(22, "Las Rimas del Anillo")


def contar_vocales(texto):
    conteo = {v: 0 for v in "aeiou"}
    for letra in texto.lower():
        if letra in conteo:
            conteo[letra] += 1
    return sum(conteo.values()), conteo


frase = "Un anillo para gobernarlos a todos"
total_vocales, detalle = contar_vocales(frase)
print(f"Total vocales: {total_vocales}")
print(f"Detalle por vocal: {detalle}")


titulo(23, "La Torre de Orthanc")
altura_piramide = int(input("Altura de la torre (n): "))
for fila in range(1, altura_piramide + 1):
    print("*" * (2 * fila - 1))


titulo(24, "El Menú de la Posada del Póney Pisador")
personajes_menu = []
while True:
    print("\n1. Ver personajes\n2. Agregar personaje\n3. Eliminar personaje\n4. Salir")
    opcion = input("Elige una opción: ")
    if opcion == "1":
        print(personajes_menu)
    elif opcion == "2":
        personajes_menu.append(input("Nombre a agregar: "))
    elif opcion == "3":
        nombre_eliminar = input("Nombre a eliminar: ")
        if nombre_eliminar in personajes_menu:
            personajes_menu.remove(nombre_eliminar)
    elif opcion == "4":
        break
    else:
        print("Opción inválida.")


titulo(25, "El Buscador de Moria")


def buscar_personaje(lista, nombre):
    # Búsqueda manual sin usar .index()
    for i in range(len(lista)):
        if lista[i] == nombre:
            return i
    return -1


print(f"Gimli está en el índice: {buscar_personaje(compania, 'Gimli')}")
print(f"Sauron está en el índice: {buscar_personaje(compania, 'Sauron')}")


titulo(26, "Los Números de la Suerte de Gollum")


def es_par(n):
    return n % 2 == 0


def factorial(n):
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado


def es_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def fibonacci(n):
    serie = [0, 1]
    while len(serie) < n:
        serie.append(serie[-1] + serie[-2])
    return serie[:n]


print(f"es_par(10): {es_par(10)}")
print(f"factorial(10): {factorial(10)}")
print(f"es_primo(10): {es_primo(10)}")
print(f"fibonacci(10): {fibonacci(10)}")


# ============================================================
# NIVEL 3 — LA COMPAÑÍA (simulado sin clases, con diccionarios)
# ============================================================

titulo(27, "La Clase Personaje (simulada con diccionario)")


def crear_personaje(nombre, raza, edad, vida=100):
    return {"nombre": nombre, "raza": raza, "edad": edad, "vida": vida}


def presentarse_27(p):
    print(f"Soy {p['nombre']}, un {p['raza']} de {p['edad']} años")


def recibir_dano_27(p, cantidad):
    p["vida"] = max(p["vida"] - cantidad, 0)


def esta_vivo_27(p):
    return p["vida"] > 0


pj1 = crear_personaje("Aragorn", "Humano", 87)
pj2 = crear_personaje("Legolas", "Elfo", 2931)
pj3 = crear_personaje("Gimli", "Enano", 139)
for pj in (pj1, pj2, pj3):
    presentarse_27(pj)
recibir_dano_27(pj1, 30)
print(f"Vida de Aragorn: {pj1['vida']}, ¿vivo? {esta_vivo_27(pj1)}")


titulo(28, "El Constructor de Elrond (validación + ficha)")


def crear_personaje_validado(nombre, raza, edad, vida=100):
    # Validaciones equivalentes a las de un __init__
    if edad < 0:
        edad = 0
    if not nombre:
        nombre = "Desconocido"
    if vida > 100:
        vida = 100
    return {"nombre": nombre, "raza": raza, "edad": edad, "vida": vida}


def ficha_str(p):
    return f"[{p['nombre']} | {p['raza']} | {p['edad']} años | vida: {p['vida']}]"


pj28 = crear_personaje_validado("", "Elfo", -5, 150)
print(ficha_str(pj28))


titulo(29, "El Arma Legendaria")


def crear_arma(nombre, dano, material):
    return {"nombre": nombre, "dano": dano, "material": material}


def describir_arma(a):
    print(f"{a['nombre']} ({a['material']}) inflige {a['dano']} de daño")


def atacar_29(atacante, arma, objetivo):
    recibir_dano_27(objetivo, arma["dano"])
    print(
        f"{atacante['nombre']} ataca a {objetivo['nombre']} con {arma['nombre']}")


anduril = crear_arma("Andúril", 45, "acero reforjado")
orco_29 = crear_personaje("Orco", "Orco", 20, vida=60)
describir_arma(anduril)
atacar_29(pj1, anduril, orco_29)
print(f"Vida del orco: {orco_29['vida']}")


titulo(30, "Las Razas de la Tierra Media")


def crear_hobbit(nombre, edad, comidas_al_dia):
    p = crear_personaje(nombre, "Hobbit", edad)
    p["comidas_al_dia"] = comidas_al_dia
    return p


def segundo_desayuno(p):
    print(f"{p['nombre']} disfruta su segundo desayuno (come {p['comidas_al_dia']} veces al día)")


def crear_elfo(nombre, edad, punteria):
    p = crear_personaje(nombre, "Elfo", edad)
    p["punteria"] = punteria
    return p


def disparar_flecha(p):
    print(f"{p['nombre']} dispara una flecha con puntería {p['punteria']}")


def crear_enano(nombre, edad, resistencia_barba):
    p = crear_personaje(nombre, "Enano", edad)
    p["resistencia_barba"] = resistencia_barba
    return p


def golpe_de_hacha(p):
    print(
        f"{p['nombre']} da un golpe de hacha (resistencia barba: {p['resistencia_barba']})")


sam_30 = crear_hobbit("Sam", 38, 7)
legolas_30 = crear_elfo("Legolas", 2931, 99)
gimli_30 = crear_enano("Gimli", 139, 80)
segundo_desayuno(sam_30)
disparar_flecha(legolas_30)
golpe_de_hacha(gimli_30)


titulo(31, "El Mago Blanco")


def crear_mago(nombre, edad, color="gris", mana=100):
    p = crear_personaje(nombre, "Maia", edad)
    p["color"] = color
    p["mana"] = mana
    return p


def lanzar_hechizo(p, nombre_hechizo, costo):
    if p["mana"] >= costo:
        p["mana"] -= costo
        print(f"{p['nombre']} lanza {nombre_hechizo} (maná restante: {p['mana']})")
    else:
        print("Maná insuficiente")


def ascender(p):
    if p["color"] == "gris":
        p["color"] = "blanco"
        p["mana"] = 200
        print(f"{p['nombre']} el Gris se transforma en {p['nombre']} el Blanco")


gandalf_31 = crear_mago("Gandalf", 2019)
lanzar_hechizo(gandalf_31, "Luz de Elendil", 40)
ascender(gandalf_31)
print(f"Maná de Gandalf: {gandalf_31['mana']}")


titulo(32, "Sobrescritura de Métodos (Polimorfismo)")


def presentarse_32(p):
    # Simulamos el "override" con un if según el tipo/raza
    if p["raza"] == "Hobbit":
        print("Soy Frodo y me gustan las fiestas y el buen tabaco.")
    elif p["raza"] == "Elfo":
        print("Soy Legolas, mi vista alcanza más allá del horizonte.")
    elif p["raza"] == "Enano":
        print("¡Soy Gimli, hijo de Glóin! Y no me llames pequeño.")
    else:
        print(f"Soy {p['nombre']}.")


mezcla = [crear_hobbit("Frodo", 33, 7), crear_elfo(
    "Legolas", 2931, 99), crear_enano("Gimli", 139, 80)]
for p in mezcla:
    presentarse_32(p)


titulo(33, "La Compañía como Objeto")


def crear_compania(nombre):
    return {"nombre": nombre, "miembros": []}


def agregar_miembro(comp, personaje):
    if len(comp["miembros"]) < 9:
        comp["miembros"].append(personaje)


def eliminar_miembro(comp, nombre):
    comp["miembros"] = [m for m in comp["miembros"] if m["nombre"] != nombre]


def listar_miembros(comp):
    print([m["nombre"] for m in comp["miembros"]])


def total_vida(comp):
    return sum(m["vida"] for m in comp["miembros"])


comp_33 = crear_compania("La Comunidad del Anillo")
for p in (pj1, pj2, pj3):
    agregar_miembro(comp_33, p)
listar_miembros(comp_33)
print(f"Vida total: {total_vida(comp_33)}")


titulo(34, "El Anillo Único (Encapsulamiento por convención)")


def crear_anillo():
    # Prefijo "_" simula atributos privados
    return {"_portador_actual": None, "_nivel_corrupcion": 0}


def cambiar_portador(anillo, nuevo):
    anillo["_portador_actual"] = nuevo
    anillo["_nivel_corrupcion"] += 10
    print(
        f"{nuevo} es ahora el portador (corrupción: {anillo['_nivel_corrupcion']})")
    if anillo["_nivel_corrupcion"] >= 100:
        print("El portador se ha convertido en Gollum.")


def get_corrupcion(anillo):
    return anillo["_nivel_corrupcion"]


anillo_34 = crear_anillo()
for portador in ["Sauron", "Isildur", "Gollum", "Bilbo", "Frodo"]:
    cambiar_portador(anillo_34, portador)


titulo(35, "La Batalla del Abismo de Helm")


def crear_guerrero(nombre, vida=100, ataque=25):
    p = crear_personaje(nombre, "Humano", 30, vida)
    p["ataque"] = ataque
    return p


def crear_orco(nombre, vida=80, ataque=20):
    p = crear_personaje(nombre, "Orco", 10, vida)
    p["ataque"] = ataque
    return p


guerrero_35 = crear_guerrero("Éomer")
orco_35 = crear_orco("Grishnákh")
turno = 1
while esta_vivo_27(guerrero_35) and esta_vivo_27(orco_35):
    recibir_dano_27(orco_35, guerrero_35["ataque"])
    recibir_dano_27(guerrero_35, orco_35["ataque"])
    print(
        f"Turno {turno}: guerrero vida={guerrero_35['vida']}, orco vida={orco_35['vida']}")
    turno += 1
ganador = guerrero_35["nombre"] if esta_vivo_27(
    guerrero_35) else orco_35["nombre"]
print(f"Ganador: {ganador}")


titulo(36, "El Ejército de Mordor")


def crear_ejercito():
    return {"orcos": []}


def reclutar(ejercito, orco):
    ejercito["orcos"].append(orco)


def bajas(ejercito):
    return sum(1 for o in ejercito["orcos"] if not esta_vivo_27(o))


def fuerza_total(ejercito):
    return sum(o["ataque"] for o in ejercito["orcos"] if esta_vivo_27(o))


def atacar_fortaleza(ejercito, resistencia):
    if fuerza_total(ejercito) > resistencia:
        print("¡La fortaleza cae!")
    else:
        print("La fortaleza resiste.")


ejercito_36 = crear_ejercito()
for i in range(5):
    reclutar(ejercito_36, crear_orco(f"Orco{i}"))
print(f"Bajas: {bajas(ejercito_36)}, Fuerza total: {fuerza_total(ejercito_36)}")
atacar_fortaleza(ejercito_36, 90)


titulo(37, "Los Nazgûl (jerarquía Personaje -> Humano -> Rey -> Nazgul)")


def crear_nazgul(nombre):
    p = crear_personaje(nombre, "Nazgûl", 4000)
    p["tipo"] = "Humano -> Rey -> Nazgul"
    return p


def grito_aterrador(nazgul, lista_personajes):
    print(f"{nazgul['nombre']} lanza su grito aterrador")
    for p in lista_personajes:
        recibir_dano_27(p, 15)


witch_king = crear_nazgul("Rey Brujo de Angmar")
victimas = [crear_guerrero("Soldado1"), crear_guerrero("Soldado2")]
grito_aterrador(witch_king, victimas)
print([v["vida"] for v in victimas])


titulo(38, "El Contador de Objetos")
total_creados_38 = 0


def crear_personaje_contado(nombre, raza, edad):
    global total_creados_38
    total_creados_38 += 1
    return crear_personaje(nombre, raza, edad)


def censo():
    print(f"Existen {total_creados_38} personajes en la Tierra Media")


nombres_38 = ["Frodo", "Sam", "Merry", "Pippin", "Aragorn", "Legolas", "Gimli"]
for n in nombres_38:
    crear_personaje_contado(n, "Desconocida", 50)
censo()


titulo(39, "El Sistema Completo de la Tierra Media (sin clases)")
comp_39 = crear_compania("Compañía Final")
generadores = [
    lambda: crear_hobbit("Frodo", 33, 7),
    lambda: crear_elfo("Legolas", 2931, 99),
    lambda: crear_enano("Gimli", 139, 80),
    lambda: crear_guerrero("Aragorn"),
    lambda: crear_mago("Gandalf", 2019),
    lambda: crear_hobbit("Sam", 38, 7),
]
for gen in generadores:
    p = gen()
    p.setdefault("arma", crear_arma("Espada", 15, "acero"))
    agregar_miembro(comp_39, p)

for etapa in range(1, 6):
    print(f"-- Etapa {etapa} --")
    for m in comp_39["miembros"]:
        if esta_vivo_27(m):
            dano_random = random.randint(0, 15)
            recibir_dano_27(m, dano_random)

print("Estado final de la Compañía:")
for m in comp_39["miembros"]:
    estado = "vivo" if esta_vivo_27(m) else "caído"
    print(f"{m['nombre']}: {estado} (vida {m['vida']})")


# ============================================================
# NIVEL 4 — LOS PERGAMINOS
# ============================================================

titulo(40, "El Diccionario de la Compañía")
compania_dic = {"Frodo": "Hobbit", "Legolas": "Elfo",
                "Gimli": "Enano", "Aragorn": "Humano"}
print(f"Claves: {list(compania_dic.keys())}")
print(f"Valores: {list(compania_dic.values())}")
for k, v in compania_dic.items():
    print(f"{k}: {v}")
compania_dic["Boromir"] = "Humano"
del compania_dic["Boromir"]
print(f"¿Sauron está? {'Sauron' in compania_dic}")


titulo(41, "La Ficha Completa (Diccionarios Anidados)")
personajes_41 = {
    "Aragorn": {"raza": "Humano", "edad": 87, "arma": "Andúril", "vida": 100},
    "Legolas": {"raza": "Elfo", "edad": 2931, "arma": "Arco", "vida": 100},
}
print(f"Edad de Legolas: {personajes_41['Legolas']['edad']}")
personajes_41["Aragorn"]["arma"] = "Andúril reforjada"
personajes_41["Gimli"] = {"raza": "Enano",
                          "edad": 139, "arma": "Hacha", "vida": 100}
for nombre, datos in personajes_41.items():
    print(
        f"{nombre} | {datos['raza']} | {datos['edad']} años | arma: {datos['arma']} | vida: {datos['vida']}")


titulo(42, "El Contador de Palabras del Libro Rojo")
texto_42 = ("Un anillo para gobernarlos a todos un anillo para encontrarlos un anillo para "
            "atraerlos a todos y en las tinieblas atarlos")
conteo_palabras = {}
for palabra in texto_42.lower().split():
    conteo_palabras[palabra] = conteo_palabras.get(palabra, 0) + 1
top5 = sorted(conteo_palabras.items(), key=lambda x: x[1], reverse=True)[:5]
print(f"Top 5 palabras: {top5}")


titulo(43, "El Inventario del Reino")
armeria = {"espadas": 340, "arcos": 120, "hachas": 87, "lanzas": 200}


def agregar_arma(inv, nombre, cantidad):
    inv[nombre] = inv.get(nombre, 0) + cantidad


def usar_arma(inv, nombre, cantidad):
    if inv.get(nombre, 0) >= cantidad:
        inv[nombre] -= cantidad
    else:
        print(f"Stock insuficiente de {nombre}")


def stock_total(inv):
    return sum(inv.values())


def arma_mas_abundante(inv):
    return max(inv, key=inv.get)


agregar_arma(armeria, "escudos", 50)
usar_arma(armeria, "espadas", 40)
print(f"Stock total: {stock_total(armeria)}")
print(f"Arma más abundante: {arma_mas_abundante(armeria)}")


titulo(44, "El Registro de Batallas por Reino")
batallas = {
    "Gondor": [340, 120, 87],
    "Rohan": [500, 210],
    "Mordor": [1200, 890, 450, 300],
}
reino_mas_bajas = None
max_bajas = -1
for reino, lista_bajas in batallas.items():
    total_reino = sum(lista_bajas)
    promedio_reino = total_reino / len(lista_bajas)
    print(f"{reino}: total={total_reino}, promedio={promedio_reino:.2f}, batallas={len(lista_bajas)}")
    if total_reino > max_bajas:
        max_bajas, reino_mas_bajas = total_reino, reino
print(f"Reino con más bajas: {reino_mas_bajas}")


titulo(45, "El Validador de Nombres Élficos")
patron_elfico = re.compile(r"^[A-ZÁÉÍÓÚÑ][a-zA-ZÁÉÍÓÚÑáéíóúñë]{3,14}$")
for nombre_prueba in ["Galadriel", "legolas", "Ar", "Elrond99", "Nínuiel"]:
    valido = bool(patron_elfico.match(nombre_prueba))
    print(f"{nombre_prueba}: {'válido' if valido else 'inválido'}")


titulo(46, "El Descifrador de Runas")
mensaje_46 = ("El ejercito de 340 orcos partio el 03/12/3019 desde la Torre 7 hacia "
              "Minas Tirith con 12 trolls")
numeros = re.findall(r"\d+(?:/\d+/\d+)?", mensaje_46)
fechas = re.findall(r"\d{2}/\d{2}/\d{4}", mensaje_46)
mayusculas = re.findall(r"\b[A-Z][a-zA-Z]*\b", mensaje_46)
print(f"Números: {numeros}")
print(f"Fechas: {fechas}")
print(f"Palabras con mayúscula: {mayusculas}")


titulo(47, "Los Mensajeros de Gondor")
patron_email = re.compile(r"^[\w.+-]+@[\w-]+\.[a-zA-Z]{2,}$")
patron_telefono = re.compile(r"^\+56 9 \d{4} \d{4}$")
datos_47 = ["aragorn@gondor.me", "gandalf_gris@istari", "legolas@bosquenegro.elf",
            "+56 9 8765 4321", "12345"]
for dato in datos_47:
    if patron_email.match(dato):
        tipo = "email válido"
    elif patron_telefono.match(dato):
        tipo = "teléfono válido"
    else:
        tipo = "no reconocido"
    print(f"{dato}: {tipo}")


titulo(48, "La Censura de Mordor")
texto_48 = "Sauron observa. Sauron espera. El poder de Sauron crece cada dia."
apariciones = len(re.findall(r"Sauron", texto_48))
texto_censurado = re.sub(r"Sauron", "[EL INNOMBRABLE]", texto_48)
texto_dos_primeras = re.sub(r"Sauron", "[EL INNOMBRABLE]", texto_48, count=2)
print(f"Apariciones: {apariciones}")
print(f"Censurado completo: {texto_censurado}")
print(f"Solo 2 primeras: {texto_dos_primeras}")


titulo(49, "El Parser del Pergamino Antiguo")
pergamino = """nombre:Frodo|raza:Hobbit|edad:33|arma:Dardo
nombre:Legolas|raza:Elfo|edad:2931|arma:Arco
nombre:Gimli|raza:Enano|edad:139|arma:Hacha"""

registros = []
for linea in pergamino.strip().split("\n"):
    campos = dict(re.findall(r"(\w+):([^|]+)", linea))
    registros.append(campos)

print(f"{'Nombre':<10}{'Raza':<10}{'Edad':<8}{'Arma':<10}")
for r in registros:
    print(f"{r['nombre']:<10}{r['raza']:<10}{r['edad']:<8}{r['arma']:<10}")


titulo(50, "El Concilio Final (versión sin POO)")
base_datos_personajes = {}
contador_id_50 = 0


def registrar_personaje_50(nombre, raza, edad):
    global contador_id_50
    contador_id_50 += 1
    base_datos_personajes[nombre] = {
        "raza": raza, "edad": edad, "vida": 100, "_id": contador_id_50}


def listar_personajes_50():
    for nombre, d in base_datos_personajes.items():
        print(f"{nombre} | {d['raza']} | {d['edad']} años | vida {d['vida']}")


def buscar_por_nombre_50(fragmento):
    patron = re.compile(fragmento, re.IGNORECASE)
    return [n for n in base_datos_personajes if patron.search(n)]


def estadisticas_50():
    if not base_datos_personajes:
        print("Sin personajes registrados.")
        return
    edades = [d["edad"] for d in base_datos_personajes.values()]
    razas = [d["raza"] for d in base_datos_personajes.values()]
    raza_comun = max(set(razas), key=razas.count)
    print(f"Promedio de edad: {sum(edades)/len(edades):.2f}")
    print(f"Raza más común: {raza_comun}")
    print(f"Total de personajes: {len(base_datos_personajes)}")


def simular_batalla_50(nombre1, nombre2):
    try:
        p1, p2 = base_datos_personajes[nombre1], base_datos_personajes[nombre2]
        while p1["vida"] > 0 and p2["vida"] > 0:
            p2["vida"] = max(0, p2["vida"] - random.randint(5, 20))
            if p2["vida"] > 0:
                p1["vida"] = max(0, p1["vida"] - random.randint(5, 20))
        ganador = nombre1 if p1["vida"] > 0 else nombre2
        print(f"Ganador de la batalla: {ganador}")
    except KeyError as e:
        print(f"Error: personaje no encontrado {e}")


def eliminar_personaje_50(nombre):
    try:
        del base_datos_personajes[nombre]
        print(f"{nombre} eliminado.")
    except KeyError:
        print("Ese personaje no existe.")


# Demostración automática del menú (sin bloquear con input en la demo)
registrar_personaje_50("Frodo", "Hobbit", 33)
registrar_personaje_50("Aragorn", "Humano", 87)
registrar_personaje_50("Legolas", "Elfo", 2931)
listar_personajes_50()
print(f"Búsqueda 'fro': {buscar_por_nombre_50('fro')}")
estadisticas_50()
simular_batalla_50("Frodo", "Aragorn")
eliminar_personaje_50("Legolas")

print("\n(Para usar el menú interactivo real, descomenta el bucle 'while' con input() al final del archivo)")
# while True:
#     print("1.Registrar 2.Listar 3.Buscar 4.Batalla 5.Estadísticas 6.Eliminar 0.Salir")
# op = input("Opción: ")
#     if op == "0":
#         break
