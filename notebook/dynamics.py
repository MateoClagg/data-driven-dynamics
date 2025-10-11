import numpy as np


def DMD(X, Xprime, r):
    U_r, S_r, VT_r = np.linalg.svd(X, full_matrices=False)
    U_r = U_r[:, :r]
    S_r = S_r[:r]
    VT_r = VT_r[:r, :]
    Atilde = U_r.T @ Xprime @ VT_r.T @ np.diag(1 / S_r)
    Lambda, W = np.linalg.eig(Atilde)
    Phi = Xprime @ VT_r.T @ np.diag(1 / S_r) @ W
    x1 = X[:, 0]
    b = np.linalg.lstsq(Phi, x1, rcond=None)[0]
    return (Phi, Lambda, b)
