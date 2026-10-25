# The physical gauge diagonal at a Pauli fiber

Batch 92 continuation: the [Pauli displacement calculation](core-pauli-displacement-correlation.md) retains the actual nonnegative ground overlap and bosonic displacement with matching logarithmic coefficient $3/8$ per $N^2$. Positivity and stabilizer support give a valid joint displacement/thermal upper comparison after a constant Casimir cut. The lower result remains pointwise and uncompressed; no physical heat lower bound or neighborhood integral follows.

## Result and scope

At an actual two-component Pauli tuple, the stabilizer projection and the complete Yukawa thermal factor can be evaluated together. Their normalized correlation is one positive Weyl integral with an explicit temperature-dependent pair kernel. This gives an extensive stabilizer saving in the physical diagonal estimate, without a Hölder split. The estimate also applies as an upper comparison after any constant full-color Casimir compression.

The same calculation identifies a limitation. The negative Pauli ground energy survives the stabilizer projection with an exponentially large zero-mode multiplicity. More strongly, one actual Pauli ground vector has a nonnegative overlap with every gauge rotation. Its contribution to the genuine physical gauge diagonal is bounded below by an explicit extensive penalty, so gauge averaging does not erase that negative fiber branch. This latter lower bound concerns the uncompressed pointwise phase. It is neither a lower bound for physical heat nor a statement that the same branch survives the noncommuting full-color compression with the same weight.

These batch-91 derivations await independent review. The full physical kinetic operator, scalar potential and source occupation remain separate parts of the unresolved core-capacity problem.

## Stabilizer support of the actual diagonal

Let $U_g$ be the full fermion gauge representation. At a nonzero tuple $y$, the physical oscillator diagonal used in the simultaneous gauge-diagonal calculation has the form

$$
A(y)=k_{\rm diag}(y)\int_{SU(N)}
\exp\left[-s\left(1-\langle n_y,gn_y\rangle\right)\right]U_g\,dg,
\qquad n_y=y/|y|,\qquad s\ge0.
\tag{1}
$$

The scalar kernel is normalized to its ordinary oscillator diagonal. Its positive-contraction property follows from the actual physical heat kernel, or from the positive coherent-tensor expansion being developed with this note. We do not repeat that expansion.

Let $H_y$ be the full stabilizer of $y$ and $P_{H_y}=\int_{H_y}U_h\,dh$. The scalar coefficient in (1) is both left and right $H_y$ invariant. Consequently $A=P_{H_y}AP_{H_y}$, and the diagonal contraction gives $0\le A\le k_{\rm diag}P_{H_y}$. If $P$ is any constant full-color Casimir projection, it commutes with $P_{H_y}$ and with $A$. Since $\Phi(y)$ commutes with the stabilizer, finite-dimensional trace Jensen gives

$$
\boxed{
\begin{aligned}
\operatorname{Tr}_{P\mathcal F}\left(PA(y)P\,e^{-2\beta P\Phi(y)P}\right)
&\le k_{\rm diag}(y)
\operatorname{Tr}_{P\mathcal F}\left(P_{H_y}e^{-2\beta P\Phi(y)P}\right)\\
&\le k_{\rm diag}(y)
\operatorname{Tr}_{\mathcal F}\left(P_{H_y}P e^{-2\beta\Phi(y)}\right)\\
&\le k_{\rm diag}(y)Z_{H_y}(\beta;y),
\end{aligned}
}
\tag{2}
$$

where $Z_{H_y}=\operatorname{Tr}(P_{H_y}e^{-2\beta\Phi(y)})$. For the second line, diagonalize the compressed field on the simultaneous $P$ and $H_y$-invariant space and apply scalar spectral Jensen to each eigenvector. No commutation of $P$ with $\Phi$ is assumed. This is a valid upper comparison for the ordinary surviving color complement as well as for a finite band.

The exact color-dependent diagonal weight may give a stronger bound. Equation (2) is an alternative comparison; its scalar entropy saving is not to be multiplied by a separately optimized Casimir saving without a joint estimate.

## Pauli tuple and complete one-particle module

Take $N=2m$, $d=N^2-1$, $a,b>0$, and $x^2=a^2+b^2$. The actual tuple and quartic energy are

$$
y_1=\frac a{\sqrt N}\sigma_3\otimes I_m,
\qquad y_2=\frac b{\sqrt N}\sigma_1\otimes I_m,
\qquad y_i=0\ (i\ge3),
\qquad |y|=x,
\qquad U(y)=\frac{2d}{N^2}a^2b^2.
\tag{3}
$$

The normalization and complete nonzero frequency are those of [the actual Pauli calculation](core-interacting-band-quantum.md#normalization-and-pauli-decomposition). The full stabilizer consists of $I_2\otimes V$ with $(\det V)^2=1$. Its action on the fermion module depends only on $\operatorname{Ad}_V$, so its normalized invariant projection is the same as averaging the effective $U(m)$ adjoint action. This includes the disconnected stabilizer component.

Use the real complex structure $\gamma_1\gamma_2\gamma_3$ on the sixteen spinor labels. It commutes with the two active gamma matrices and the gauge group. The resulting complex one-particle space has eight spinor copies of the color adjoint. Its field is number preserving with zero one-particle trace, so the full Clifford trace is the ordinary exterior-algebra determinant in this polarization.

Under the effective stabilizer, the complex color space is $(\mathbf1\oplus\mathbf3)\otimes\operatorname{ad}_m\oplus\mathbf3$, where $\mathbf3$ is the Pauli triplet and the final triplet is stabilizer trivial. On the triplet the two-component spin coupling has eigenvalues $\pm2x$ with multiplicity two each and zero with multiplicity two. The four complex spin-doublet copies therefore give the complete list

$$
\begin{array}{c|c}
\text{one-particle eigenvalue}&\text{effective stabilizer representation}\\ \hline
+\nu&8(\operatorname{ad}_m\oplus\mathbf1)\\
-\nu&8(\operatorname{ad}_m\oplus\mathbf1)\\
0&16\operatorname{ad}_m\oplus8\mathbf1
\end{array}
\qquad
\nu=\frac{2x}{N\sqrt d}.
\tag{4}
$$

Its complex dimension is $32m^2-8=8d$. Both fermion parities and every zero mode remain. In particular the full ground energy is $\mu_0=-8m^2\nu=-4Nx/\sqrt d$.

## Exact thermal stabilizer correlation

Put $d_m=m^2-1$ and $p=e^{-2\beta\nu}\in(0,1]$. The full thermal trace is

$$
Z_F(\beta;y)=\operatorname{Tr}e^{-2\beta\Phi(y)}
=p^{-8m^2}\,2^{16m^2-8}(1+p)^{16m^2}.
\tag{5}
$$

This agrees with the previous complete Clifford frequency formula. To evaluate the stabilizer projection, insert its actual adjoint action in the same determinant. Pair the negative occupation factor with its positive partner using the reciprocal eigenvalue pairs of the adjoint representation. Equation (4) gives exactly

$$
\boxed{
Z_H(\beta;y)
=p^{-8m^2}\,2^8(1+p)^{16}
\int_{U(m)}
\det(1+\operatorname{Ad}_h)^{16}
\det(1+p\operatorname{Ad}_h)^{16}\,dh.
}
\tag{6}
$$

All determinant factors in this integral are real and nonnegative: every nontrivial adjoint eigenvalue has its reciprocal conjugate, and the neutral factors are positive. Dividing by (5) yields the exact normalized correlation

$$
\boxed{
R_m(p):=\frac{Z_H}{Z_F}
=\int_{U(m)}
\left[\frac{\det(1+\operatorname{Ad}_h)}{2^{d_m}}\right]^{16}
\left[\frac{\det(1+p\operatorname{Ad}_h)}{(1+p)^{d_m}}\right]^{16}\,dh.
}
\tag{7}
$$

Thus the stabilizer and Yukawa weights are evaluated in one trace. Replacing the stabilizer by a full-color singlet projection would give a different formula.

For $z_{ij}=4\sin^2((\theta_i-\theta_j)/2)$, let $b_p=p/(1+p)^2$. The Weyl formula converts (7) to the positive scalar integral

$$
\boxed{
R_m(p)=\frac1{m!}\int_{[0,2\pi]^m}
\prod_{i<j}F_p(z_{ij})\prod_i\frac{d\theta_i}{2\pi},
\qquad
F_p(z)=z(1-z/4)^{16}(1-b_pz)^{16}.
}
\tag{8}
$$

The neutral-root normalization cancels exactly. In particular no additional power of $(1+p)$ or two remains outside (8).

## Explicit upper bound

Logarithmic differentiation shows that $F_p$ has one interior maximum, at

$$
z_p=\frac8{17+68b_p+\sqrt{(17+68b_p)^2-528b_p}},
\qquad
M_p=F_p(z_p).
\tag{9}
$$

Indeed its stationary equation is $33b_pz^2-(17+68b_p)z+4=0$, and the displayed expression selects the smaller root. It also gives $z_0=4/17$ by continuity. Therefore

$$
\boxed{
R_m(p)\le\frac{M_p^{m(m-1)/2}}{m!},
\qquad
M_0=\frac{4\cdot16^{16}}{17^{17}},
\qquad
M_1=\frac{4\cdot32^{32}}{33^{33}}.
}
\tag{10}
$$

The leading rate $-\frac12\log M_p$ increases from approximately $1.20846$ to $1.54745$ as $p$ increases from zero to one. This monotonicity also follows directly from $F_p(z)$ because $b_p$ is increasing. The earlier [full eight-flavor singlet bound](core-orbit-casimir-heat.md#low-casimir-dimension) supplies the additional valid bound $R_m(p)\le Cm^3e^{-31m^2/25}$: each normalized determinant ratio is at most one, so the integrand in (7) is at most $[\det(1+\operatorname{Ad}_h)/2^{d_m}]^8$. One may take the smaller of these two proved upper bounds.

At $N=2m$ the explicit pair rate is one quarter as large per $N^2$. Equations (2), (5) and (10) are a concrete upper estimate on the actual Pauli fiber correlation, applicable even when the original field has first been compressed by a constant full-color cut. They do not give the value of the exact color-weighted diagonal after that compression.

## The surviving negative ground space

Filling the whole negative band in (4) produces a stabilizer-trivial determinant line: its character is $\det(\operatorname{Ad}_h)^8=1$. The remaining zero modes give the exact stabilizer-invariant ground multiplicity

$$
\boxed{
\dim\bigl(\ker(\Phi(y)-\mu_0)\bigr)^{H_y}
=2^8\dim\left[\bigwedge(\mathbb C^{16}\otimes\operatorname{ad}_{m,\mathbb C})\right]^{U(m)}.
}
\tag{11}
$$

This multiplicity is exponentially large in $m^2$, not merely nonzero. Here is an elementary sufficient bound. Let $R=\bigwedge(\mathbb C^8\otimes\operatorname{ad}_{m,\mathbb C})=\bigoplus_\lambda a_\lambda V_\lambda$. It is self-dual, and the invariant dimension in (11) without its factor $2^8$ equals $\sum_\lambda a_\lambda^2$. Each highest weight has integer coordinates of sum zero and magnitude at most $8(m-1)$, so at most $(16m+1)^m$ types occur. Weyl's dimension formula and the bound $\lambda_i-\lambda_j\le16m$ give $\log\dim V_\lambda\le\tfrac12m(m-1)\log17+\tfrac34m^2$. For the last term, the right Riemann sum for $(1-u)\log(1/u)$ is bounded by its integral $3/4$. Cauchy--Schwarz applied to $\dim R=\sum a_\lambda\dim V_\lambda$ now proves

$$
\boxed{
\sum_\lambda a_\lambda^2
\ge\exp\left[
16d_m\log2-m(m-1)\log17-\frac32m^2-m\log(16m+1)
\right].
}
\tag{12}
$$

Its leading coefficient is $16\log2-\log17-3/2\approx6.75714>0$. Thus stabilizer projection preserves the entire negative ground-energy slope as temperature decreases, with a large actual invariant zero-mode module. This is a fiber multiplicity statement. It does not count physical spatial low-energy states, and the full-color Casimir projection has not been inserted into (11).

## A nonnegative ground overlap in the full gauge group

There is a more direct statement about the genuine diagonal (1). Choose the Pauli ground Slater vector $\psi_0$ with the whole negative one-particle band filled and all zero modes empty. In the complex polarization above, write the spin part as four copies of $\mathbb C^2$. On each copy, $\mathsf T=i\sigma_2\mathsf K$ is a Kramers antiunitary, with complex conjugation also applied to the real color basis. It has square $-I$, commutes with the Pauli one-particle field, and commutes with every gauge action: complex conjugation changes the sign of the imaginary Hermitian adjoint generator, while spin time reversal changes the sign of each Pauli matrix.

Consequently the negative-band projection $P_-$ is $\mathsf T$ invariant, and $P_-U_gP_-$ is a quaternionic matrix on its range. Its complex determinant is nonnegative: nonreal eigenvalues occur in conjugate pairs and real eigenvalues have even algebraic multiplicity. The gauge Fock vacuum in this polarization is invariant, so the exact Slater overlap is

$$
\boxed{
\langle\psi_0,U_g\psi_0\rangle
=\det\bigl(P_-U_gP_-\big|_{\operatorname{Ran}P_-}\bigr)\ge0,
\qquad \dim_{\mathbb C}\operatorname{Ran}P_-=8m^2=2N^2.
}
\tag{13}
$$

The statement concerns this particular actual pure ground vector. It does not assert positivity of every matrix coefficient or of a color-truncated fermion character.

## Explicit weight in the physical diagonal

An elementary Haar packet gives a quantitative lower bound for (13) inside (1). Because the adjoint action ignores a common phase, the full-gauge integral may be taken over $U(N)$. Fix $\delta=1/4$ and restrict ordered eigenangles to the disjoint intervals $[j\delta/N,(j+1/2)\delta/N]$, $0\le j<N$, including all their permutations. The Weyl factor $1/N!$ cancels those permutations. On this packet $\|g-I\|\le\delta$ and $\|\operatorname{Ad}_g-I\|\le2\delta$. Its Haar measure is at least

$$
b_N:=\left(\frac{\delta}{4\pi N}\right)^N
\prod_{k=1}^{N-1}
\left(\frac{\delta k}{\pi N}\right)^{2(N-k)},
\qquad
\frac1{N^2}\log b_N\longrightarrow\log(\delta/\pi)-\frac32.
\tag{14}
$$

Indeed angle differences are at least $\delta|i-j|/(2N)$, and $|e^{it}-1|\ge2|t|/\pi$ on the relevant interval. The logarithmic limit is the elementary integral $2\int_0^1(1-u)\log u\,du=-3/2$.

On this packet every singular value of the compressed matrix in (13) is at least $1-2\delta=1/2$. Its nonnegative determinant is therefore at least $2^{-2N^2}$. The scalar coefficient in (1) is everywhere at least $e^{-2s}$. Because the overlap is nonnegative everywhere, discarding the rest of the group integral is legitimate and gives

$$
\boxed{
\langle\psi_0,A(y)\psi_0\rangle
\ge k_{\rm diag}(y)e^{-2s}b_N2^{-2N^2}
=k_{\rm diag}(y)
\exp\left[-2s-(C_A+o(1))N^2\right],
}
\tag{15}
$$

where $C_A=\log(4\pi)+3/2+2\log2\approx5.41732$. The lower bound is conservative but explicit and uniform in the Pauli amplitudes, which enter only through the actual $s$ and scalar diagonal.

Since $\psi_0$ is an eigenvector of the original uncompressed field, its diagonal spectral contribution is positive and yields the genuine correlated pointwise estimate

$$
\boxed{
e^{-2\beta U(y)}\operatorname{Tr}\left(A(y)e^{-2\beta\Phi(y)}\right)
\ge k_{\rm diag}(y)e^{-2s}b_N2^{-2N^2}
\exp\left[\beta\left(\frac{8Nx}{\sqrt d}-\frac{4d}{N^2}a^2b^2\right)\right].
}
\tag{16}
$$

For example, at $a=b=x/\sqrt2$ the last coefficient tends to $8x-x^4$, which is positive on a nonempty interval inside the radius-two core. At native time $\beta=td$ and $s/d\to\sigma$, division by $k_{\rm diag}$ gives the normalized logarithmic lower bound

$$
\liminf_{N\to\infty}\frac1d
\log\left[
\frac{e^{-2tdU(y)}\operatorname{Tr}(A(y)e^{-2td\Phi(y)})}{k_{\rm diag}(y)}
\right]
\ge t(8x-x^4)-2\sigma-C_A.
\tag{17}
$$

This retains the real physical gauge diagonal and the original Yukawa field in one expression. It shows a full negative ground branch with a fixed extensive gauge-overlap debit, rather than an annihilation of that branch by the physical projection.

## Limitation of the comparison

The upper bound (2) is valid after a constant Casimir cut; the lower bounds (15)--(17) are proved only for the original uncompressed field. The cut ground vector is no longer an eigenvector of the compressed field, and the nonnegative Slater-overlap argument does not survive by assertion. Small removed norm alone cannot transfer an exponentially small diagonal weight. This is the specific missing correlation if one tries to turn (17) into a limitation of the final color-compressed estimate.

Nor is a pointwise lower bound for a Golden--Thompson integrand a lower bound for the physical heat trace. The original quantum kinetic energy can compensate the negative fiber energy. The Pauli orbit also has zero ambient measure, and no adequate rank-uniform neighborhood integral is claimed here. The new conclusions are the exact stabilizer thermal correlation, its explicit upper bound, its surviving invariant ground module, and a lower contribution of one actual ground vector to the genuine uncompressed physical diagonal. The strict compressed core capacity and the original finite-mass point-spectrum problem remain open.

## Provenance

The unit entry was reread in full. The actual Pauli normalization and frequency list, full adjoint Fock representation, eight-flavor singlet bound and physical oscillator diagonal are accepted own-unit inputs. The stabilizer-resolved mode list, exact thermal Weyl integral, explicit pair maximum, invariant ground multiplicity, Kramers overlap and Haar-packet bound are derived here. The Markdown style skill is applied. No external source, other unit, forum, AGENTS2.md, independent old-proof audit, shared metadata edit or commit is part of this focused derivation. Decimal constants only evaluate displayed formulas; no numerical spectrum is used.
