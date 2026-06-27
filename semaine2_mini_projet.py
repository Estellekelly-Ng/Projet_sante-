# MINI PROJET
 
# SECTION A : CONSTANTES NATIONALES ET NORMES OMS  
 
TAUX_EUR_FCFA              = 655.957
TAUX_USD_FCFA              = 600.0
SEUIL_OMS_DENSITE_MEDICALE = 2.3
SEUIL_OMS_COUVERTURE_VACCIN = 95.0
SEUIL_MORTALITE_ALERTE     = 2.0
SEUIL_RUPTURE_STOCK_JOURS  = 30
 
 # DEPARTEMENT CONGO TROUVE SUR GOOGLE
DEPARTEMENTS_CONGO = [
    'Brazzaville', 'Pointe-Noire', 'Bouenza',    'Cuvette',
    'Cuvette-Ouest', 'Kouilou',    'Lekoumou',   'Likouala',
    'Niari',        'Plateaux',    'Pool',        'Sangha'
]
 
 
# SECTION B : VARIABLES DES 5 HOPITAUX 

h1_nom             = 'CHU de Brazzaville'
h1_ville           = 'Brazzaville'
h1_departement     = 'Brazzaville'
h1_type            = 'CHU'
h1_nb_lits         = 320
h1_nb_lits_occupes = 298
h1_nb_medecins     = 47
h1_nb_infirmiers   = 123
h1_population_zone = 1_800_000
h1_budget_fcfa     = 245_000_000.0
 
h2_nom             = 'Hopital General de Pointe-Noire'
h2_ville           = 'Pointe-Noire'
h2_departement     = 'Kouilou'
h2_type            = 'Hopital General'
h2_nb_lits         = 180
h2_nb_lits_occupes = 143
h2_nb_medecins     = 22
h2_nb_infirmiers   = 58
h2_population_zone = 800_000
h2_budget_fcfa     = 87_450_000.0
 
h3_nom             = 'Hopital de Dolisie'
h3_ville           = 'Dolisie'
h3_departement     = 'Niari'
h3_type            = 'Hopital Regional'
h3_nb_lits         = 95
h3_nb_lits_occupes = 91
h3_nb_medecins     = 8
h3_nb_infirmiers   = 40
h3_population_zone = 350_000
h3_budget_fcfa     = 52_000_000.0
 
h4_nom             = 'Hopital de District Owando'
h4_ville           = 'Owando'
h4_departement     = 'Cuvette'
h4_type            = 'Hopital de District'
h4_nb_lits         = 45
h4_nb_lits_occupes = 32
h4_nb_medecins     = 3
h4_nb_infirmiers   = 18
h4_population_zone = 150_000
h4_budget_fcfa     = 18_000_000.0
 
h5_nom             = "Centre de Sante d'Impfondo"
h5_ville           = 'Impfondo'
h5_departement     = 'Likouala'
h5_type            = 'Centre de Sante'
h5_nb_lits         = 20
h5_nb_lits_occupes = 19
h5_nb_medecins     = 1
h5_nb_infirmiers   = 9
h5_population_zone = 80_000
h5_budget_fcfa     = 8_500_000.0
 
 
# SECTION C : VARIABLES MEDICAMENTS  
m1_nom           = 'Artemether-Lumefantrine'
m1_stock         = 3200
m1_seuil_rupture = 2000
m1_cout_unitaire = 3500.0
 
m2_nom           = 'Amoxicilline 500mg'
m2_stock         = 950
m2_seuil_rupture = 800
m2_cout_unitaire = 850.0
 
m3_nom           = 'Paracetamol 500mg'
m3_stock         = 12400
m3_seuil_rupture = 3000
m3_cout_unitaire = 120.0
 
m4_nom           = 'SRO (sachets)'
m4_stock         = 4200
m4_seuil_rupture = 5000
m4_cout_unitaire = 125.0
 
m5_nom           = 'Vaccin DTP-HepB-Hib'
m5_stock         = 820
m5_seuil_rupture = 1000
m5_cout_unitaire = 8500.0
 
 

# SECTION D : CALCULS  KPIs 

 
total_medecins   = h1_nb_medecins + h2_nb_medecins + h3_nb_medecins + h4_nb_medecins + h5_nb_medecins
total_population = h1_population_zone + h2_population_zone + h3_population_zone + h4_population_zone + h5_population_zone
 
densite_medicale_nationale = round((total_medecins / total_population) * 1000, 2)
 
taux_occ_h1 = round(h1_nb_lits_occupes / h1_nb_lits * 100, 2)
taux_occ_h2 = round(h2_nb_lits_occupes / h2_nb_lits * 100, 2)
taux_occ_h3 = round(h3_nb_lits_occupes / h3_nb_lits * 100, 2)
taux_occ_h4 = round(h4_nb_lits_occupes / h4_nb_lits * 100, 2)
taux_occ_h5 = round(h5_nb_lits_occupes / h5_nb_lits * 100, 2)
 
taux_occupation_moyen = round(
    (taux_occ_h1 + taux_occ_h2 + taux_occ_h3 + taux_occ_h4 + taux_occ_h5) / 5, 2
)
 
valeur_stock_m1    = m1_stock * m1_cout_unitaire
valeur_stock_m2    = m2_stock * m2_cout_unitaire
valeur_stock_m3    = m3_stock * m3_cout_unitaire
valeur_stock_m4    = m4_stock * m4_cout_unitaire
valeur_stock_m5    = m5_stock * m5_cout_unitaire
valeur_totale_stock = valeur_stock_m1 + valeur_stock_m2 + valeur_stock_m3 + valeur_stock_m4 + valeur_stock_m5