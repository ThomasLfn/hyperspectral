import numpy as np


def extract_M_gram(hsi, p):
    """
    Extrait la matrice d'endmembers M de forme (B, p) par projections
    orthogonales successives (algorithme géométrique ATGP).

    Paramètres
    ----------
    hsi : np.ndarray
        Cube hyperspectral de forme (H, W, B).
    p : int
        Nombre d'endmembers (sommets) à extraire.

    Retourne
    --------
    M : np.ndarray
        Matrice d'endmembers de forme (B, p).
    """
    H, W, B = hsi.shape
    Y = hsi.reshape(-1, B).T.astype(np.float64)  # (B, N)
    R = Y.copy()  # Copie de travail qui contiendra les projections orthogonales

    M = np.zeros((B, p), dtype=np.float64)

    for k in range(p):
        # 1. Chercher le pixel le plus éloigné du sous-espace déjà trouvé
        norms_sq = np.sum(R ** 2, axis=0)
        idx = np.argmax(norms_sq)

        norm = np.sqrt(norms_sq[idx])
        if norm < 1e-12:
            return M[:, :k]

        # 2. Enregistrer son spectre d'origine comme endmember
        M[:, k] = Y[:, idx]

        # 3. Retirer la composante selon cette nouvelle direction (projection orthogonale)
        q = R[:, idx] / norm
        R -= np.outer(q, q @ R)

    return M