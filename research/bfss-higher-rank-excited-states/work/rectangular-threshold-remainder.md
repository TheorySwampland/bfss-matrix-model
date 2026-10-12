# Rectangular threshold remainder

Date: 2026-10-12. Status: exact internal Gaussian calculation and explicit threshold upper bound, not independently reviewed. For the four-row superspin rectangle, the trial gives the sharp leading threshold coefficient with an upper error of order $k^{1/3}$ for both prescribed conjugation signs. No matching lower error rate, binding inequality, or eigenvalue conclusion is asserted.

Subsequent result: the [inverse-Gram angular bound](su2-angular-remainder.md) supplies the matching lower error, so the ordinary and both-sign superspin rectangular thresholds now have two-sided remainder $O(k^{1/3})$. The upper calculation below is unchanged.

## Result

Use the specified physical SU(2) normalization

\[
 H_2=-\tfrac12\Delta_X+V_4(X)+B(X),\qquad
 X\in\mathbb R^{9\times3},\qquad
 V_4(X)=\tfrac12\left[(\operatorname{tr}(X^tX))^2
                         -\operatorname{tr}((X^tX)^2)\right].
\]

Pair the first six real rows into the complex $3\times3$ matrix

\[
 Z_{ja}=X_{2j-1,a}+iX_{2j,a},\qquad
 D(X)=\det Z,
\]

and write $Y\in\mathbb R^{3\times3}$ for the last three real rows. For an integer $m\ge0$, a normalized constant gauge-singlet fermion vector $\eta$, and $\omega>0$, normalize

\[
 \Psi_{m,\omega}(X)
 =c_{m,\omega}D(X)^m e^{-\omega|X|^2/2}\eta.
 \tag{1}
\]

Its exact expectations are

\[
 \boxed{
 \langle T\rangle=\tfrac32(m+\tfrac92)\omega,
 \qquad
 \langle V_4\rangle=
 \frac{3(m+4)(m+\tfrac92)}{\omega^2},
 \qquad \langle B\rangle=0.}
 \tag{2}
\]

The minimizing width and energy within this family are

\[
 \omega_m^3=4(m+4),\qquad
 \boxed{\mathcal B_m
 =9\,2^{-4/3}(m+\tfrac92)(m+4)^{1/3}.}
 \tag{3}
\]

Let $C=9\,2^{-4/3}=F(1,1,1)$ and $\kappa=(k,k,k,k)$. For every integer $k\ge3$ and both canonical signs $\chi=\pm1$, the actual exact positive-superspin essential threshold obeys

\[
 \boxed{\tau^W_{\kappa,\chi}
 \le \mathcal B_{k-1}
 =C(k+\tfrac72)(k+3)^{1/3}.}
 \tag{4}
\]

In particular,

\[
 \tau^W_{\kappa,\chi}
 \le Ck^{4/3}
       +\frac{9C}{2}k^{1/3}
       +\frac{7C}{2}k^{-2/3},
 \tag{5}
\]

uniformly in the sign. The exact trial value has expansion

\[
 \mathcal B_{k-1}
 =Ck^{4/3}+\frac{9C}{2}k^{1/3}
       +\frac{5C}{2}k^{-2/3}+O(k^{-5/3}).
 \tag{6}
\]

Equation (5) is an upper remainder estimate. It does not by itself state $|\tau^W_{\kappa,\chi}-Ck^{4/3}|=O(k^{1/3})$.

## Kinetic and fermion term

The polynomial $D^m$ is holomorphic in the paired coordinates, hence harmonic in $\mathbb R^{27}$, and its homogeneous degree is $3m$. It is gauge invariant because the adjoint color action is SO(3) and right multiplication of $Z$ by that action has determinant one. The Gaussian state lies in the operator domain.

For a harmonic polynomial $P$ and a real decaying amplitude $A$, integration by parts gives the exact identity

\[
 \int|\nabla(AP)|^2=\int|P|^2|\nabla A|^2.
 \tag{7}
\]

For $A=e^{-\omega|X|^2/2}$, this says $\langle T\rangle=\frac12\omega^2\langle|X|^2\rangle$. Homogeneity gives the normalization scaling

\[
 \int|D|^{2m}e^{-\omega|X|^2}\,dX
 =\omega^{-(3m+27/2)}
   \int|D|^{2m}e^{-|X|^2}\,dX.
\]

Logarithmic differentiation therefore yields

\[
 \langle|X|^2\rangle=\frac{3m+27/2}{\omega},
\]

which proves the first part of (2).

Write the Yukawa multiplication term as $B(X)=\sum_{I,a}X_{Ia}B_{Ia}$. For each $I$, the three fermionic coefficients $B_{Ia}$ transform as the color adjoint. Because $\eta$ is a gauge singlet, the vector $\langle\eta,B_{Ia}\eta\rangle$ is invariant under SO(3) and must vanish. Thus the fermion expectation vanishes pointwise in $X$, independently of the Spin(9) type of $\eta$. Spatial parity would also make the integrated expectation zero, but the pointwise gauge argument is stronger.

## Complex Gram moment

The normalized bosonic density in (1) is

\[
 |\det Z|^{2m}
 e^{-\omega\operatorname{tr}(Z^\dagger Z)}
 e^{-\omega\operatorname{tr}(Y^tY)}\,dZ\,dY.
\]

Thus $Z$ and $Y$ are independent. Put

\[
 W=Z^\dagger Z,\qquad P=\operatorname{Re}W,\qquad
 R=Y^tY,\qquad X^tX=P+R,\qquad n=m+3.
\]

The complex Gram law is the $3\times3$ complex Wishart law with parameter $n$ and scale $\omega^{-1}$. Its required moments can be obtained without importing a distribution formula. For a positive Hermitian matrix $A$, the substitution $Z=UA^{-1/2}$ gives

\[
 I_m(A):=\int|\det Z|^{2m}e^{-\operatorname{tr}(AZ^\dagger Z)}\,dZ
 =I_m(I)(\det A)^{-(m+3)}.
 \tag{8}
\]

The determinant factor contributes $(\det A)^{-m}$ and the three complex rows contribute the Jacobian $(\det A)^{-3}$. Consequently, for small Hermitian $J$,

\[
 \mathbb E e^{\operatorname{tr}(JW)}
 =\det(I-J/\omega)^{-n}.
 \tag{9}
\]

Differentiating (9), or polarizing its second derivative, gives

\[
 \mathbb E W_{ab}=\frac n\omega\delta_{ab},\qquad
 \mathbb E(W_{ab}W_{cd})
 =\frac1{\omega^2}
   (n^2\delta_{ab}\delta_{cd}+n\delta_{ad}\delta_{bc}).
 \tag{10}
\]

In particular,

\[
 \mathbb E\operatorname{tr}P=\frac{3n}\omega,
 \qquad
 \mathbb E(\operatorname{tr}P)^2
 =\frac{9n^2+3n}{\omega^2}.
 \tag{11}
\]

Each diagonal entry of $P$ has second moment $(n^2+n)/\omega^2$. For $a\ne b$, $P_{ab}=(W_{ab}+W_{ba})/2$ has second moment $n/(2\omega^2)$. Thus

\[
 \mathbb E\operatorname{tr}(P^2)
 =\frac{3n^2+6n}{\omega^2},\qquad
 \mathbb E\frac{(\operatorname{tr}P)^2-\operatorname{tr}(P^2)}2
 =\frac{3n^2-3n/2}{\omega^2}.
 \tag{12}
\]

## Inactive real row

The nine entries of $Y$ are independent real Gaussians of variance $1/(2\omega)$. Their Gram matrix satisfies

\[
 \mathbb E R=\frac3{2\omega}I,
 \qquad
 \mathbb E\operatorname{tr}R=\frac9{2\omega}.
 \tag{13}
\]

For two distinct color columns $Y^a,Y^b\in\mathbb R^3$,

\[
 \mathbb E|Y^a\wedge Y^b|^2
 =\mathbb E\bigl[|Y^a|^2|Y^b|^2-(Y^a\cdot Y^b)^2\bigr]
 =\frac{9-3}{4\omega^2}.
\]

Summing the three column pairs gives

\[
 \mathbb E\frac{(\operatorname{tr}R)^2-\operatorname{tr}(R^2)}2
 =\frac9{2\omega^2}.
 \tag{14}
\]

Independence and (10), (13) give the mixed part

\[
 \mathbb E\bigl[\operatorname{tr}P\operatorname{tr}R
                    -\operatorname{tr}(PR)\bigr]
 =\frac{27n-9n}{2\omega^2}
 =\frac{9n}{\omega^2}.
 \tag{15}
\]

Adding (12), (14), and (15) proves

\[
 \langle V_4\rangle
 =\frac{3n^2+15n/2+9/2}{\omega^2}
 =\frac{3(n+1)(n+3/2)}{\omega^2},
\]

which is the second part of (2). Minimizing the resulting $a\omega+b/\omega^2$ proves (3).

## Exact sector and sign

The [constant fermion seed construction](superspin-parity-seed.md#constant-fermion-seed) provides a normalized gauge-singlet highest vector $\eta=t_A$ of Spin(9) weight $(2,1,1,1)$. The scalar polynomial $D^m$ is a highest vector of weight $(m,m,m,0)$, so its product with this seed has exact physical internal type

\[
 \mu=(m+2,m+1,m+1,1).
\]

Take $m=k-1$. Then

\[
 \mu=(k+1,k,k,1),\qquad
 \kappa=(k,k,k,k).
\]

The [exact harmonic multiplicity formula](minimal-channel-orbit.md#exact-statement) gives

\[
 \sum_{\ell\ge0}
 \dim\operatorname{Hom}_{\operatorname{Spin}(9)}
 (V_\kappa,V_\mu\otimes\mathcal H_\ell)t^\ell
 =t^k(1+t+t^2).
 \tag{16}
\]

Hence the three admitted degrees are exactly $k,k+1,k+2$, each once. The first and third have sign $(-1)^k$, and the middle has the opposite sign. Both prescribed signs use the same physical internal trial and the same energy bound. The variational principle and the established [exact superspin exterior threshold](superspin-exterior-threshold.md) give, for $k>2$,

\[
 \tau^W_{\kappa,\chi}\le e_2(k+1,k,k,1)
 \le\mathcal B_{k-1},
\]

which proves (4). The representation and internal trial construction themselves are valid for every integer $k\ge1$.

Finally, concavity gives $(1+3/k)^{1/3}\le1+1/k$, yielding (5) directly. The binomial expansion through second order gives (6). The existing sharp leading lower result identifies $C$ as the threshold's leading coefficient; the present calculation supplies the quantitative upper error needed when comparing a radius-dependent lower excess with the actual threshold.
