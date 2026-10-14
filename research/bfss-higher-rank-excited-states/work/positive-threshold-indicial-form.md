# Positive threshold indicial form

Date: 2026-10-14. Batch: 041. Status: new actual finite-sector scaling limit and an explicit limitation of the available threshold continuation input. The unit [ENTRY](../ENTRY.md) was read in full. The derivation awaits independent review.

## Actual threshold scaling

Fix a finite ordinary Spin(9) reducing sum, with one conjugation sign, whose admitted labels have third row greater than four. Use the fixed physical exterior projection and complementary realization of [global exterior Feshbach reduction](global-exterior-feshbach.md). Fix a positive admitted child threshold $\tau$ and retain the complete internal spectral window containing it, including every admitted multiplicity at $\tau$ and every lower open channel. The exact exterior form is

$$
\mathfrak f_z=K_\Lambda-z+V_z.
\tag{1}
$$

The complementary inverse in this definition acts on the actual closed physical Dirichlet form domain. Its gap is uniform on a neighborhood of $\tau$. The correction is generally nonlocal. For every fixed finite interval of weights, the actual estimates give

$$
V_z:X_q\longrightarrow Y_{q+5/2},
\tag{2}
$$

uniformly on the physical spectral strip of [threshold conormal response](threshold-conormal-response.md). Its separated radial pieces decay exponentially. The estimate used here is (2), not the weaker unrestricted-child complex-deformation error $O(R^{-\beta_\theta})$.

After decomposing into the finitely many admitted relative harmonics and applying the radial unitary $u(r)=r^4f(r)$, the free channel of internal energy $e_a$ and degree $\ell_a$ is

$$
h_a=e_a-\frac12\partial_r^2
+\frac{(\ell_a+3)(\ell_a+4)}{2r^2}.
\tag{3}
$$

Let $\Pi_\tau$ retain every channel with $e_a=\tau$, including its full finite multiplicity, and set

$$
D_\tau=\bigoplus_{a:e_a=\tau}
(\ell_a+3)(\ell_a+4)I_{m_a}.
\tag{4}
$$

For $u\in H^1_0((1,2);\operatorname{Ran}\Pi_\tau)$ define

$$
(\mathcal D_Ru)(r)=R^{-1/2}u(r/R).
$$

Equation (2), applied to two such annular tests, gives

$$
|V_z[\mathcal D_Rv,\mathcal D_Ru]|
\le CR^{-5/2}\|v\|_{H^1(1,2)}\|u\|_{H^1(1,2)}.
\tag{5}
$$

The radial unitary, the fixed internal energy window, and the finite angular sum make these norms equivalent to the corresponding local retained graphs, uniformly for large $R$. Consequently, for $\zeta$ in any fixed compact subset of the allowed scaled spectral strip,

$$
\boxed{
R^2\mathcal D_R^*\Pi_\tau
\mathfrak f_{\tau+\zeta/R^2}
\Pi_\tau\mathcal D_R
=-\frac12\partial_x^2+\frac{D_\tau}{2x^2}-\zeta
+O_{H^1_0\to H^{-1}}(R^{-1/2}).
}
\tag{6}
$$

This is a scaling limit of the actual form. It does not eliminate the lower open channels by an unavailable unweighted inverse; they remain in (1) and in the exact matching problem. A fixed matrix $C/r^2$ in the threshold interaction would survive the scaling in (6). Hence its coefficient is zero: the actual finite-sector correction contains no additional inverse-square indicial matrix.

The resulting threshold indices are exactly

$$
\boxed{
\nu_a=\sqrt{(\ell_a+3)(\ell_a+4)+\frac14}
=\ell_a+\frac72.
}
\tag{7}
$$

The decaying zero solutions are $u_a=r^{1/2-\nu_a}$ in the radial measure $dr$, or $f_a=r^{-\ell_a-7}$ before the radial unitary. Their exact free weighted integrability range is $q<\nu_a-1=\ell_a+5/2$. In particular, every decaying free threshold mode is already square integrable. The actual $5/2$-weight gain bootstraps the radiation-free physical reconstruction to every common weight $q<5/2$, as used in the companion [weighted threshold resolvent](positive-threshold-weighted-resolvent.md).

These statements are confined to the fixed ordinary sector where (2) has been proved. The unrestricted-child Fredholm theorem by itself supplies neither (5) nor a finite threshold normal form in the remaining angular sectors.

## What an inverse-square coefficient would change

For comparison, consider a finite radial system whose threshold operator is exactly

$$
-\frac12\partial_r^2+\frac{D+2C}{2r^2},
\qquad C=C^*.
\tag{8}
$$

Assume $D+2C+I/4$ is positive. Diagonalize this Hermitian matrix, retaining every eigenvalue with its multiplicity, and denote its positive square-root eigenvalues by $\nu_j$. With $\kappa=\sqrt{-2(z-\tau)}$, $\operatorname{Re}\kappa>0$, the decaying radial solutions are

$$
u_j(r,\kappa)=\sqrt r\,K_{\nu_j}(\kappa r).
\tag{9}
$$

The radial Dirichlet-to-Neumann entry at a fixed inner radius $R$ is

$$
m_j(\kappa)
=-\frac12\left[
\frac1{2R}+\kappa
\frac{K_{\nu_j}'(\kappa R)}{K_{\nu_j}(\kappa R)}
\right].
\tag{10}
$$

Changing back to the physical radial density adds only the constant $2/R$ to this convention, so it does not change the branch structure.

For noninteger $\nu>0$, the connection formula for $K_\nu$ and the power series of $I_{\pm\nu}$ give

$$
K_\nu(t)=2^{\nu-1}\Gamma(\nu)t^{-\nu}
\left[A_\nu(t^2)
+b_\nu t^{2\nu}B_\nu(t^2)\right],
\qquad
b_\nu=2^{-2\nu}\frac{\Gamma(-\nu)}{\Gamma(\nu)},
\tag{11}
$$

where $A_\nu,B_\nu$ are analytic near zero and both equal one there. This follows directly from [DLMF 10.27.E4](https://dlmf.nist.gov/10.27.E4). At positive integer order $n$, its limit has a $t^{2n}\log t$ term after factoring out $t^{-n}$; the explicit series is [DLMF 10.31.E1](https://dlmf.nist.gov/10.31.E1).

Thus a noninteger index contributes $\kappa^{2\nu}$ to the local conormal germ, while an integer index contributes $\kappa^{2n}\log\kappa$. Half-integer indices give the familiar meromorphic germ in $\kappa$. Rational noninteger indices admit a finite Puiseux cover; irrational indices do not. Integer-order logarithms require a logarithmic cover. This is a statement about the finite conormal or compact-source germ, not all energy derivatives of a resolvent between fixed polynomially weighted spaces.

The distinction in topology already matters for the free reference. Its leading $\kappa^{2\nu}$ Green coefficient has growing Dirichlet factors proportional to $\phi_0(r)=r^{\nu+1/2}-R^{2\nu}r^{1/2-\nu}$. For this rank-one coefficient to act between symmetric polynomial weights requires $r^{-s}\phi_0\in L^2(dr)$, hence $s>\nu+1$. At $\nu=7/2$ this means $s>9/2$, far beyond the $1<s<5/4$ window used by the actual Neumann inverse. Outgoing waves also grow on the opposite $\kappa$ half-plane. Consequently the weighted continuity theorem must not be renamed norm analyticity of that same weighted operator family.

For the actual system in (6), $C=0$ and every index is half-integer. Therefore an uncomputed inverse-square matrix cannot be invoked as an obstruction in this finite sector. The remaining continuation issue lies in the smaller actual interaction $V_z$.

## Exact tail response

Even with the unshifted index $\nu=7/2$, the smaller tail can affect continuation. The following calculation concerns a scalar comparison family, not a claimed BFSS coefficient. It identifies an obstruction already at the exact first variation, with no uncertainty about a Born remainder.

On $r>R$ take

$$
h_\epsilon=-\frac12\partial_r^2+\frac{12}{2r^2}
+\epsilon r^{-p},\qquad p>\frac52.
\tag{12}
$$

This local interaction satisfies the $5/2$-weight gain and has no nonlocal separated-support term. It is also analytic under radial dilation in a small complex sector. At energy $-\kappa^2/2$, normalize its decaying solution by $u_\epsilon(R,\kappa)=1$ and write $m_\epsilon(\kappa)=-u_\epsilon'(R,\kappa)/2$. At $\epsilon=0$,

$$
u_0(r,\kappa)
=\frac{r^{-3}F(\kappa r)}{R^{-3}F(\kappa R)},
\qquad
F(t)=e^{-t}\left(1+t+\frac25t^2+\frac1{15}t^3\right).
\tag{13}
$$

Differentiate the differential equation in $\epsilon$, impose zero variation at $R$, and use its scalar Green identity. For $\kappa>0$ this gives the convergent identity

$$
\boxed{
\left.\partial_\epsilon m_\epsilon(\kappa)\right|_{\epsilon=0}
=\int_R^\infty r^{-p}u_0(r,\kappa)^2\,dr
=\frac{R^6}{F(\kappa R)^2}
\int_R^\infty r^{-p-6}F(\kappa r)^2\,dr.
}
\tag{14}
$$

There is no conjugation in its analytic continuation; the positive real $\kappa$ identity fixes the sign. Put $P(t)=e^tF(t)$. Its square has coefficient vector

$$
P(t)^2=\sum_{j=0}^6d_jt^j,
\qquad
(d_0,\ldots,d_6)
=\left(1,2,\frac95,\frac{14}{15},\frac{22}{75},\frac4{75},\frac1{225}\right).
\tag{15}
$$

Integrating each term first for $\operatorname{Re}s>0$ and then continuing meromorphically yields

$$
\begin{aligned}
\mathcal M(s)
&:=\operatorname{FP}\int_0^\infty t^{s-1}F(t)^2\,dt\\
&=2^{-s}\Gamma(s)
\sum_{j=0}^6\frac{d_j(s)_j}{2^j}\\
&=\frac{2^{-s}\Gamma(s)}{14400}
(s+1)(s+3)(s+5)(s+8)(s+10)(s+12).
\end{aligned}
\tag{16}
$$

Here $\operatorname{FP}$ denotes precisely the meromorphic continuation of the convergent Mellin integral. The final factorization is the displayed degree-six polynomial identity. For noninteger $p$, termwise incomplete-gamma integration gives the exact local decomposition

$$
\int_R^\infty r^{-p-6}F(\kappa r)^2\,dr
=A_{p,R}(\kappa)+\mathcal M(-p-5)\kappa^{p+5},
\tag{17}
$$

where $A_{p,R}$ is analytic in $\kappa$ near zero. One can see this directly from

$$
\kappa^{p+5}
\sum_{j=0}^6d_j2^{p+5-j}
\Gamma(j-p-5,2\kappa R):
$$

the lower incomplete-gamma series produces only integer powers of $\kappa$, while its complete-gamma term is exactly the second term of (17). Its coefficient is

$$
\boxed{
\mathcal M(-p-5)
=-\frac{2^{p+5}\Gamma(-p-5)}{14400}
p(p+2)(p+4)(3-p)(5-p)(7-p).
}
\tag{18}
$$

For $p=\sqrt7>5/2$, this is nonzero and $p+5$ is irrational. Thus the exact linear response of this allowed tail has an irrational power of $\kappa$; no finite branched cover makes that response meromorphic. At the endpoint $p=5/2$, which also obeys the available weight estimate, it instead has a nonzero $\kappa^{15/2}$ term. It is not a meromorphic germ in the free square-root variable alone.

The comparison rules out an automatic *uniform jointly meromorphic* threshold reduction based only on the weight gain and radial dilation analyticity: such a reduction would make its parameter derivative meromorphic on the same cover, contrary to (14)–(18). It is not asserted here that every fixed nonzero $\epsilon$ has this same leading coefficient; that stronger conclusion would require control of the higher variations. No fractional tail has been identified in the actual BFSS interaction.

At integer $p$, logarithms come from the corresponding Mellin pole when it is not canceled. For example $p=4$ has a nonzero $\kappa^9\log\kappa$ response. The apparent poles at $p=3,5,7$ cancel against the polynomial factors in (18); equivalently, the coefficients of $t^8,t^{10},t^{12}$ in $F(t)^2$ vanish. There is therefore no such logarithm at those orders in this first variation. This cancellation must be retained before drawing conclusions from a candidate radial tail; it is not an all-order cancellation theorem.

## Continuation input still needed

The weighted theorem proves the physical resolvent form

$$
(H_3-z)^{-1}
=-\frac{P_\tau}{z-\tau}+\mathcal R_{\rm reg}^{\pm}(z),
\tag{19}
$$

where the remainder is bounded and norm-continuous up to $\tau$ from each physical half-plane in the stated weighted topology. It does not assert a meromorphic continuation of the finite conormal matrix in $\kappa$.

To obtain such a continuation, the next concrete input is the threshold behavior of the actual nonlocal Schur interaction in (1), including its coupling to every lower channel. Its $5/2$-weight gain and exponential off-diagonal bounds control its size and reconstruction. They do not identify its radial asymptotic coefficients or their Mellin singularities. A coefficient expansion, with a remainder strong enough to continue the resulting conormal map, must be proved for this operator rather than assumed from (2).

More explicitly, for the compact collar source columns $S$ in a fixed matching construction, the unresolved finite response has the form

$$
\boxed{
\mathscr B_\tau(\kappa)
=S^*\bigl[I+G_{0,\Lambda}(z)V_z\bigr]^{-1}
G_{0,\Lambda}(z)S,
\qquad z=\tau-\kappa^2/2.
}
\tag{20}
$$

The free matrix inverse $G_{0,\Lambda}$ includes every retained open, threshold and closed channel; $V_z$ already includes the actual massive complementary inverse. The physical conormal map additionally includes the established reconstruction and compact interface factors. The convergent physical-side inverse in (20) is known. Its expansion or continuation at $\kappa=0$ is the remaining operator question. Equations (14)–(18) show why its answer cannot be read off from a decay exponent alone.
