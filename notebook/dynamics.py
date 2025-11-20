import numpy as np


def DMD(X, Xprime, r):
    U, Sigma, VT = np.linalg.svd(X, full_matrices=False)
    U_r = U[:, :r]
    Sigma_r = np.diag(Sigma[:r])
    V_r = VT[:r, :].T
    A = U_r.T @ Xprime @ V_r @ np.linalg.inv(Sigma_r)
    Lambda, W = np.linalg.eig(A)
    Phi = Xprime @ V_r @ np.linalg.inv(Sigma_r) @ W
    x0 = X[:, 0]
    b = np.linalg.lstsq(Phi, x0, rcond=None)[0]
    return (Phi, Lambda, b)


def build_multi_state_hankel(x1_data, x2_data, tau):
    n = len(x1_data)
    m = n - tau + 1
    H = np.zeros((2 * tau, m))
    for i in range(tau):
        H[i, :] = x1_data[i:i + m]
        H[tau + i, :] = x2_data[i:i + m]
    return H
