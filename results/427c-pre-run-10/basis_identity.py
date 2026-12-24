"""427c item 6 (a): the cost-basis identity of a gains tax that realises a share phi of the holding a year and reinvests the net proceeds in the same holding
(author, 2026-12-16; OA-20261216-03, a known defect from 429c S1). The one rule: opening basis B, grown value Wg, realised share phi, tax T = par x phi x max(Wg - B, 0);
sold: phi Wg of value, phi B of basis; reinvested: phi Wg - T; closing basis = (1 - phi) B + phi Wg - T; closing value Wg - T. Invariant: the gain left is (1 - phi) (Wg - B), the unsold share of the gain.
The welfare scripts' `uplift` (results/281c-welfare-extension/ext.py) writes basis = (1 - phi) B + phi (Wg - T): the same at phi 0 and 1, higher by (1 - phi) T between (it taxes less later).
The fault is reported, not fixed (the old papers are not updated). Run: python -I results/427c-pre-run-10/basis_identity.py"""
import numpy as np


def step(B, Wg, par, phi):
    """The identity, term by term, for the rule the model uses."""
    T = par * phi * max(Wg - B, 0.0)
    sold_value, sold_basis = phi * Wg, phi * B
    reinvested = sold_value - T
    closing_basis = (B - sold_basis) + reinvested
    return dict(T=T, sold_value=sold_value, sold_basis=sold_basis, reinvested=reinvested, closing_basis=closing_basis, closing_value=Wg - T,
                closed_form=(1 - phi) * B + phi * Wg - T, welfare_form=(1 - phi) * B + phi * (Wg - T), gain_left=Wg - T - closing_basis)


def uplift_correct(R, par, phi, W0=1.0):
    """results/281c-welfare-extension/ext.py `uplift` with the closing basis of the identity above."""
    W = np.broadcast_to(np.asarray(W0, float), (R.shape[0],)).copy()
    basis, T_all = W.copy(), np.zeros(R.shape)
    for t in range(R.shape[1]):
        Wg = W * R[:, t]
        T = par * phi * np.maximum(Wg - basis, 0.0)
        basis = (1.0 - phi) * basis + phi * Wg - T
        T_all[:, t] = T
        W = Wg - T
    return T_all, W


if __name__ == '__main__':
    import importlib.util
    s = importlib.util.spec_from_file_location('ext', 'results/281c-welfare-extension/ext.py')
    ext = importlib.util.module_from_spec(s)
    import sys
    sys.argv = sys.argv[:1]
    s.loader.exec_module(ext)
    print('one step, B 60, Wg 100, par 0.2 (a gain of 40):')
    for phi in (0.0, 0.25, 0.5, 1.0):
        d = step(60.0, 100.0, 0.2, phi)
        print(f"  phi {phi}: T {d['T']:.3f}, closing basis {d['closing_basis']:.3f} (closed form {d['closed_form']:.3f}), welfare form {d['welfare_form']:.3f}, gain left {d['gain_left']:.3f} (should be {(1 - phi) * 40:.3f})")
    R = 1.0 + np.random.default_rng(1).normal(0.04, 0.12, (2000, 50))
    print('50 years, 2,000 paths, par 0.2: mean total tax, identity against ext.uplift')
    for phi in (0.0, 0.25, 0.5, 1.0):
        a, wa = uplift_correct(R, 0.2, phi)
        b, wb = ext.uplift(R, 0.2, phi)
        print(f'  phi {phi}: tax {a.sum(1).mean():.4f} against {b.sum(1).mean():.4f} ({(100 * (b.sum(1).mean() / a.sum(1).mean() - 1) if a.any() else 0.0):+.1f}%), terminal wealth {wa.mean():.4f} against {wb.mean():.4f}')
