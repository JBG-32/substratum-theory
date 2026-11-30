"""Checks for the Substratum v3.1 Einstein-scalar torus benchmark.

Run with Python 3 and SymPy: python tools/torus_checks.py
Mostly-plus signature and c = hbar = 1 unless an SI conversion is explicit.
"""

import itertools
import math
import unittest
from collections import Counter

import sympy as sp


t, kappa = sp.symbols("t kappa", positive=True)
ZERO_BLOCKS = (0, 0, 0)


def mixed_scalar_stress(phi_dot, potential=0, dimensions=8):
    """Vary the homogeneous matter action against lapse and both scale factors."""
    lapse, a, b = sp.symbols("lapse a b", positive=True)
    measure = lapse * a**3 * b**dimensions
    lagrangian = measure * (phi_dot**2 / (2 * lapse**2) - potential)
    blocks = []
    for metric_scale, multiplicity in ((lapse, 1), (a, 3), (b, dimensions)):
        variation = metric_scale * sp.diff(lagrangian, metric_scale)
        blocks.append(sp.simplify((variation / (multiplicity * measure)).subs(lapse, 1)))
    return tuple(blocks)  # T^0_0, T^i_i, T^a_a (no index sums)


def einstein_residuals(hubble, stress, cosmological=0, source_scale=1):
    """Mixed components of G + Lambda I - kappa T for flat FLRW x rigid torus.

    R^0_0 = sum_i (dH_i/dt + H_i^2), R^i_i = dH_i/dt + H_i sum_j H_j.
    The eight internal expansion rates vanish. Symmetry kills off-diagonal
    components for the homogeneous scalar. All three diagonal blocks matter.
    """
    rate = sp.diff(hubble, t)
    ricci = (3 * (rate + hubble**2), rate + 3 * hubble**2, 0)
    curvature = ricci[0] + 3 * ricci[1] + 8 * ricci[2]
    return tuple(sp.simplify(r - curvature / 2 + cosmological - source_scale * kappa * s)
                 for r, s in zip(ricci, stress))


def kk_eigenvalue(mode, radii):
    """Eigenvalue of the positive internal Laplacian on a Fourier mode."""
    if len(mode) != len(radii) or any(radius <= 0 for radius in radii):
        raise ValueError("Use a positive radius for each periodic coordinate.")
    return sum(sp.sympify(n)**2 / radius**2 for n, radius in zip(mode, radii))


class TorusBenchmark(unittest.TestCase):
    def test_static_vacuum(self):
        self.assertEqual(einstein_residuals(sp.Integer(0), mixed_scalar_stress(0)), ZERO_BLOCKS)

    def test_optional_constant_potential(self):
        # A separate extension with Phi fixed at U'(Phi_0) = 0.
        vacuum_energy = sp.Symbol("U0")
        stress = mixed_scalar_stress(0, vacuum_energy)
        self.assertEqual(stress, (-vacuum_energy,) * 3)
        self.assertEqual(einstein_residuals(sp.Integer(0), stress, -kappa * vacuum_energy),
                         ZERO_BLOCKS)

    def test_full_backreacting_solution(self):
        a = t**sp.Rational(1, 3)  # constant normalization and t0 cancel
        hubble = sp.diff(a, t) / a
        for sign in (-1, 1):
            phi = sign * sp.sqrt(2 / (3 * kappa)) * sp.log(t)
            velocity = sp.diff(phi, t)
            self.assertEqual(sp.simplify(sp.diff(a**3 * velocity, t)), 0)
            stress = mixed_scalar_stress(velocity)
            rho = 1 / (3 * kappa * t**2)
            self.assertEqual(stress, (-rho, rho, rho))
            self.assertEqual(einstein_residuals(hubble, stress), ZERO_BLOCKS)
            for altered_coupling in (-1, 2):
                residuals = einstein_residuals(hubble, stress, source_scale=altered_coupling)
                self.assertTrue(all(value != 0 for value in residuals))

    def test_de_sitter_vacuum_fails_internal_equations(self):
        h = sp.Symbol("H", positive=True)
        residuals = einstein_residuals(h, ZERO_BLOCKS, cosmological=3 * h**2)
        self.assertEqual(residuals, (0, 0, -3 * h**2))

    def test_fourier_dynamics(self):
        time, x, theta = sp.symbols("time x theta", real=True)
        radius, omega, momentum = sp.symbols("radius omega momentum", positive=True)
        n = sp.Symbol("n", integer=True)
        wave = sp.exp(sp.I * (-omega * time + momentum * x + n * theta))
        # Direct differentiation of a massless wave in the static background.
        box = -sp.diff(wave, time, 2) + sp.diff(wave, x, 2) + sp.diff(wave, theta, 2) / radius**2
        frequency_squared = momentum**2 + kk_eigenvalue((n,), (radius,))
        self.assertEqual(sp.simplify((box / wave).subs(omega**2, frequency_squared)), 0)

    def test_dimension_count(self):
        # For |n|^2 <= 2 every component lies in {-1,0,1}, an exhaustive count.
        for d in (1, 7, 8, 9):
            norms = Counter(sum(n*n for n in mode) for mode in itertools.product((-1, 0, 1), repeat=d))
            self.assertEqual((norms[0], norms[1], norms[2]), (1, 2*d, 4*math.comb(d, 2)))

    def test_axis_relabel_and_radius_deformation(self):
        # Count both signs. For a real scalar this corresponds to sine and cosine.
        radii = [1] * 8
        modes = [tuple(sign if axis == selected else 0 for axis in range(8))
                 for selected in range(8) for sign in (-1, 1)]
        original = Counter(kk_eigenvalue(mode, radii) for mode in modes)
        self.assertEqual(original, {1: 16})
        q = sp.Symbol("q", positive=True)  # elongation takes q > 1
        radii[5] = q
        split = Counter(kk_eigenvalue(mode, radii) for mode in modes)
        self.assertEqual(split, {1/q**2: 2, 1: 14})
        self.assertEqual(split, Counter(kk_eigenvalue(mode, radii[::-1]) for mode in modes))
        # These are the original unit-mode branches. At special q higher modes
        # can join a branch, so 14 need not be the full excited-level degeneracy.

    def test_gap_units_and_limits(self):
        radius = sp.Symbol("R", positive=True)
        gap = sp.sqrt(kk_eigenvalue((1,), (radius,)))
        self.assertEqual(sp.limit(gap, radius, 0, dir="+"), sp.oo)
        self.assertEqual(sp.limit(gap, radius, sp.oo), 0)
        h_si, c_si, joules_per_ev = 6.62607015e-34, 299792458, 1.602176634e-19
        gap_ev = (h_si / (2 * math.pi)) * c_si / (1e-6 * joules_per_ev)
        self.assertAlmostEqual(gap_ev, 0.1973269805, places=9)


if __name__ == "__main__":
    unittest.main(verbosity=2)
