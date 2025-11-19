
import tkinter as tk

# --- Dictionnaire des notes ---
notes = {
    "UE1": {"R101": 14, "R102": 12, "SAE11": 13},
    "UE2": {"R201": 10, "R202": 15, "SAE21": 14},
    "UE3": {"R301": 16, "R302": 17, "SAE31": 15}
}

# --- Fonction de calcul ---
def calculer_moyennes():
    resultat_text.delete("1.0", tk.END)
    for ue, matieres in notes.items():
        moyenne = sum(matieres.values()) / len(matieres)
        resultat_text.insert(tk.END, f"{ue} → Moyenne : {moyenne:.2f}\n")

# --- Fenêtre principale ---
fenetre = tk.Tk()
fenetre.title("Calcul des Moyennes des UE")
fenetre.geometry("400x300")

# --- Titre ---
label_titre = tk.Label(fenetre, text="Notes par matière", font=("Arial", 14, "bold"))
label_titre.pack(pady=10)

# --- Afficher les matières et leurs notes ---
for ue, matieres in notes.items():
    label = tk.Label(fenetre, text=f"{ue} : {', '.join([f'{m}={n}' for m,n in matieres.items()])}")
    label.pack()

# --- Bouton de calcul ---
btn_calcul = tk.Button(fenetre, text="Calculer les moyennes", command=calculer_moyennes)
btn_calcul.pack(pady=10)

# --- Zone d’affichage des résultats ---
resultat_text = tk.Text(fenetre, height=5, width=40)
resultat_text.pack()

fenetre.mainloop()