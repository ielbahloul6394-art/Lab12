import numpy as np
noms = np.array(["Alice", "Bob", "Chloé", "David"])
notes = np.array([
    [14.5, 16.0, 13.0],  # Alice
    [11.0, 10.5, 12.5],  # Bob
    [17.0, 18.5, 16.5],  # Chloé
    [9.0, 11.0, 10.0]    # David
])

print("Étudiants :", noms)
print("Notes :\n", notes)
print("Shape notes :", notes.shape) # (4, 3)
moyenne_globale = np.mean(notes)
min_global = np.min(notes)
max_global = np.max(notes)
somme_globale = np.sum(notes)
ecart_type_global = np.std(notes)

print(f"Moyenne générale : {moyenne_globale:.2f}")
print(f"Minimum global : {min_global}")
print(f"Maximum global : {max_global}")
print(f"Somme globale : {somme_globale}")
print(f"Écart-type global : {ecart_type_global:.2f}")
moyennes_epreuves = np.mean(notes, axis=0)
mins_epreuves = np.min(notes, axis=0)
maxs_epreuves = np.max(notes, axis=0)
std_epreuves = np.std(notes, axis=0)

print("Moyennes par épreuve :", moyennes_epreuves)
print("Min par épreuve :", mins_epreuves)
print("Max par épreuve :", maxs_epreuves)
print("Écart-type par épreuve :", std_epreuves)


moyennes_etudiants = np.mean(notes, axis=1)
mins_etudiants = np.min(notes, axis=1)
maxs_etudiants = np.max(notes, axis=1)
std_etudiants = np.std(notes, axis=1)

print("Moyenne personnelle :", moyennes_etudiants)
print("Note min. personnelle :", mins_etudiants)
print("Note max. personnelle :", maxs_etudiants)
print("Dispersion personnelle :", std_etudiants)
idx_top_etudiant = np.argmax(moyennes_etudiants)
meilleur_etudiant = noms[idx_top_etudiant]
meilleure_moyenne = moyennes_etudiants[idx_top_etudiant]

print(f"Top étudiant : {meilleur_etudiant} ({meilleure_moyenne:.2f})")
epreuves = np.array(["E1", "E2", "E3"])
idx_epreuve_difficile = np.argmin(moyennes_epreuves)
epreuve_difficile = epreuves[idx_epreuve_difficile]
print(f"Épreuve la plus difficile : {epreuve_difficile} (moy. { moyennes_epreuves })")
