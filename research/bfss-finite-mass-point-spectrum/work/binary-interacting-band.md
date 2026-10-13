# Actual binary coercivity with an enlarged normal band

## Result

The actual physical binary operator admits a nonperturbative fast-number estimate on the full small operator tube, including noncommuting child backgrounds. Its parameter is $\lambda=N/d_0^3$, with no occupation or slow-momentum cutoff. The extensive loss is retained explicitly:

$$
q_H[u]\ge q_{s,\epsilon}[u]
 +c d_0\langle u,(\mathcal N_R+\mathcal N_F)u\rangle
 +\langle u,V_4u\rangle
 -C\lambda Md_0\|u\|^2,
\qquad M=nm,\quad N=n+m.
\tag{1}
$$

Here $q_{s,\epsilon}$ is the center kinetic form plus the two complete child forms with coefficients $1-O(m/d_0^3)$ and $1-O(n/d_0^3)$. The number $\mathcal N_R$ is the canonical bosonic number defined by the actual principal Gaussian precision; it is not an energy projection requiring fixed oscillator frequencies.

Keeping a finite bosonic band with occupations $K\gtrsim\lambda M$ turns (1) into an actual complement estimate at $d_0^3\ge CN$. It includes every fast and slow fermionic state. This enlarges the retained band rather than proving a rank-one interacting band theorem. At $K=\lfloor\kappa M\rfloor$ and $\lambda\ll\kappa$, the form has a gap of order $\kappa Md_0$ modulo the retained bosonic observation. This is the form needed to combine a parent low-band observation estimate with physical slow localization.

An unrestricted-longitudinal version below works on broader noncommuting backgrounds and keeps the full slow Hamiltonian without coefficient loss. Its occupation threshold is $K\gtrsim M(a^2+N/g_0^3)$; the extra $a^2$ is the explicit defect of its flat-kinetic comparison.

The unit's [ENTRY.md](../ENTRY.md) was reread in full for this batch. The result refines the use of the existing exact form argument in [Binary background band](binary-background-band.md), rather than adding another finite-order static correction. The [complete normal-column calculation](binary-vacuum-correction.md) remains useful for identifying what a rank-one dressing would have to control, but is not a premise of (1). The new consequences have not been independently reviewed.

## Physical number

Work on the ordered binary slice $z_e=0$. Fix an absolute sufficiently small $a_0>0$, a separation annulus and the full internal operator tube

$$
d\in[d_0,2d_0],
\qquad |c_\perp|\le a_0c_e,
\qquad
\left(\sum_i\|u_i^{(n)}\oplus u_i^{(m)}\|_{\rm op}^2\right)^{1/2}
\le a_0d,
\qquad d=\sqrt{N/M}\,c_e.
\tag{2}
$$

No child commutator is set to zero. Let $G=I+A^*A$ be the complete principal fast kinetic matrix, $O$ the physical quadratic potential Hessian, and $R$ the positive solution of $RGR=O$. On (2),

$$
G\asymp I,\qquad R\asymp d_0I,
\qquad a_b=p_z-iR_bz,
\qquad H_B^{\rm pr}=\tfrac12a_b^*G_ba_b.
\tag{3}
$$

There are $D=16M$ real bosonic coordinates. Define

$$
\boxed{\quad
\mathcal N_R
=\tfrac12a_b^*R_b^{-1}a_b
=\tfrac12\left(p_z^{\mathsf T}R_b^{-1}p_z
               +z^{\mathsf T}R_bz-D\right).
\quad}
\tag{4}
$$

The spectrum of this number operator is the set of nonnegative integers, regardless of the oscillator frequencies. If $\mathfrak a=(R^{1/2}z+iR^{-1/2}p_z)/\sqrt2$, then $\mathcal N_R=\mathfrak a^*\mathfrak a$ and

$$
H_B^{\rm pr}
=\mathfrak a^*R^{1/2}GR^{1/2}\mathfrak a
\ge c d_0\mathcal N_R.
\tag{5}
$$

The physical fermionic excitation operator similarly obeys $H_F\ge cd_0\mathcal N_F$. These are full Fock-space inequalities. The pointwise moment estimate is

$$
\boxed{\quad
|z|^2\le\frac C{d_0}(\mathcal N_R+M)
\le\frac C{d_0^2}H_B^{\rm pr}+\frac{CM}{d_0}.
\quad}
\tag{6}
$$

The first inequality follows directly from (4) and $R\ge cd_0I$. It does not use a vacuum expectation or an occupation truncation.

## All-vector form

The exact reconstructed kinetic square is retained until the annihilation identity is applied:

$$
K+V_{q,b}-E_B^{\rm pr}
=K_s+\tfrac12a_b^*a_b
 +\tfrac12(Aa_b+Bp_{b_\perp}-\mathcal J_b)^*
             (Aa_b+Bp_{b_\perp}-\mathcal J_b)+W_b.
\tag{7}
$$

The scalar divergence satisfies $|W_b|\le CNd_0^{-1}|z|^2$. The actual mixed Yukawa estimate, followed by (6), gives for a fixed small $\epsilon>0$

$$
\pm F_{\rm mix}
\le\epsilon H_F+\frac{CN}{\epsilon d_0}|z|^2
\le\epsilon H_F+C\lambda H_B^{\rm pr}
 +\frac{CNM}{d_0^2}.
\tag{8}
$$

The same moment bound handles $W_b$. The physical principal ground-energy defect satisfies

$$
|e_G|\le\frac C{d_0^3}
 \left(m\delta_n^2+n\delta_m^2\right),
\qquad
\delta_k^2=\sum_{i<j}\|[u_i^{(k)},u_j^{(k)}]\|_{\rm HS}^2.
\tag{9}
$$

Thus, with $\lambda$ below a fixed absolute constant, the actual unrestricted form obeys

$$
q_H\ge q_{H_s}+cH_B^{\rm pr}+cH_F+V_4
 -\frac C{d_0^3}(m\delta_n^2+n\delta_m^2)
 -\frac{CNM}{d_0^2}.
\tag{10}
$$

This is the existing physical form estimate before its final rank-one complement step. Retain its full number dependence. Put $\epsilon_n=Cm/d_0^3$ and $\epsilon_m=Cn/d_0^3$. Since the child potential is $V_k=\delta_k^2/2$,

$$
H_k-\epsilon_kV_k
\ge(1-\epsilon_k)H_k-\epsilon_k\|F_k\|,
\qquad
\|F_k\|\le Ck^2a_0d_0\quad\text{on (2)}.
\tag{11}
$$

The two final losses sum to at most $Ca_0NM/d_0^2$. Absorb this into the scalar term of (10), and define

$$
q_{s,\epsilon}
=q_{K_c}+(1-\epsilon_n)q_{H_n}+(1-\epsilon_m)q_{H_m}.
\tag{12}
$$

The coefficients are positive once $d_0^3\ge CN$. Equations (5) and (10)--(12) prove (1). They also retain the stronger version with $cH_B^{\rm pr}+cH_F$ instead of the number terms. Neither the slow kinetic energy nor either full child Hamiltonian has been replaced by a pointwise scalar bound.

Start on equivariant compact slow sections in (2), with Schwartz fast dependence. The bounds extend to the local Dirichlet form closure. All fast occupations and all slow momenta remain included. In particular, compact fast cutoffs can be inserted for a localization argument and removed by form closure.

## Retained bosonic band

Let

$$
P_K(b)=\mathbf1_{[0,K]}(\mathcal N_R(b))\otimes I_{\rm fermion},
\qquad K\in\mathbb N_0.
\tag{13}
$$

This retains all fast and slow Clifford states. It is a smooth finite-rank projection on the bosonic factor. To see its smoothness without choosing eigenvectors of $R$, use the unitary coordinate change
$V_Rf(z)=(\det R)^{1/4}f(R^{1/2}z)$.
Then $P_K=V_RP_K(I)V_R^*$, and the reference projection consists of Hermite polynomials of degree at most $K$. On compact slow regions the resulting band sections preserve the local form domain. No frequency-crossing assumption is needed.

Since $\mathcal N_R\ge(K+1)(1-P_K)$, the complete all-vector consequence of (1) is

$$
\boxed{
\begin{aligned}
q_H[u]\ge{}&q_{s,\epsilon}[u]
 +\bigl(c(K+1)-C\lambda M\bigr)d_0\|u\|^2\\
&-c(K+1)d_0\|P_Ku\|^2.
\end{aligned}
}
\tag{14}
$$

The retained nonnegative quartic and fast fermionic forms may also be kept. Choosing $K+1\ge A\lambda M$ with a sufficiently large absolute $A$ gives the actual complement theorem

$$
P_Ku=0
\quad\Longrightarrow\quad
q_H[u]\ge q_{s,\epsilon}[u]
 +c'(K+1)d_0\|u\|^2.
\tag{15}
$$

This holds with $d_0^3\ge CN$, even when $NM/d_0^3$ is large. For a fixed small occupation density $\kappa>0$, take $K=\lfloor\kappa M\rfloor$. If $\lambda\le c_\kappa$, with $c_\kappa$ proportional to $\kappa$, then

$$
q_H[u]\ge q_{s,\epsilon}[u]
 +c_1\kappa Md_0\|u\|^2
 -C_1(\kappa M+1)d_0\|P_Ku\|^2.
\tag{16}
$$

The normal gap in (16) is of order $Md_0$ at fixed $\kappa$. It is conditional on the actual low-number observation term, not an unconditional positive lower bound for the whole binary region.

The bosonic rank of $P_K$ is

$$
\operatorname{rank}_{B}P_K=\binom{16M+K}{K}.
\tag{17}
$$

For $K\asymp\kappa M$, its logarithm is at most
$M[(16+\kappa)\log(16+\kappa)-16\log16-\kappa\log\kappa]+O(\log M)$.
The fermionic factor is unrestricted. Thus (15) is not a small interacting ground band or a rank-independent effective channel. Its benefit is an actual complement estimate and a low-occupation observation target.

## Unrestricted longitudinal background

There is a second version that allows arbitrarily large longitudinal internal diameter. Let

$$
D=\Delta_e\ge g_0I,
\qquad
s^2=\sum_{r\ne e}\|\Delta_r\|_{\rm op}^2\le a^2g_0^2,
\qquad
\Xi=\sum_{r\ne e}\operatorname{Tr}\Delta_r^2\le Ma^2g_0^2,
\tag{18}
$$

where $a$ is a fixed sufficiently small absolute constant. No upper bound on $D$ is imposed, and the matrices in (18) need not commute. Use the physical quadratic potential with flat fast kinetic energy, as in the unrestricted-longitudinal comparison of [Binary background band](binary-background-band.md#uniform-band). Its positive Gaussian precision is $R_b^{\rm fl}=\sqrt{O_b}$ and its minimal frequency is $cg_0$. Define its canonical bosonic number by (4) with $R_b^{\rm fl}$.

The complete comparison ground defect is bounded by $C\Xi/g_0$, and the moment bound uses only the minimal frequency. Dropping the original positive reconstructed kinetic square, in its entirety, gives

$$
\boxed{
q_H[u]\ge q_{H_s}[u]
 +cg_0\langle u,\mathcal N_{R^{\rm fl}}u\rangle
 +cg_0\langle u,\mathcal N_Fu\rangle
 +\langle u,V_4u\rangle
 -CM\left(a^2+\frac N{g_0^3}\right)g_0\|u\|^2.
}
\tag{19}
$$

It holds when $N/g_0^3$ is sufficiently small. All constants are independent of the largest eigenvalue of $D$. In contrast to (1), the slow Hamiltonian is retained with coefficient exactly one. Choosing

$$
K+1\ge AM\left(a^2+\frac N{g_0^3}\right)
\tag{20}
$$

therefore gives a complement gap $c(K+1)g_0$ for the corresponding bosonic number band. The $a^2$ term is necessary for this comparison: on commuting transverse backgrounds its frozen scalar defect is already negative of order $Ma^2g_0$. Equation (19) does not silently replace that comparison by the actual principal quadratic oscillator.

## Physical localization coefficient

For a scalar cutoff $\chi(b)$ depending only on the slow slice coordinates, the exact kinetic identity gives its physical carré du champ

$$
\Gamma(\chi)=|\nabla_b\chi|^2
 +|B\nabla_{b_\perp}\chi|^2
\le C\left(1+\frac{|z|^2}{d_0^2}\right)|\nabla_b\chi|^2.
\tag{21}
$$

The extra term is the reconstructed missing momentum. It cannot be deleted merely because the cutoff is slow. If $|\nabla_b\chi|^2\le J^2d_0/M$, equations (6) and (21) imply the fast-form bound

$$
\boxed{\quad
\Gamma(\chi)
\le CJ^2\left(\frac{d_0}{M}+\frac1{d_0^2}\right)
 +\frac{CJ^2}{Md_0^3}\,d_0\mathcal N_R.
\quad}
\tag{22}
$$

The small coefficient of the number form is explicit. A cutoff at transverse slow radius squared $L^2=M/d_0$ has the assumed gradient scale. A longitudinal relative-center cutoff at radius squared $c_e^2=Md_0^2/N$ has squared gradient $CN/(Md_0^2)$, which is no larger when $d_0^3\ge CN$. Differentiating $d$ in these scaled cutoffs gives the same smaller longitudinal scale.

If an additional full operator-tube cutoff has squared gradient $CJ^2/d_0^2$, its contribution is instead bounded by

$$
CJ^2\left(\frac1{d_0^2}+\frac M{d_0^5}\right)
 +\frac{CJ^2}{d_0^6}\,d_0\mathcal N_R.
\tag{23}
$$

Both estimates hold as forms, including arbitrary fast occupation. Their number term must be absorbed with a localized version of (1), keeping track of the transition support; replacing it by a vacuum moment is not valid.

For an actual parent spectral vector $\psi=\mathbf1_{[0,E]}(H)\psi$, the scalar localization identity is

$$
q_H[\chi\psi]
=\operatorname{Re}\langle\chi^2\psi,H\psi\rangle
 +\tfrac12\langle\psi,\Gamma(\chi)\psi\rangle.
\tag{24}
$$

The first term is at most $E\|\chi^2\psi\|\|\psi\|$, not in general $E\|\chi\psi\|^2$. Combining (16), a genuine parent-band estimate for $P_K\chi\psi$, and a local Caccioppoli argument using (22) is the appropriate extraction step. This note supplies the actual all-vector coercivity and the exact IMS coefficient; it does not assume that the localized vector is itself in the parent spectral subspace.

That extraction is now carried out in [Unfiltered localization inside a thin binary tube](binary-thin-localization.md). It uses the retained number form above to absorb the full fast moment and removes the oscillator filter on an interior thin slow tube. The resulting actual parent-band bound is exponentially small in $\min(M,d_0^3)$; it does not extend the thin slow region to arbitrary wider child backgrounds.

## Limit of a frozen nonlinear charge

A selected supercharge does not by itself remove the broad-background comparison problem. Schematically write its slow curvature multiplier and its quadratic normal multiplier as

$$
V_s=-\sum_{i<j}\theta_s(\gamma^{ij}v)[b_i,b_j],
\qquad
B_2=-\sum_{r<s}\theta_s(\gamma^{rs}v)[z_r,z_s].
\tag{25}
$$

Their anticommutator contains

$$
\{V_s,B_2\}
=\sum_{i<j,r<s}(\gamma^{ij}v)^{\mathsf T}(\gamma^{rs}v)
 \langle[b_i,b_j],[z_r,z_s]\rangle,
\tag{26}
$$

with the consistent normalization of the selected charge. Its scalar two-form contraction is the physical child-curvature/normal-curvature pairing. Its four-form contraction is part of the cancellation of the selected fast charge's four-form defect. Thus a separately frozen square $(E_v+B_2)^2$ is not the physical nonlinear fast operator over a general noncommuting child background.

On the tube (2), the scalar pairing can have size $a_0^2d_0^2|z|^2$. Its smallness is governed by the fixed tube width $a_0$, independently of $\lambda$. Attempting instead to separate the joint slow charge $D_s+B_2$ by the elementary Young inequality while preserving $(1-\epsilon)D_s^2$ produces the negative coefficient $(1-1/\epsilon)B_2^2$ for $0<\epsilon<1$. This discards the positive quartic mechanism one wished to use. These are concrete reasons a selected nonlinear frozen fiber cannot simply be inserted into (7).

The enlarged-band estimates avoid that substitution. A rank-one interacting band with gap controlled solely by $N/d^3$ still requires a joint nonperturbative treatment of slow curvature, nonlinear fast fermion polarization and the physical differential connection. Equation (15) provides an actual intermediate; it does not assert that missing theorem or settle the positive point-spectrum question.

## Nonlinear scalar sea scaffold

A distinct nonperturbative intermediate gives a normalizable non-Gaussian scalar band on the same broad child tube. Fix $b$ satisfying (2), put $\zeta(z)^2=\sum_{r\ne e}\|z_r\|_{\rm op}^2$, and impose Dirichlet data on the bounded convex fast domain

$$
\mathcal D_{\eta,d}=\{z:\zeta(z)<\eta d\},
\tag{27}
$$

where $\eta$ is a fixed sufficiently small absolute constant. This domain restriction is part of the scaffold; it is not a boundary condition added to the canonical BFSS operator.

Let $\mathscr L(b,z)=i\sum_I\Gamma^I\otimes\operatorname{ad}_{\mathbb R}(b_I+z_I)$ be the full one-body Yukawa matrix on the complexification of the real spin/color space. At the scalar center it has outer eigenvalues $\pm d$, each with multiplicity $16M$. For $a_0,\eta$ small, its lowest $16M$ eigenvalues remain separated from the central slow cluster by at least $d/2$. Define only this outer sea energy by $E_{\rm sea}=\frac12\operatorname{Tr}(P_-^{\rm out}\mathscr L)$; the central slow fermions are not included in that scalar trace.

The scalar Dirichlet operator is

$$
S_b=-\tfrac12\nabla_z\cdot G_b\nabla_z
       +V_{q,b}(z)+V_4(z)+E_{\rm sea}(b,z)
\quad\text{on }\mathcal D_{\eta,d}.
\tag{28}
$$

Its potential has a dimension-independent convexity bound. Differentiating the quartic gives a positive square plus $2\sum_{r<s}\langle[z_r,z_s],[v_r,v_s]\rangle$, whose absolute value is at most $4\zeta^2|v|^2$. For the sea, a fast variation $W(v)=D_z\mathscr L[v]$ has $\operatorname{Tr}W(v)^2=32N|v|^2$. The isolated-cluster Hessian formula is
$D^2E_{\rm sea}[v,v]=\sum_{a\in-\mathrm{out},\ b\notin-\mathrm{out}}|W(v)_{ab}|^2/(\lambda_a-\lambda_b)$.
Using the cluster gap and the squared Hilbert–Schmidt norm of this off-diagonal block proves

$$
D^2V_4\ge-4\zeta^2I,
\qquad
-\frac{32N}{d}I\le D^2E_{\rm sea}\le0,
\qquad
D^2(V_{q,b}+V_4+E_{\rm sea})
\ge\left(c_0-4\eta^2-\frac{32N}{d^3}\right)d^2I.
\tag{29}
$$

Here $O_b\ge c_0d^2I$. Therefore $d^3\ge CN$ gives strong convexity and a unique normalized positive ground state $\phi_b$ of (28). The strong-convexity Dirichlet gap comparison in Andrews–Clutterbuck, Theorem 1.3 and its harmonic-oscillator application in Section 6, yields

$$
\boxed{\quad
S_b-e_{\rm sc}(b)
\ge cd\bigl(1-|\phi_b\rangle\langle\phi_b|\bigr).
\quad}
\tag{30}
$$

The primary reference inspected is [Andrews–Clutterbuck, *Proof of the fundamental gap conjecture*, arXiv:1006.1686v2](https://arxiv.org/pdf/1006.1686). A constant linear change of coordinates removes $G_b\asymp I$, and convex-domain approximation handles the nonsmooth operator-norm boundary. The scalar gap is for the whole Dirichlet form domain, without an occupation cutoff or a small-overlap assumption.

The separated one-body clusters also admit a local smooth Spin lift, giving an exact fermionic splitting $F=E_{\rm sea}+F_{\rm fast}^{\rm exc}+F_{\rm slow}^{\rm eff}$, with $F_{\rm fast}^{\rm exc}\ge cd\mathcal N_{\rm fast}$. The slow Clifford matrix $F_{\rm slow}^{\rm eff}(b,z)$ and the fast and slow derivative connections produced by this lift remain in the physical operator. They have not been compared to (30).

In particular the scalar energy cannot be set to zero. At the scalar axis the sea starts as $E_{\rm sea}=-8Md-(4N/d)|z|^2+O_N(|z|^4/d^3)$. Gaussian contraction and the quartic expectation give, at fixed rank,

$$
e_{\rm sc}(d)=-\frac{25NM}{d^2}+O_N(d^{-5}),
\tag{31}
$$

up to an exponentially small Dirichlet-boundary effect. The coefficient is $-32+7$. Its difference from the complete physical scalar cancellation is precisely why (30) is a scalar scaffold rather than an actual binary band theorem. It replaces the polynomial normalization problem with a concrete matrix-valued differential comparison problem; it does not remove that problem.
