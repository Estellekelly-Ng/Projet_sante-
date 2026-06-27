# AKEINI ACADEMY - Challenge


# SECTION 1 : declaration des variables
# H1 Hopital District Kinkala
k_nom                  = 'HD Kinkala'
k_budget_trimestre     = 12_500_000
k_consultations_ext    = 1_847
k_hospitalisation      = 312
k_deces_hospitaliers   = 8
k_lits_totaux          = 45
k_lits_occupes         = 41
K_medecins_permanant   = 3
k_population_desservie = 85_000

# H2 CMS de Vindza
v_nom                  = 'CMS Vindza'
v_budget_trimestre     = 6_800_000
v_consultations_ext    = 923
v_hospitalisation      = 87
v_deces_hospitaliers   = 2
v_lits_totaux          = 20
v_lits_occupes         = 14
v_medecins_permanant   = 1
v_population_desservie = 42_000

# H3 hopitalcde Kindamba
ki_nom                  = 'H Kindamba'
ki_budget_trimestre     = 9_200_000
ki_consultations_ext    = 1_234
ki_hospitalisation      = 201
ki_deces_hospitaliers   = 11
ki_lits_totaux          = 35
ki_lits_occupes         = 33
ki_medecins_permanant   = 2
ki_population_desservie = 42_000

# SECTION 2 : calcul des KPI de chaque hoptal
# # formules utilisées
# cout moyen par patient = budget/consultation externes
# taux d'occupation = lits occupés/lits totaux * 100
# densité medicale = nb de medecin / pop * 1000
# taux de mortalité = nb de deces/ hospitalisations * 100

# H1 Hopital District Kinkala
k_cout_moyen       = round(k_budget_trimestre / k_consultations_ext, 2) 
k_taux_occupation  = round(k_lits_occupes/k_lits_totaux * 100, 2)
k_densite          = round(K_medecins_permanant/k_population_desservie * 1000,2)
k_mortalite        = round(k_deces_hospitaliers/k_hospitalisation * 100, 1)

# H2 CMS de Vindza
v_cout_moyen       = round(v_budget_trimestre/v_consultations_ext)
v_taux_occupation  = round(v_lits_occupes/v_lits_totaux * 100, 2)
v_densite          = round(v_medecins_permanant/v_population_desservie * 1000, 2)
v_mortalite        = round(v_deces_hospitaliers/v_hospitalisation * 100, 1)

# H3 hopital de Kindamba
ki_cout_moyen      = round(ki_budget_trimestre/ki_consultations_ext, 2)
ki_taux_occupation = round(ki_lits_occupes/ki_lits_totaux * 100, 2)
ki_densite         = round(ki_medecins_permanant/ki_population_desservie * 1000, 2)
ki_mortalite       = round(ki_deces_hospitaliers/ki_hospitalisation * 100, 1)

# SECTION 3 : identification des hopitaux en situation de crise
# pour qu'un hopital soit en situation critique : taux mortalite > 2% OU densite < 0.05
if k_mortalite > 2.0 or k_densite < 0.05:
    statut_k_mortalite = ' CRITIQUE'
else:
    statut_k_mortalite = 'Ok'
if v_mortalite > 2.0 or k_densite < 0.05:
    statut_v_mortalite = ' CRITIQUE'
else:
    statut_v_mortalite = 'Ok'
if ki_mortalite > 2.0 or k_densite < 0.05:
    statut_ki_mortalite = ' CRITIQUE'
else:
    statut_ki_mortalite = 'OK'

# SZECTION 4 : bonus
cout_medecin_trimestre  = 1_200_000     # en FCFA 
medecins_cible          = 5             # nb de medecin qu'on veut avoir
 
# Combien de medecins manquent-il dans chaque hopital ?
k_medecins_manquants   = medecins_cible - K_medecins_permanant 
v_medecins_manquants   = medecins_cible - v_medecins_permanant  
ki_medecins_manquants  = medecins_cible - ki_medecins_permanant 
 
# Cout total pour embaucher les medecins manquants
cout_recrutement_total = (
    k_medecins_manquants +
    v_medecins_manquants  +
    ki_medecins_manquants
) * cout_medecin_trimestre
 
# Budget total disponible pour les trois hopitaux sont :
budget_total = k_budget_trimestre + v_budget_trimestre + ki_budget_trimestre
 
if budget_total >= cout_recrutement_total:
    budget_statut = 'OUI, budget suffisant pour embaucher les medecins manquants'
else:
    budget_statut = 'NON, budget insuffisant pour embaucher les medecins manquants'

# PRESENTATION
print('=' *80)
print('---RAPPORT COMPARATIF — 3 HOPITAUX DU DEPARTEMENT DU POOL---')
print('Date      : 8 janvier 2026')
print('Demandeur : Dr. ELENGA Pascal')
print('=' * 80)
print(f'{'VARIABLES':<32} {k_nom:>14} {v_nom:>14} {ki_nom:>14}')
print(f'{'Budget':<32} {k_budget_trimestre:>14} {v_budget_trimestre:>14} {ki_budget_trimestre:>14}')
print(f'{'Consultation externe':<32} {k_consultations_ext:>14} {v_consultations_ext:>14} {ki_consultations_ext:>14}')
print(f'{'Hospitalisation':<32} {k_hospitalisation:>14} {v_hospitalisation:>14} {ki_hospitalisation:>14}')
print(f'{'Deces hospitalier':<32} {k_deces_hospitaliers:>14} {v_deces_hospitaliers:>14} {ki_deces_hospitaliers:>14}')
print(f'{'Lits totaux':<32} {k_lits_totaux:>14} {v_lits_totaux:>14} {ki_lits_totaux:>14}')
print(f'{'Lits occupes':<32} {k_lits_occupes:>14} {v_lits_occupes:>14} {ki_lits_occupes:>14}')
print(f'{'Medecins permanents':<32} {ki_medecins_permanant:>14} {v_medecins_permanant:>14} {ki_medecins_permanant:>14}')
print(f'{'Population':<32} {k_population_desservie:>14} {v_population_desservie:>14} {ki_population_desservie:>14}')
print('-' * 80)
print('KPIs')
print(f'{'Cout moyen/patient (FCFA)':<32} {k_cout_moyen:>14} {v_cout_moyen:>14} {ki_cout_moyen:>14}')
print(f'{'Taux occupation lit (%)':<32} {k_taux_occupation:>14} {v_taux_occupation:>14} {ki_taux_occupation:>14}')
print(f'{'Densite medicale':<32} {k_densite:>14} {v_densite:>14} {ki_densite:>14}')
print(f'{'Taux de mortalite (%)':<32} {k_mortalite:>14} {v_mortalite:>14} {ki_mortalite:>14}')
print('-' * 80)
print('STATUT')
print(f'{'Hopital District Kinkala :'} {statut_k_mortalite}')
print(f'{'CMS de Vindza            :'} {statut_v_mortalite}')
print(f'{'hopital de Kindamba      :'} {statut_ki_mortalite}')
print('=' * 80)
print('BUDET TOTAL :', budget_total, 'FCFA')
print('CONCLUSION  :', budget_statut)
print('=' * 80)
