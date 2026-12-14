loyer_1 = float(input("loyer 1 par mois? "))
loyer_2 = float(input("loyer 2 par mois? "))
loyer_3 = float(input("loyer 3 par mois? "))

revenus_annuels = (loyer_1 + loyer_2 + loyer_3) * 12
print("revenus par annee :", revenus_annuels)

taxes = float(input("taxes par annee? "))
assurances = float(input("assurance par annee? "))     
chauffage = float(input("chauffage par annee? "))   

depenses_annuels = (taxes + assurances + chauffage) 
print("depense par annee :", depenses_annuels)
revenu_net = revenus_annuels - depenses_annuels
paiements_hypotheque = float(input("paiements hypotheque par annee? "))
rcd = revenu_net / paiements_hypotheque
print("rcd :", rcd)
print("rcd :", round(rcd, 2))
if rcd >1.2 :
    print("dossier acceptable")
else : 
    print("dossier refuse biatch")