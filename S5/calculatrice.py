# --- CALCULATRICE SIMPLE ---

# on demande les deux nombres a l'utilisateur
# float() permet d'accepter aussi les nombres a virgule (ex: 3.5)
nombre_1 = float(input('Entrez le premier nombre : '))
operation = input('Choisissez une operation (+, -, *, /) : ')
nombre_2 = float(input('Entrez le deuxieme nombre : '))

# on verifie quelle operation a ete choisie et on calcule le resultat
if operation == '+':
    resultat = nombre_1 + nombre_2
elif operation == '-':
    resultat = nombre_1 - nombre_2
elif operation == '*':
    resultat = nombre_1 * nombre_2
elif operation == '/':
    # on evite la division par zero
    if nombre_2 != 0:
        resultat = nombre_1 / nombre_2
    else:
        resultat = 'Erreur : impossible de diviser par zero'
else:
    resultat = 'Erreur'

# on affiche le resultat final
print('Resultat :', resultat)