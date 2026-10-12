import os
from spectral import open_image
import spectral as sp
import matplotlib.pyplot as plt

def verifier_image_lan():
    dossier_test = os.path.join("datasets", "test")
    
    if not os.path.exists(dossier_test):
        print(f"❌ Erreur : Le dossier '{dossier_test}' n'existe pas.")
        return

    # Récupération de tous les fichiers .lan du dossier
    fichiers_lan = [f for f in os.listdir(dossier_test) if f.endswith('.lan')]

    if not fichiers_lan:
        print(f"⚠️ Aucun fichier .lan trouvé dans {dossier_test}.")
        return

    # S'il n'y a qu'un seul fichier, on le sélectionne directement
    if len(fichiers_lan) == 1:
        nom_lan = fichiers_lan[0]
        print(f"📂 Un seul fichier trouvé, sélection automatique : {nom_lan}")
    else:
        # S'il y a plusieurs fichiers, on propose un choix interactif
        print(f"📂 Plusieurs fichiers .lan détectés dans {dossier_test} :")
        for i, nom in enumerate(fichiers_lan):
            print(f"   [{i}] {nom}")
        
        while True:
            try:
                choix = input(f"👉 Entrez le numéro du fichier à charger (0 à {len(fichiers_lan)-1}) : ")
                index = int(choix)
                if 0 <= index < len(fichiers_lan):
                    nom_lan = fichiers_lan[index]
                    break
                else:
                    print("❌ Numéro invalide, réessayez.")
            except ValueError:
                print("❌ Veuillez entrer un nombre valide.")

    chemin_lan = os.path.join(dossier_test, nom_lan)
    print(f"\n📂 Chargement de l'image hyperspectrale : {nom_lan} ...")
    
    try:
        # Ouverture via Spectral Python
        img = open_image(chemin_lan)
        
        print(f"   -> Dimensions (Lignes, Colonnes, Bandes) : {img.shape}")
        print(f"   -> Nombre de bandes spectrales : {img.shape[2]}")
        
        # Affichage avec Spectral Python
        sp.imshow(img, bands=(29, 19, 9))
        
        print(f"   ✨ Succès ! Fenêtre ouverte.")
        
        # Bloque le script dans le terminal jusqu'à ce que vous appuyiez sur Entrée
        input("👉 Appuyez sur ENTRÉE dans le terminal pour fermer le programme...")
        
    except Exception as e:
        print(f"   ❌ Erreur lors de l'ouverture : {e}")

if __name__ == "__main__":
    verifier_image_lan()
