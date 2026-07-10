# declaration des differentes variables
# 1 pour determiner les differents tautaux
total_suspects  = 0
total_confirmes = 0
total_deces     = 0
total_actifs    = 0

# pour classifier les zones selon le niveau d'alerte
zones_vertes    = 0
zones_jaunes    = 0
zones_oranges   = 0
zones_rouges    = 0

# le nombre de DS 
nb_districts    = 9

# a chaque veux faire afficher les 9 DS
for i in range(1, nb_districts + 1):
    print('--- District', i, '---')
    nom_district = input('Nom du district : ')
    suspects = int(input('Cas suspects : '))
    confirmes = int(input('Cas confirmes : '))
    deces = int(input('Deces : '))

    # on calcul le nombre de cas actifs
    cas_actifs = confirmes - deces

    # on cacul le taux de letalite
    if confirmes > 0:
        letalite = (deces / confirmes) * 100
    else:
        letalite = 0

    # on determine le niveau d'alerte selon le nombre de cas confirmes
    if confirmes >= 10:
        alerte = 'ROUGE'
        zones_rouges = zones_rouges + 1
    elif confirmes >= 5:
        alerte = 'ORANGE'
        zones_oranges = zones_oranges + 1
    elif confirmes >= 2:
        alerte = 'JAUNE'
        zones_jaunes = zones_jaunes + 1
    else:
        alerte = 'VERT'
        zones_vertes = zones_vertes + 1

    # on ajoute les chiffres de ce district aux totaux nationaux
    total_suspects = total_suspects + suspects
    total_confirmes = total_confirmes + confirmes
    total_deces = total_deces + deces
    total_actifs = total_actifs + cas_actifs
    
    # on affiche les resultats de ce district
    print(' Alerte :', alerte)
    print(' Actifs :', cas_actifs)
    print(' Letalite :', round(letalite, 1), '%')
    print()

# on affiche les resultats
print('=======================================')
print(' RAPPORT NATIONAL MPOX 2025 ')
print('=======================================')
print('Districts analyses :', nb_districts)
print('Total suspects :', total_suspects)
print('Total confirmes :', total_confirmes)
print('Total deces :', total_deces)
print('Total cas actifs :', total_actifs)
print('Zones VERTES :', zones_vertes)
print('Zones JAUNES :', zones_jaunes)
print('Zones ORANGES :', zones_oranges)
print('Zones ROUGES :', zones_rouges)
print('=======================================')