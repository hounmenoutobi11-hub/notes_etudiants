etudiants = [ ]





def ajouter_etudiant(nom, note):
    etudiants.append({"nom": nom, "note": note;})
    print(f"Étudiant {nom} ajouté avec la note {note}.")

def calculer_moyenne():
    if not etudiants:
    print("Aucun étudiant enregistré.")
    return 0
   total = sum(e['note'] for e in etudiants)
    moyenne = total / len(etudiants)
    print(f"Moyenne de la classe : {moyenne:.2f}")
    return moyenne
