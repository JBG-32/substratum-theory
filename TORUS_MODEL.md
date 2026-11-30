# A twelve-dimensional Einstein–scalar model on a flat eight-torus

**Substratum Theory v3.1 · November 2026**

A concrete question motivates this model. If one hidden direction carries the observer role proposed in the manuscript, what number changes when we turn that role off? To answer it we need a baseline whose equations hold in all twelve dimensions and an observable we can compute before fitting data.

**Result.** The first two massive levels of the scalar on an equal-radius eight-torus contain 16 and 112 independent real modes. Their multiplicity ratio is **7**. Repeating the calculation with seven hidden dimensions gives **6**. Removing the observer label from the eight-dimensional calculation gives **7** again. Changing the actual length of a hidden direction changes the spectrum. This baseline distinguishes geometry and dimension count within the specified family. It assigns no observable effect to the roles.

## 1. Assumptions and action

**Model choices.** Work classically with one time direction, signature $(-,+,\ldots,+)$, natural units $\hbar=c=1$, and a positive Newton constant $G_{12}$. The internal space consists of eight circles. The dimensionless angles obey $\theta_i\sim\theta_i+2\pi$, their radii $R_i>0$ are lengths, and the scalar is single-valued and periodic. Set the bulk cosmological constant and scalar potential to zero. Take one canonically normalized real massless scalar $\Phi$ minimally coupled to Einstein gravity. There are no branes, boundary sources, observer variables or preferred internal axes. These choices define a solvable example of the manuscript's proposal. They are assumptions about the example, with no claim that the observed universe realizes them.

$$
S=\int d^{12}X\,\sqrt{-g}\left[\frac{\mathcal R}{2\kappa_{12}}
-\frac12 g^{AB}\partial_A\Phi\,\partial_B\Phi\right],
\qquad \kappa_{12}=8\pi G_{12}.
$$

Here $A,B$ run over all twelve coordinates, $\mathcal R$ is the full Ricci scalar and $g$ is the determinant of the full metric. In length units $[\kappa_{12}]=L^{10}$, $[\Phi]=L^{-5}$ and the action is dimensionless. Vary the full metric *before* selecting the product solutions. This retains the mixed and internal Einstein equations. With $\Box_{12}=\nabla_A\nabla^A$,

$$
G_{AB}=\kappa_{12}T_{AB},\qquad
T_{AB}=\partial_A\Phi\,\partial_B\Phi-\tfrac12 g_{AB}(\partial\Phi)^2,
\qquad \Box_{12}\Phi=0.
$$

Taking the trace and substituting it back gives $R_{AB}=\kappa_{12}\partial_A\Phi\,\partial_B\Phi$. The divergence of the matter tensor is $(\Box_{12}\Phi)\partial_B\Phi$, so its conservation follows from the scalar equation.

## 2. Two exact solutions and one failed candidate

### Flat vacuum

Use the product metric $ds^2=\eta_{\mu\nu}dx^\mu dx^\nu+\sum_iR_i^2\,d\theta_i^2$ and take $\Phi=\Phi_0$ constant. The curvature, stress tensor and scalar wave operator on the background all vanish. Every external, mixed and internal equation holds. This is a family of solutions for all constant positive radii. Varying them along this family costs no classical potential energy. The volume and shape are therefore **unstabilized**. Constant radii describe chosen backgrounds, not a dynamical calculation of their size.

Integrating over the torus gives $V_8=(2\pi)^8\prod_i R_i$, $\kappa_4=\kappa_{12}/V_8$ and the canonical scalar zero mode $\phi_4=\sqrt{V_8}\,\Phi$ for an internally homogeneous field with fixed radii. At energies well below the first nonzero scalar mass the massive scalar modes cannot be produced on shell from the vacuum in low-energy collisions. The massless scalar and the metric moduli still exist in the theory. Recovering observed four-dimensional gravity requires specifying their matter couplings and satisfying observational bounds.

### An expanding universe with nonzero scalar energy

A vanishing source cannot test the sign or strength of its coupling. Keep the same theory and torus and choose a homogeneous scalar. Take $t>0$, positive constants $t_0,a_0$, and the spatially flat metric

$$
ds^2=-dt^2+a(t)^2\,d\mathbf{x}^2+\sum_i R_i^2\,d\theta_i^2,\qquad
a(t)=a_0(t/t_0)^{1/3},\qquad
\Phi(t)=\Phi_0\pm\sqrt{\frac{2}{3\kappa_{12}}}\log(t/t_0).
$$

Write $H=\dot a/a=1/(3t)$. The time component gives $R_{00}=-3(\dot H+H^2)=2/(3t^2)=\kappa_{12}\dot\Phi^2$. Each external spatial component is proportional to $\dot H+3H^2=0$. The internal and mixed Ricci components vanish, as do their trace-reversed sources. The scalar equation reduces to $\ddot\Phi+3H\dot\Phi=0$, which both signs satisfy. In the original Einstein equations the internal **pressure is nonzero**. For example $T_{ab}=\tfrac12g_{ab}\dot\Phi^2$ and $G_{ab}=g_{ab}/(3t^2)$, exactly as required. Reversing the gravitational source sign in this solution breaks the time equation. The solution describes a stiff scalar fluid, with $p=\rho$ and $\rho\propto a^{-6}$. It supplies a check of the coupling and gives no dark-energy or late-time cosmological fit.

### Negative control from the earlier audit

Now deliberately try a *different* vacuum model with an added cosmological term. Use de Sitter space externally, a rigid flat torus internally, and choose $\Lambda_{12}=3H^2$ at constant $H>0$. The external Einstein residual $G_{\mu\nu}+\Lambda_{12}g_{\mu\nu}$ is zero. The internal residual is $-3H^2g_{ab}$. A checker using only the observable block would accept this invalid solution. The v3.1 check requires its rejection.

## 3. One observable computed before fitting data

Linearize the scalar about the **flat constant-field vacuum**. Its stress starts at second order in the perturbation, so taking the metric fixed is consistent at this order. Write a scalar mode as $\phi_{\mathbf n}(x)\exp(i\sum_i n_i\theta_i)$, with integer mode numbers $n_i$. The internal Laplacian is $\sum_i R_i^{-2}\partial_{\theta_i}^2$. The twelve-dimensional wave equation reduces to $(\Box_4-m_{\mathbf n}^2)\phi_{\mathbf n}=0$, with

$$
m_{\mathbf n}^2=\sum_{i=1}^{d}\frac{n_i^2}{R_i^2}.
$$

Here $d=8$ for the benchmark. Restoring SI units, the first nonzero rest energy for equal radii is $\hbar c/R$. This parameter-dependent mass scale acquires a numerical value only after $R$ is supplied. The following multiplicity ratio requires no radius input.

At equal radii, let $k=\sum_i n_i^2$. One unit of $k$ can be carried by one axis with either sign. Two units require two different axes with independent signs. A real scalar pairs opposite complex Fourier coefficients. Each such pair gives two independent real standing waves, a cosine and a sine. Counting lattice points gives the real dimension of the eigenspace.

| Hidden directions | First massive level $k=1$ | Second massive level $k=2$ | Second / first |
|---|---:|---:|---:|
| $d$ equal radii, $d\ge2$ | $2d$ | $4\binom d2$ | $d-1$ |
| 8 | 16 | 112 | **7** |
| 7 | 14 | 84 | **6** |

The ratio compares *multiplicities*. The energy ratio for these two levels is $\sqrt{2}$ in both examples. There is one constant scalar zero mode in each. The dimension-count comparison keeps the per-circle radius fixed and changes the bulk dimension to eleven in the seven-circle control. This result is standard toroidal Kaluza–Klein physics. A spectrum with ratio seven would not uniquely identify a torus among all possible spaces and fields. [Kaluza–Klein reduction and mode expansions](https://arxiv.org/abs/1003.1162)

## 4. Remove a role, then change the geometry

1. **Erase or permute a role.** Give circle 6 the manuscript's D10 label, then remove it. Every term of the action, every boundary condition and the Laplacian are identical. The first gap, its multiplicity and the ratio above are exactly unchanged. A label permutation has the same result. There is no observer coupling in the action to switch on.
2. **Stretch one circle.** Fix the other seven radii at $R$ and set the sixth to $qR$ for $q>1$. This is another allowed flat vacuum. Its lowest massive level has $m=1/(qR)$ and two real modes. At $q=2$ the energy gap halves and the lowest-level multiplicity falls from 16 to 2. Relocate that stretch to any other circle and the spectrum is identical. Total internal volume changes by $q$ in this control. If $G_{12}$ is held fixed, $G_4$ changes by the inverse factor as well.
3. **Define what a detector could see.** A four-dimensional source coupled to the bulk scalar with internal profile $J(\theta)$ excites modes according to its Fourier overlaps. A uniform source has zero overlap with every nonconstant mode. Resolving degeneracies requires sufficient independent preparation or measurement channels. Neither the source profile nor a coupling to observed matter is specified by this baseline. Raw line intensities therefore cannot be identified with the multiplicities in the table.

The physically distinct outcomes here come from changing the geometry or dimension count. Claiming a role-specific effect requires an independently defined physical variable, a coupling term and an observable that changes when that coupling is set to zero while the geometry and detector are held fixed. Assigning a special radius to the circle called D10 would leave open the entire question of why that length has anything to do with an observer.

## 5. Reproduce the calculations

Run the v3.1 checks from the repository root using Python with SymPy installed.

~~~sh
python -m pip install sympy
python tools/torus_checks.py
~~~

The checks cover both scalar backgrounds, all Einstein blocks, the rejected de Sitter product, sensitivity to the scalar coupling, and the count and deformation of the scalar modes. The [main manuscript](THEORY.md) places the benchmark within the wider proposal. Volume stabilization, a detector coupling, and a physical definition of any assigned role remain open.
