print('''Vamos a resolver el lanzamiento de un dado, donde vamos a lanzar un dado de 6 caras
y definir el Espacio Muestral, y luego calcular la probabilidad de, por ejemplo, obtener un
número par.''')

# Definimos el Espacio Muestral
espacio_muestral = {1,2,3,4,5,6}

# Definimos el evento de obtener un número par
evento_par = {2,4,6}

# Calculamos la probabilidad de obtener un número par al tirar el dado
probabilidad_par = len(evento_par)/len(espacio_muestral)

print(espacio_muestral)
print(evento_par)
print(probabilidad_par)