import os
import subprocess
import sys
import venv

# 1. Définition des bibliothèques de base du projet
REQUIREMENTS = [
    "numpy>=1.22.0",
    "scipy>=1.8.0",
    "matplotlib>=3.5.0",
    "scikit-learn>=1.0.0",
    "spectral>=0.23.1",
    "jupyterlab>=3.0.0"
]

def main():
    print("--- 🚀 Initialisation de l'environnement du projet Hyperspectral ---")

    # Création du fichier requirements.txt
    print("[1/3] Création du fichier requirements.txt...")
    with open("requirements.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(REQUIREMENTS) + "\n")

    # Création de l'environnement virtuel 'venv'
    venv_dir = "venv"
    if not os.path.exists(venv_dir):
        print(f"[2/3] Création de l'environnement virtuel dans '{venv_dir}'...")
        venv.create(venv_dir, with_pip=True)
    else:
        print(f"[2/3] L'environnement virtuel '{venv_dir}' existe déjà.")

    # Détermination du chemin de l'exécutable pip dans le venv selon l'OS
    if sys.platform == "win32":
        pip_path = os.path.join(venv_dir, "Scripts", "pip")
    else:
        pip_path = os.path.join(venv_dir, "bin", "pip")

    # Installation des dépendances
    print("[3/3] Installation des bibliothèques de base via pip...")
    try:
        subprocess.check_call([pip_path, "install", "--upgrade", "pip"])
        subprocess.check_call([pip_path, "install", "-r", "requirements.txt"])
        print("\n✨ Environnement configuré avec succès !")
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Erreur lors de l'installation des dépendances : {e}", file=sys.stderr)
        sys.exit(1)

    # Instructions pour l'utilisateur
    print("\nPour activer l'environnement :")
    if sys.platform == "win32":
        print("  👉 Exécutez : venv\\Scripts\\activate")
    else:
        print("  👉 Exécutez : source venv/bin/activate")

if __name__ == "__main__":
    main()
