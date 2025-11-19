
import tkinter as tk
from tkinter import ttk
import numpy as np
import matplotlib.pyplot as plt

# Permet d'intégrer une figure matplotlib dans Tkinter
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# ====== DONNÉES : matières et coefficients ======

# Liste des matières
matieres = [f"R{i}" for i in range(101, 116)] + [f"SAÉ{i}" for i in range(11, 17)]

# Matrice des coefficients : 21 lignes (matières) x 3 colonnes (UE1, UE2, UE3)
C = np.array([
    [10, 4, 4],
    [10, 0, 0],
    [7,  2, 2],
    [7,  8, 0],
    [0,  6, 0],
    [5,  0, 5],
    [0,  0, 15],
    [6,  0, 6],
    [0,  0, 4],
    [5,  5, 5],
    [4,  5, 5],
    [2,  2, 2],
    [5,  9, 0],
    [5,  9, 0],
    [0,  3, 3],
    [20, 0, 0],
    [20, 0, 0],
    [0, 29, 0],
    [0,  0, 20],
    [0,  0, 20],
    [7,  7, 7]
], dtype=float)

assert len(matieres) == C.shape[0], "Erreur : matieres et C n'ont pas la même taille"


# ====== FENÊTRE TKINTER ======

root = tk.Tk()
root.title("Notes, moyennes et graphique")

# Frame principale (tout sera dedans)
frame_main = ttk.Frame(root, padding=10)
frame_main.pack(fill="both", expand=True)

# ---- Titre ----
ttk.Label(
    frame_main,
    text="Saisie des notes (sur 20)",
    font=("Arial", 14, "bold")
).grid(row=0, column=0, columnspan=3, pady=10)

# ---- En-têtes ----
ttk.Label(frame_main, text="Matière", font=("Arial", 10, "bold")).grid(
    row=1, column=0, padx=5, pady=5, sticky="w"
)
ttk.Label(frame_main, text="Note", font=("Arial", 10, "bold")).grid(
    row=1, column=1, padx=5, pady=5
)

# Dictionnaire pour stocker les Entry de chaque matière
entries_notes = {}

# Création des lignes de saisie
for i, mat in enumerate(matieres):
    r = i + 2                       # on commence à la ligne 2 (0 et 1 déjà utilisées)
    ttk.Label(frame_main, text=mat).grid(
        row=r, column=0, sticky="w", padx=5, pady=2
    )
    e = ttk.Entry(frame_main, width=6)
    e.grid(row=r, column=1, padx=5, pady=2)
    entries_notes[mat] = e


# ====== ZONE RÉSULTATS (moyennes + graphique dans la même zone) ======

# Label pour les moyennes
label_resultats = ttk.Label(frame_main, text="", font=("Arial", 11))
label_resultats.grid(
    row=0, column=2, sticky="nw", padx=40, pady=(10, 5)
)

# Frame pour accueillir le graphique (toujours au même endroit)
frame_graphique = ttk.Frame(frame_main)
frame_graphique.grid(
    row=1, column=2, sticky="nw", padx=40, pady=5
)

# Variable globale pour garder la dernière figure Tkinter
canvas_figure = None


# ====== FONCTIONS ======

def lire_notes():
    """
    Lit toutes les notes saisies dans les Entry.
    - Si la case est vide -> on met 0.
    - Si la valeur est invalide (texte) -> on met 0.
    Retourne un vecteur numpy de taille 21.
    """
    valeurs = []
    for mat in matieres:
        txt = entries_notes[mat].get().strip()
        if txt == "":
            note = 0.0
        else:
            try:
                note = float(txt)
            except ValueError:
                note = 0.0
        valeurs.append(note)
    return np.array(valeurs, dtype=float)


def calculer_moyennes():
    """
    Calcule les moyennes pondérées pour les 3 UE.
    Met à jour le label_resultats.
    Retourne un tableau numpy [moy_UE1, moy_UE2, moy_UE3].
    """
    notes = lire_notes()         
    num = np.dot(notes, C)       # produit notes * C -> shape (3,)
    den = C.sum(axis=0)          # somme des coefficients de chaque UE
    moyennes = num / den         # moyenne pondérée

    # Mise à jour du texte affiché
    txt = (
        f"Moyenne UE1 : {moyennes[0]:.2f} / 20\n"
        f"Moyenne UE2 : {moyennes[1]:.2f} / 20\n"
        f"Moyenne UE3 : {moyennes[2]:.2f} / 20"
    )
    label_resultats.config(text=txt)

    return moyennes


def afficher_graphique():
    """
    Affiche le graphique des moyennes dans la frame_graphique,
    au même endroit à chaque fois (dans la fenêtre Tkinter).
    """
    global canvas_figure

    moy = calculer_moyennes()   # on recalcule les moyennes

    # Crée une nouvelle figure matplotlib
    fig, ax = plt.subplots(figsize=(4, 3))
    ax.bar(["UE1", "UE2", "UE3"], moy)
    ax.set_ylim(0, 20)
    ax.set_ylabel("Note / 20")
    ax.set_title("Moyennes pondérées par UE")

    # S'il y a déjà une figure affichée, on la détruit
    if canvas_figure is not None:
        canvas_figure.get_tk_widget().destroy()

    # Intégration de la figure dans Tkinter
    canvas_figure = FigureCanvasTkAgg(fig, master=frame_graphique)
    canvas_figure.draw()
    canvas_figure.get_tk_widget().pack()

    # Optionnel : on peut fermer la figure côté matplotlib pour éviter des warnings
    plt.close(fig)


# ====== BOUTONS ======

btn_frame = ttk.Frame(frame_main)
btn_frame.grid(
    row=2, column=2, sticky="nw", padx=40, pady=5
)

# Bouton pour calculer seulement les moyennes (sans graphique)
ttk.Button(btn_frame, text="Calculer les moyennes", command=calculer_moyennes).grid(
    row=0, column=0, padx=5
)

# Bouton pour calculer + afficher le graphique dans la même fenêtre
ttk.Button(btn_frame, text="Calculer + Graphique", command=afficher_graphique).grid(
    row=0, column=1, padx=5
)

root.mainloop()