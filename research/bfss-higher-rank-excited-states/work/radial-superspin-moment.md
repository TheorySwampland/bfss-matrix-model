# Radial superspin moment

Date: 2026-10-12. Status: new exact radial compression and finite Gaussian moments, pending independent review. These are computational benchmarks and constraints on a local variational test; no binding result is asserted.

## Result

Use the ordinary SU(3) highest seed $s_3$ of weight $\lambda=(8,8,8,0)$, with $C_\lambda=312$, and let $\psi(X)=f(|X|)s_3$ for a smooth radial amplitude with the required decay. Normalize $\|\psi\|=1$, and write $T_f=\langle T\rangle$, $V_f=\langle V_4\rangle$. The Yukawa mean is zero. The local operator $A=HC_W$ from [local-superspin-moment.md](local-superspin-moment.md) has the exact compressed form

$$
\boxed{
\langle\psi,A\psi\rangle
=\frac{860}{3}T_f+\frac{938}{3}V_f.
}
\tag{1}
$$

In particular its charge-weighted superspin Casimir mean lies between $860/3$ and $938/3$, independently of the radial profile. This does not specify the norm or energy of an individual superspin component.

For the normalized Gaussian $\psi_\omega=c_\omega e^{-\omega|X|^2/2}s_3$, the exact moments are

$$
\boxed{
\begin{aligned}
q[\psi_\omega]&=18\omega+216\omega^{-2},\\
\langle\psi_\omega,A\psi_\omega\rangle
&=5160\omega+67536\omega^{-2},\\
\|H\psi_\omega\|^2
&=333\omega^2+7632\omega^{-1}+52326\omega^{-4}.
\end{aligned}}
\tag{2}
$$

At $\omega=3$ these are respectively $78$, $22984$, and $6187$. They give low-order benchmarks for an ordered-charge Gaussian/Wick calculation without constructing the fermion Fock vector.

## Charge contraction

Let $d=8$, $D=9d=72$. Write $S_a$ for the real antisymmetric spinor rotation matrices in the convention of the local superspin identity, so that the fermion generator is

$$
J_a^F=\frac i2\sum_{b=1}^d\theta^{b,t}S_a\theta^b.
$$

The full ordinary generator acts on a radial seed as $J_a\psi=fJ_a^Fs_3$. The exact identity is

$$
A=H(C_J+18)-\frac i2\sum_aJ_aD^tS_aD.
\tag{3}
$$

Since $S_a$ is Clifford grade two, gamma contraction in nine spatial dimensions gives

$$
\sum_{I=1}^9\gamma^I S_a\gamma^I=5S_a,
\qquad
\sum_{I<J}(\gamma^{IJ})^tS_a\gamma^{IJ}=8S_a.
\tag{4}
$$

The first formula follows by commuting each gamma through a grade-two product. For the second, square the first sandwich operator: the diagonal $I=J$ contribution is $9S_a$, while the distinct pairs occur twice, giving $(5^2-9)S_a/2=8S_a$. Reversing both gamma-pair orientations does not change this result.

To evaluate the quadratic form of $D^tS_aD$, move the left charge onto the bra. Radial isotropy gives

$$
\int\overline{\partial_{Ib}f}\,\partial_{Jc}f
=\frac{2T_f}{9d}\delta_{IJ}\delta_{bc}.
\tag{5}
$$

For the quadratic charge coefficient $Q_{IJ}^b=[X_I,X_J]^b$, isotropy and antisymmetry give

$$
\int |f|^2 Q_{IJ}^bQ_{KL}^c
=\frac{V_f}{18d}\delta_{bc}
(\delta_{IK}\delta_{JL}-\delta_{IL}\delta_{JK}).
\tag{6}
$$

Here $I<J$ and $K<L$ in the charge sum. Indeed $V_4=\frac12\sum_{I<J,b}(Q_{IJ}^b)^2$, with $36d$ equivalent entries. The integrated mixed kinetic/quadratic term vanishes by spatial inversion. Equations (4)–(6) therefore imply, as a form compressed between constant fermion vectors,

$$
\int\overline f\,D^tS_aD\,f
=\left(\frac{10T_f}{9d}+\frac{4V_f}{9d}\right)
\sum_b\theta^{b,t}S_a\theta^b.
\tag{7}
$$

The notation on the left includes integration by parts of the left charge; it does not assert a pointwise differential identity. Substituting $\sum_b\theta^{b,t}S_a\theta^b=-2iJ_a^F$ into (3), and using $\sum_a\|(J_a^F)s_3\|^2=C_\lambda$, gives

$$
\langle A\rangle
=\left[18+C_\lambda\left(1-\frac{10}{9d}\right)\right]T_f
+\left[18+C_\lambda\left(1-\frac4{9d}\right)\right]V_f.
$$

At $d=8$, $C_\lambda=312$, this is (1). Polarization extends the identity to the corresponding radial sesquilinear form. Smooth radial compact support suffices initially; finite required weighted derivatives permit the stated cutoff limit.

## Gaussian fourth-potential moment

The probability density of $\psi_\omega$ has independent real coordinates with variance $v=1/(2\omega)$. For one pair of independent traceless Hermitian SU(3) Gaussian matrices, let

$$
W(X,Y)=\|[X,Y]\|^2.
$$

Conditioning on $X$, the quadratic Gaussian identity gives

$$
\mathbb E_Y W=6v\|X\|^2,
\qquad
\mathbb E_Y W^2
=v^2\left[(6\|X\|^2)^2
+2\operatorname{Tr}_{\mathrm{ad}}(\operatorname{ad}X)^4\right].
$$

All adjoint powers here use the nonnegative square of the adjoint action; their fourth trace is independent of the bracket sign convention. The eigenvalue-difference formula gives

$$
\operatorname{Tr}_{\mathrm{ad}}(\operatorname{ad}X)^4
=6\operatorname{Tr}_3X^4+6(\operatorname{Tr}_3X^2)^2
=9\|X\|^4,
$$

where the last equality is the traceless SU(3) fourth-trace identity. Since the color dimension is eight,

$$
\mathbb E W=48v^2,\qquad
\mathbb E W^2=4320v^4,\qquad
\operatorname{Var}W=2016v^4.
$$

Two distinct pairs sharing one spatial matrix have covariance $576v^4$, from the variance of $6v\|X\|^2$. Disjoint pairs are independent. There are $36$ unordered pairs and $252$ unordered pairs of pairs sharing a spatial matrix. Therefore

$$
\begin{aligned}
\mathbb E V_4&=\frac12\cdot36\cdot48v^2=216\omega^{-2},\\
\operatorname{Var}V_4
&=\frac14(36\cdot2016+2\cdot252\cdot576)v^4
=5670\omega^{-4},\\
\boxed{\mathbb E V_4^2}&=52326\omega^{-4}.
\end{aligned}
\tag{8}
$$

These are finite Gaussian contractions, not statistical estimates.

## Hamiltonian second moment

On the Gaussian,

$$
T\psi_\omega=(36\omega-\tfrac12\omega^2r^2)\psi_\omega.
$$

Thus $\|T\psi_\omega\|^2=333\omega^2$. Homogeneity gives

$$
\mathbb E[r^2V_4]=\frac{D+4}{2\omega}\mathbb E V_4,
\qquad
2\operatorname{Re}\langle T\psi_\omega,V_4\psi_\omega\rangle
=7344\omega^{-1}.
$$

The [seed contraction](extremal-fermion-seed.md) gives $\|B\psi_\omega\|^2=288/\omega$. Its cross terms with the scalar kinetic and quartic factors vanish because $\langle s_3,B(X)s_3\rangle=0$ pointwise. Combining this with (8) proves the last line of (2). The [exact arithmetic record](radial-superspin-moment.json) is produced by [radial_superspin_moment.py](radial_superspin_moment.py).

For any real normalized charge direction $v$, $D_v^2=H$ on the physical space. Hence an ordered four-charge word $D_v^4$ has Gaussian expectation $6187$ at width three, and an ordered two-charge word has expectation $78$. These benchmarks use the full gauge-invariant Gaussian seed and the specified charge normalization.

## Variational limitation

The currently explicit superspin threshold lower bounds on the finite ordinary-seed support are $L(\kappa_3)\le L(9)=1.3127368\ldots$. A local threshold-envelope test formed only from these lower bounds cannot work on this unprojected radial seed family. Indeed, every allowed envelope has value at most $L(9)$ on the support. For $r\ge1$, its moment difference is bounded below by

$$
\langle H^{r+1}\rangle-L(9)\langle H^r\rangle.
$$

Moment-ratio monotonicity for the positive spectral measure gives $\langle H^{r+1}\rangle/\langle H^r\rangle\ge q[\psi]/\|\psi\|^2$. The already proved [complete radial two-channel lower bound](finite-quantum-trial.md), whose space contains the present one-channel seeds, is $q[\psi]/\|\psi\|^2\ge(11/2)6^{4/3}>64$. Thus the displayed difference is positive whenever it is defined. This is a limitation of this seed family with the currently available quantitative lower bounds, not of every local superspin criterion.

The exact bounded projection onto one superspin can have a different energy distribution from the full radial seed. Neither (1) nor this argument bounds its Rayleigh quotient from below. The eight-charge construction and a stronger channel lower estimate therefore remain separate possibilities; none is established by the low-order moments alone.
