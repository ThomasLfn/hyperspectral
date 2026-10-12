import os
import tkinter as tk
from tkinter import filedialog
from spectral import open_image
import spectral as sp
import scipy.io as sio
import numpy as np
import matplotlib.pyplot as plt

def charger_et_verifier_plusieurs_images():
    # Initialise tkinter pour la fenêtre de sélection
    root = tk.Tk()
    root.withdraw()
    
    print("📂 Ouverture de la fenêtre de sélection multiple...")
    # askopenfilenames (avec un 's') permet de sélectionner plusieurs fichiers à la fois
    chemins_fichiers = filedialog.askopenfilenames(
        title="Sélectionnez un ou plusieurs fichiers images hyperspectrales",
        initialdir="datasets",
        filetypes=[
            ("Fichiers hyperspectraux", "*.lan *.mat *.GIS"),
            ("Fichiers MATLAB", "*.mat"),
            ("Fichiers LAN", "*.lan"),
            ("Tous les fichiers", "*.*")
        ]
    )
    
    if not chemins_fichiers:
        print("⚠️ Aucun fichier sélectionné.")
        return

    print(f"\n📂 {len(chemins_fichiers)} fichier(s) sélectionné(s). Traitement en cours...\n")
    
    # Boucle sur chaque fichier sélectionné dans la fenêtre
    for chemin_fichier in chemins_fichiers:
        print(f"--------------------------------------------------")
        print(f"🔍 Analyse de : {os.path.basename(chemin_fichier)}")
        extension = os.path.splitext(chemin_fichier)[1].lower()
        
        try:
            img = None
            
            # --- CAS 1 : Fichier .lan ---
            if extension == '.lan':
                img = open_image(chemin_fichier)
                
            # --- CAS 2 : Fichier .mat ---
            elif extension == '.mat':
                mat_data = sio.loadmat(chemin_fichier)
                cles_potentielles = [k for k in mat_data.keys() if not k.startswith('__')]
                
                if not cles_potentielles:
                    print(f"   ❌ Erreur : Aucune donnée valide trouvée dans le .mat")
                    continue
                
                nom_variable = cles_potentielles[0]
                if len(cles_potentielles) > 1:
                    for k in cles_potentielles:
                        if len(mat_data[k].shape) == 3:
                            nom_variable = k
                            break
                            
                img = mat_data[nom_variable]
                print(f"   -> Variable MATLAB sélectionnée : '{nom_variable}'")
                
            else:
                print(f"   ❌ Format non pris en charge : {extension}")
                continue

            # Affichage des dimensions communes
            print(f"   -> Dimensions (Lignes, Colonnes, Bandes) : {img.shape}")
            
            if len(img.shape) == 3:
                print(f"   -> Nombre de bandes spectrales : {img.shape[2]}")
                
                # Affichage graphique (ouvre une fenêtre par image sélectionnée)
                if isinstance(img, np.ndarray):
                    plt.figure(figsize=(6, 5))
                    b_max = img.shape[2] - 1
                    apercu = img[:, :, [min(29, b_max), min(19, b_max), min(9, b_max)]]
                    apercu = (apercu - apercu.min()) / (apercu.max() - apercu.min() + 1e-8)
                    plt.imshow(apercu)
                    plt.title(f"{os.path.basename(chemin_fichier)}")
                    plt.axis('off')
                    plt.show(block=False)
                else:
                    sp.imshow(img)
            
            print(f"   ✨ Succès pour ce fichier.")
            
        except Exception as e:
            print(f"   ❌ Erreur lors du traitement de ce fichier : {e}")

    print(f"\n--------------------------------------------------")
    input("👉 Tous les fichiers ont été traités. Appuyez sur ENTRÉE dans le terminal pour fermer...")

if __name__ == "__main__":
    charger_et_verifier_plusieurs_images()
