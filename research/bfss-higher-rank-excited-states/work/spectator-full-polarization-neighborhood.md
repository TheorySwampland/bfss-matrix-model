# Spectator full polarization neighborhood

Date: 2026-10-20. Batch: 060. Status: a new verified metric on the previously uncontrolled diagonal perpendicular block, and an explicit open polarization neighborhood with eighteen physical hyperbolic pairs; new results await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Accepted inputs are the [complete transverse tensor](spectator-confined-quantum-route.md#complete-transverse-coefficient), [scalar zero-charge classification](spectator-confined-family-classification.md), [Cartan off-diagonal certificate](spectator-cartan-instability.md), and [charged radial comparison](spectator-charged-cartan-neighborhood.md#regular-squared-radius). No accepted computation or certificate validation is rerun.

## Result

The Cartan instability persists under arbitrary sufficiently small changes of the shear polarization, including changes that break every physical reflection. Let

$$
E_0=\frac{\operatorname{diag}(1,1,-2)}{\sqrt6},
\qquad
E_{2c}=\frac{\operatorname{diag}(1,-1,0)}{\sqrt2}.
$$

Choose any trace-orthonormal ordered pair of symmetric trace-free matrices \(E,F\), and put

$$
d=\|E-E_0\|_{\rm F}+\|F-E_{2c}\|_{\rm F}.
$$

Let \(e_s\) be the shear radial asymmetry, and impose the exact equal-energy, zero-charge relation

$$
\lambda_a=\rho\,\chi(E,F)\lambda_s,
\qquad
\chi(E,F)=\bigl|-2\operatorname{vee}[E,F]\bigr|,
\qquad
\rho=\left(\frac{12\mu^2}{25\kappa}\right)^{1/4}.
\tag{1}
$$

For

$$
\boxed{\qquad 0\le e_s\le10^{-7},\qquad d\le10^{-7},\qquad}
\tag{2}
$$

the full ten-dimensional perpendicular phase space in each of six spatial copies has a continuous invariant symplectic splitting

$$
\mathbb R^{10}=E^s\oplus E^0\oplus E^u,
\qquad
(\dim E^s,\dim E^0,\dim E^u)=(3,4,3).
\tag{3}
$$

In the normalized time

$$
\tau=\sqrt\kappa\,r_0t,\qquad
r_0=\left(\frac{4\mathcal E}{3\kappa}\right)^{1/4},
$$

there is a uniform constant \(C\) such that, for \(t_\tau\ge0\),

$$
\begin{aligned}
\|\Phi(t_\tau)|_{E^s}\|
 +\|\Phi(-t_\tau)|_{E^u}\|
&\le C e^{-a_+t_\tau},\\
\|\Phi(\pm t_\tau)|_{E^0}\|
&\le C e^{a_0t_\tau},
\end{aligned}
\qquad
a_+=\frac{1201}{240000},\quad
a_0=\frac{1199}{240000}.
\tag{4}
$$

The estimates are uniform over every occupied phase and the accepted parameter rectangle. The bundles are smooth on each fixed nondegenerate invariant torus. Physical rotations extend the statement to a neighborhood of every Cartan plane.

The six copies supply eighteen hyperbolic pairs. The four middle directions per copy are bounded only by the stated slow exponential envelope; they are not asserted elliptic or to have zero Lyapunov exponent. The construction controls their coupling to the fast directions and therefore does not appeal to persistence of a partially hyperbolic block with an unknown complement.

The strict interior of (2) is an open set of shear planes in the full oriented Grassmannian, after choosing a nearby orthonormal frame. Generic members have \(\chi>0\), nonzero cancelling occupied charges, eccentric shear, and no reflection symmetry. This removes the codimension-two polarization restriction in the previous [charged neighborhood](spectator-charged-cartan-neighborhood.md#scope).

## Diagonal Cartan equation

First take the Cartan circle

$$
S=\frac{r_0}{\sqrt2}
(E_0\cos\theta+E_{2c}\sin\theta),
\qquad
\theta'=1.
$$

The accepted off-diagonal scalar equation covers the three directions \(O_{12},O_{13},O_{23}\). The remaining diagonal configuration plane has coordinates in \(E_0,E_{2c}\). For diagonal trace-free \(S,B\), the elementary identity

$$
\operatorname{tr}(S^2B^2)
=\frac16\operatorname{tr}S^2\operatorname{tr}B^2
+\frac13(\operatorname{tr}SB)^2
\tag{5}
$$

reduces the full shear tensor to

$$
\frac{M_{s,D}}{\kappa r_0^2}
=d_0I_2+(1-d_0)n_\theta n_\theta^{\mathsf T},
\qquad
d_0=\frac2{3\kappa},\qquad
n_\theta=(\cos\theta,\sin\theta)^{\mathsf T}.
\tag{6}
$$

Let \(\alpha=\operatorname{AGM}(1,1/\sqrt2)\), \(\psi=\alpha\phi\), and

$$
\omega^2=\frac{6\mu}{5\sqrt\kappa},\qquad
\nu=\alpha\omega,\qquad
W(\psi)=\omega^2\operatorname{cn}^2(\psi/\alpha\mid1/2).
$$

The diagonal equation is consequently

$$
b_D''+
\left[d_0I_2+(1-d_0)n_\theta n_\theta^{\mathsf T}-WI_2\right]b_D=0,
\qquad \psi'=\nu.
\tag{7}
$$

Write

$$
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
R_\theta=e^{\theta J},\qquad
b_D=R_\theta Y,\qquad D=\operatorname{diag}(0,1).
$$

The rotating velocity variables \(X=(Y,Y')\) satisfy the periodic four-dimensional equation

$$
X'=B_v(\psi)X,\qquad
B_v=
\begin{pmatrix}
0&I_2\\
WI_2+(1-d_0)D&-2J
\end{pmatrix}.
\tag{8}
$$

Thus the previously uncontrolled block reduces to a one-phase periodic equation, although the three off-diagonal scalar blocks remain two-phase cocycles.

## New periodic metric certificate

The [rational metric](spectator-cartan-diagonal-metric.json) specifies a real symmetric trigonometric matrix

$$
P(\psi)=P_0+
\sum_{n=1}^{12}
\left(P_{c,n}\cos2n\psi+P_{s,n}\sin2n\psi\right).
\tag{9}
$$

Every decimal in the JSON is interpreted as exact rational data. Put \(\sigma=1/200\). The new [Arb validator](spectator-cartan-diagonal-metric-validate.py) proves

$$
\boxed{\quad
P\ge16I_4,\qquad
\|P\|<2800,\qquad
\|\partial_\psi P\|<3500,\qquad
-\nu\partial_\psi P-B_v^{\mathsf T}P-PB_v+2\sigma P
\ge\frac12I_4.
\quad}
\tag{10}
$$

This holds for every phase and throughout the same independent intervals already accepted for the off-diagonal certificate:

$$
\mu\in[0.456885,0.457115],\qquad
\kappa\in[0.7265196,0.7266804].
\tag{11}
$$

The computation uses 100-bit ball arithmetic. It encloses \(\alpha\) by ten arithmetic-geometric mean iterations and uses the accepted Fourier expansion

$$
\operatorname{cn}^2(\psi/\alpha\mid1/2)
=\mu+\sum_{n\ge1}c_n\cos2n\psi,\qquad
c_n=16\alpha^2\frac{ne^{-\pi n}}{1-e^{-2\pi n}}.
\tag{12}
$$

Truncate (12) at \(n=8\), and call the resulting matrix on the left of the last inequality in (10) \(H_8\). The proof between phase vertices uses the global Fourier second-derivative bound, not a floating point sample. The retained [validation output](spectator-cartan-diagonal-metric-validation.txt) records:

| Quantity | Verified bound |
| --- | --- |
| Sum of Frobenius norms of the real coefficients of \(P\) | \(<2772.828\) |
| Fourier triangle bound for \(\|\partial_\psi P\|\) | \(<3409.920\) |
| Fourier triangle bound for \(\|\partial_\psi^2P\|\) | \(<8630.161\) |
| Fourier triangle bound for \(\|\partial_\psi^2H_8\|\) on (11) | \(<6.057\) |
| Interpolation loss for \(P\) | \(<0.649844\) |
| Interpolation loss for \(H_8\) | \(<0.000456087\) |
| Exact elliptic tail loss in \(H\) | \(<2.037\times10^{-7}\) |

At each of 128 phase vertices, interval \(LDL^{\mathsf T}\) factorization proves \(P-20I_4>0\). For \(H_8\), the parameter rectangle is divided into \(32\times8\) closed bands; at every phase vertex of every band, the same factorization proves \(H_8-(11/20)I_4>0\). The least lower bounds on the pivots are respectively greater than \(36.1124\) and \(0.1592\). Pivot bounds prove positive definiteness and are not being identified with minimum eigenvalues.

On each phase interval of length \(h_\psi=\pi/128\), linear interpolation of a twice differentiable matrix has operator-norm error at most \(h_\psi^2\sup\|M''\|/8\). The interpolants are convex combinations of their positive vertex matrices. Therefore the continuous bounds are

$$
P>19.3501I_4,\qquad H>0.549543I_4,
\tag{13}
$$

which imply the weaker rational bounds (10). The omitted Fourier tail is bounded by the explicit positive-series formula already proved in the Cartan note, multiplied by \(2\|P\|\omega^2\). The phase second-derivative bound for \(H_8\) is computed from its actual finite Fourier coefficients, retaining their cancellations before taking norm bounds.

The [candidate script](spectator-cartan-diagonal-metric-candidate.py) and [candidate output](spectator-cartan-diagonal-metric-candidate.txt) preserve the discovery computation: Fourier degree 12, 64 collocation vertices, a real symmetric least-squares solve, and rounding to ten decimal places. Numerical monodromy and sample eigenvalues printed there are diagnostics only. The interval proof reads the rounded data directly.

The successful new validation command was `uv run --with python-flint python /tmp/spectator-cartan-diagonal-metric-validate.py`; its process exited successfully. The five archived files are byte-identical copies of the successful temporary source, JSON, and outputs, and were not rerun after copying. The reproduction command is

```sh
uv run --with python-flint python research/bfss-higher-rank-excited-states/work/spectator-cartan-diagonal-metric-validate.py
```

The discovery command used `uv run --with scipy python /tmp/cartan-diagonal-metric-candidate.py`; its archived script retains its temporary JSON destination.

## Full shifted perpendicular form

For symplectic arguments, use the canonical rotating variables

$$
Z=(Y,V),\qquad V=R_\theta^{-1}b_D'=Y'+JY,
\qquad
Z=CX,\qquad
C=\begin{pmatrix}I_2&0\\J&I_2\end{pmatrix}.
$$

Here \(C\) is just a change from rotating velocity to rotating canonical variables; no assertion that \(C\) itself is symplectic is needed. The map from lab variables \((b_D,b_D')\) to \(Z\) is the orthogonal symplectic map \(\operatorname{diag}(R_\theta^{-1},R_\theta^{-1})\). In particular,

$$
B_c=CB_vC^{-1}
=\begin{pmatrix}
-J&I_2\\
WI_2-\operatorname{diag}(1,d_0)&-J
\end{pmatrix}
\tag{14}
$$

is Hamiltonian. Define \(P_c=C^{-\mathsf T}PC^{-1}\). Since

$$
\|C\|^2=\|C^{-1}\|^2=\frac{3+\sqrt5}{2}<3,
$$

(10) implies

$$
P_c>0,\qquad \|P_c\|<8400,\qquad
\|\partial_\psi P_c\|<10500,
$$

$$
\nu\partial_\psi(-P_c)
+(B_c-\sigma I)^{\mathsf T}(-P_c)
+(-P_c)(B_c-\sigma I)
\ge\frac16I_4.
\tag{15}
$$

Keep the three off-diagonal pairs in lab variables and rotate only this diagonal canonical pair. The whole change of ten-dimensional phase coordinates is orthogonal and symplectic. For each omitted index \(k\), let \(\delta_k\) be the fixed Cartan shift from the accepted scalar equation. In these coordinates define

$$
\mathcal Q(\theta,\psi)
=\operatorname{diag}\bigl(
Q(\theta+\delta_1,\psi),
Q(\theta+\delta_2,\psi),
Q(\theta+\delta_3,\psi),
-P_c(\psi)\bigr).
\tag{16}
$$

The accepted forms \(Q\) have norm \(<32\), one positive and one negative eigenvalue, and Lyapunov derivative at least \(3I_2/4\). Shifting their generators by \(-\sigma I\) loses at most \(2\sigma\cdot32=8/25\), leaving \(43I_2/100>I_2/6\). Combining this with (15) gives

$$
\boxed{\quad
\operatorname{inertia}\mathcal Q=(3+,7-),\qquad
\|\mathcal Q\|<10000,\qquad
(\partial_\theta+\nu\partial_\psi)\mathcal Q
+(A_0-\sigma I)^{\mathsf T}\mathcal Q
+\mathcal Q(A_0-\sigma I)\ge\frac16I_{10}.
\quad}
\tag{17}
$$

The old Fourier mode bounds and (10) also give

$$
\|\partial_\theta\mathcal Q\|<128,\qquad
\|\partial_\psi\mathcal Q\|<11000.
\tag{18}
$$

Thus (17) is a certificate on the entire perpendicular block. Its negative index includes both diagonal canonical pairs.

## Exact nearby family

Use \(w=\sqrt{2/(3\mu)}\,a\) and \(k=12\mu^2/25\), as in the accepted classification. At common positive factor energy \(\mathcal E\), choose the shear orbit

$$
S=\frac{r_0R_s}{\sqrt2}(E\cos\theta+F\sin\theta),
\qquad
\lambda_s^2=
\frac{3\sqrt3(1-e_s^2)}{(3+e_s^2)^{3/2}}.
\tag{19}
$$

Its exact radial turning points imply, uniformly in phase,

$$
|R_s^2-1|\le2e_s,\qquad |\theta'-1|\le2e_s.
\tag{20}
$$

The charge vector \(j=-2\operatorname{vee}[E,F]\) obeys

$$
\chi=\sqrt2\|[E,F]\|_{\rm F}
\le2\sqrt2\,d.
\tag{21}
$$

Indeed \([E_0,E_{2c}]=0\), so \([E,F]=[E-E_0,F]+[E_0,F-E_{2c}]\), and the Frobenius norm of each commutator is bounded by twice the product of the Frobenius norms.

For \(\chi>0\), choose the oriented spin-one central orbit in the physical plane \(j^\perp\), with \(w\times\dot w=\ell_sj\). Since its actual momentum is \(-\dot w\), its physical charge cancels the shear charge. The required normalized angular momentum is exactly (1), and \(\rho<2/3\) implies

$$
\lambda_a\le2d.
\tag{22}
$$

For \(\chi=0\), choose any fixed-line spin-one orbit, as the classification prescribes. Every radial and angular phase remains free.

The accepted regular squared-radius lemma supplies a fixed-period profile \(\mathcal R_{\lambda_a}\) and its exact phase velocity. In \(\psi=\alpha\phi\) coordinates,

$$
\|\mathcal R_{\lambda_a}-\operatorname{cn}^2(\,\cdot\,\mid1/2)\|_\infty
\le2\lambda_a^2,\qquad
|\psi'-\nu|\le\lambda_a^2.
\tag{23}
$$

These estimates are valid for \(\lambda_a\le1/100\), which follows from (2) and (22). The spin-one contribution to the stiffness is exactly \(-\omega^2\mathcal R_{\lambda_a}I_5\); its prefactor remains \(\omega^2\) when the phase speed changes. This uses the exact period correction and has no secular phase error.

## Coupled perturbation bound

Set \(\Sigma=(E\cos\theta+F\sin\theta)/\sqrt2\), and let \(\Sigma_0\) denote its Cartan counterpart. Then

$$
\|\Sigma\|_{\rm F}=\|\Sigma_0\|_{\rm F}=\frac1{\sqrt2},
\qquad
\|\Sigma-\Sigma_0\|_{\rm F}\le\frac d{\sqrt2},
\qquad
\|\Sigma^2-\Sigma_0^2\|_{\rm op}\le d.
\tag{24}
$$

The complete shear tensor on all five perpendicular configuration coordinates is

$$
M_s(\Sigma)
=\left(2-\frac\kappa2\right)\operatorname{tr}\Sigma^2\,I_5
+(3\kappa-4)T_\Sigma+\kappa v_\Sigma v_\Sigma^{\mathsf T},
\tag{25}
$$

where \(T_\Sigma[B,B]=\operatorname{tr}(\Sigma^2B^2)\) and \(v_\Sigma[B]=\operatorname{tr}(\Sigma B)\). For \(\|B\|_{\rm F}=1\), positivity of \(B^2\) and \(\operatorname{tr}B^2=1\) give

$$
\|T_\Sigma-T_{\Sigma_0}\|\le d,\qquad
\|v_\Sigma v_\Sigma^{\mathsf T}-v_{\Sigma_0}v_{\Sigma_0}^{\mathsf T}\|\le d.
$$

The trace term does not change. Since \(|3\kappa-4|/\kappa<3\), the polarization change in \(M_s/\kappa\) is less than \(4d\). Including \(R_s^2<1.1\) bounds it by \(5d\).

The reference shear-only stiffness has norm exactly one: its diagonal eigenvalues are \(1,d_0\), while all off-diagonal entries lie between \(1/2\) and \(d_0<1\). The radius change therefore costs at most \(2e_s\). Finally (23), with \(\omega^2<0.65\), bounds the spin-one change by \(2\lambda_a^2\). In lab first-order variables,

$$
\|A_{\rm lab,new}-A_{\rm lab,0}\|
\le2e_s+5d+2\lambda_a^2.
\tag{26}
$$

Apply the same orthogonal symplectic frame as in (16), using the actual angle \(\theta\). The frame generator has norm one, so the change of its velocity adds at most \(|\theta'-1|\). For the complete transformed generator,

$$
\|A_{\rm new}-A_0\|
\le4e_s+5d+2\lambda_a^2.
\tag{27}
$$

This includes every coupling between the old diagonal and off-diagonal perpendicular coordinates. No invariant reflection subspace is used.

The total loss from (17), including both changed phase velocities, is bounded by

$$
\begin{aligned}
&128|\theta'-1|+11000|\psi'-\nu|
+20000\|A_{\rm new}-A_0\|\\
&\hspace{1cm}\le80256e_s+100000d+51000\lambda_a^2.
\end{aligned}
\tag{28}
$$

For (2), (22) makes this less than \(0.018026<1/12\). Therefore the exact nearby flow satisfies

$$
\boxed{\qquad
\frac{d\mathcal Q}{d\tau}
+(A_{\rm new}-\sigma I)^{\mathsf T}\mathcal Q
+\mathcal Q(A_{\rm new}-\sigma I)
\ge\frac1{12}I_{10}.
\qquad}
\tag{29}
$$

In particular, the new certificate is an explicit estimate on the perturbed full block, not an invocation of an unspecified robustness radius.

## Dichotomy and symplectic partner

The strict indefinite Lyapunov argument in the [charged neighborhood](spectator-charged-cartan-neighborhood.md#dichotomy-from-the-indefinite-form) applies in arbitrary dimension. With

$$
\delta=\frac1{12},\qquad M=10000,\qquad
\|A_{\rm new}-\sigma I\|<3,
$$

it gives an invariant \(3+7\) exponential dichotomy for the shifted generator \(A_{\rm new}-\sigma I\). For clarity, pull back the negative spectral seven-plane of \(\mathcal Q\) from a terminal time and take a Grassmann limit. Along its limiting solutions \(q=X^{\mathsf T}\mathcal QX<0\), \(q'\ge\delta|X|^2\), and \(-q\) decays with rate at least \(\delta/M\). Every bounded-forward shifted solution has negative \(q\), so this stable seven-plane is unique. The reversed positive spectral construction gives a unique three-plane \(U\). Their dimensions and opposite definite signs imply complementarity.

Integration of \(q'\) over an infinite half-line gives coercivity \(|q|\ge\delta|X|^2/(2\cdot3)\) on these spaces. Consequently, writing \(F\) for the seven-plane and \(\Psi\) for the shifted flow,

$$
\|\Psi(t_\tau)|_F\|,\quad
\|\Psi(-t_\tau)|_U\|
\le850 e^{-a t_\tau},
\qquad a=\frac{\delta}{2M}=\frac1{240000}.
\tag{30}
$$

Their uniform transversality follows from their definite signs and bounded \(\mathcal Q\). Continuity follows from uniqueness and the uniform bounds. For each fixed nondegenerate occupied torus, central-quartic action-angle coordinates make the base a rigid translation. The forward graph transform for \(U\) and backward graph transform for \(F\) have contraction \(O(e^{-2aT})\) at a sufficiently long fixed step \(T\). Differentiating their fixed-point equations proves smoothness in every phase derivative, since the base translation has derivative the identity and no higher derivatives. The bounds (29)–(30) remain uniform at the limiting circle or radial cases, where one uses the corresponding smaller phase torus.

Return to the original Hamiltonian flow and write \(\Omega\) for its constant symplectic form in the orthogonal rotating coordinates. Define

$$
E^u=U,\qquad E^s=F^\Omega,\qquad E^0=F\cap U^\Omega.
\tag{31}
$$

There is a small extra point when \(\dim U=3\), rather than a line. The backward contraction of \(U\) for the original flow has rate \(\sigma+a\); symplectic invariance therefore makes \(U\) isotropic. The pairing between \(F^\Omega\) and \(U\) is nondegenerate because \(U\oplus F=\mathbb R^{10}\). Symplectic duality then gives forward contraction of \(F^\Omega\) with the same rate \(\sigma+a\). Hence \(F^\Omega\subset F\), since its vectors are bounded-forward solutions of the shifted flow. It follows that \(F^\Omega\) is isotropic, and the pairing of \(U\) with \(F^\Omega\) makes their six-dimensional direct sum symplectic.

Thus (31) gives (3). The middle space is the symplectic orthogonal complement of \(E^s\oplus E^u\), so it is symplectic as well. Its forward bound follows from \(E^0\subset F\), with exponent \(\sigma-a\). The restricted symplectic form is uniformly nondegenerate by compactness and the uniform splitting; symplectic duality gives the same backward exponent. These are exactly (4), after increasing a uniform multiplicative constant. No assertion about the individual four middle Lyapunov exponents enters this argument.

The spaces can equivalently be characterized by their separated growth rates. Their uniqueness therefore makes them covariant under physical rotations, finite changes of Cartan frame, and the inherited canonical identifications. A preferred global frame for either three-plane is not required.

## Physical scope

Along every occupied \(sa\) base, all six perpendicular copies remain invariant summands of the full scalar variational equation. Their coefficients are identical, and the spin-one angular direction enters only through its radius. The linearized physical moment map vanishes on all \(b,p_b\) variations. Thus (3) supplies eighteen physical stable and eighteen physical unstable directions, with no charge direction removed or counted.

The spin-three block and the other variational directions remain present. They do not couple linearly to the perpendicular block on the occupied base, so no bound on their growth is needed to obtain this full perpendicular splitting. Nonlinear coupling is not omitted from the actual operator; a quantum statement still needs to handle it explicitly.

A uniformly bounded positive transported covariance on the complete normal space would restrict to a conserved equivalent positive norm on these eighteen hyperbolic pairs. Equation (4) excludes that possibility throughout (2), including the generic charged and reflection-breaking members. The result gives an open full-polarization classical obstruction. It does not by itself establish a quantum residual floor, exclude broad non-Gaussian states, or determine the unrestricted approximate-point spectrum.
