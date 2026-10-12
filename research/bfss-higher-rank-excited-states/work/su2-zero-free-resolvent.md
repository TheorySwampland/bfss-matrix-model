# SU(2) zero free resolvent

Date: 2026-10-12. Status: a direct all-angular derivation for the nine-dimensional scalar comparison operator, not independently reviewed. The estimate below supplies a zero-uniform comparison resolvent and a zero-energy weight bootstrap. Applying it to the physical Schur operator still requires the actual remainder estimate and the matching argument.

The weighted Sobolev convention is the one in [SU(2) Schur resolvent map](su2-schur-resolvent-map.md). The central point is that the angular operator stays positive in a radial multiplier identity; no constant from a fixed spherical harmonic estimate is subsequently summed over angular momentum.

## Statement

Let $R\ge1$, $\Omega_R=\{x\in\mathbb R^9:r=|x|>R\}$, and $K_D=-\Delta_D/2$, with the Dirichlet form realization. Write

\[
X_a=H^1_a(\Omega_R)
=\{u:r^au,r^a\nabla u\in L^2,\ \operatorname{tr}u=0\},
\qquad
Y_a=H^{-1}_a(\Omega_R)=(X_{-a})^*.
\tag{1}
\]

Norms use the sum of the two indicated $L^2$ norms. Equivalently, the norm on $Y_a$ is comparable, uniformly for $R\ge1$, to the infimum of $\|r^af_0\|_2+\|r^af_1\|_2$ over $f=f_0+\operatorname{div}f_1$. All statements extend to an arbitrary fixed Hilbert-space fiber, with constants independent of its dimension.

For every $s\ge1$ and finite $E_*$,

\[
\boxed{
\sup_{z\notin[0,\infty),\ |z|\le E_*}
\|(K_D-z)^{-1}\|_{Y_s\to X_{-s}}
\le C_{s,E_*}R^{2-2s}.
}
\tag{2}
\]

The same bound holds for the incoming and outgoing boundary values at $0<\lambda\le E_*$. Their strong limits on these weighted form spaces exist. For

\[
1<s<\frac52,
\tag{3}
\]

both boundary families and the nonreal resolvent converge in operator norm $Y_s\to X_{-s}$ to a common zero Green operator $G_D(0)$ as $z\to0$. In particular this includes the requested $1<s<5/4$. The continuity modulus proved here, for fixed $R$, is

\[
\|G_D(z)-G_D(0)\|_{Y_s\to X_{-s}}
\le C_{R,s,E_*}|z|^{(s-1)/(s+1)}
\tag{4}
\]

for sufficiently small $|z|$. No optimality of this exponent is claimed.

At exactly zero there is the stronger all-angular Green bound

\[
\boxed{
G_D(0):Y_{q+2}\longrightarrow X_q,
\qquad -\frac92<q<\frac52,
}
\tag{5}
\]

with constants uniform in $R\ge1$. This range includes every $q$ between $-s$ and $0$ in (3), and also $q=s$ needed for the norm-continuity proof.

## Critical radial estimate

Take a smooth compactly supported source $f$ and $u=(K_D-z)^{-1}f$. Set

\[
\kappa=\sqrt{-2z},\quad \sigma=\Re\kappa>0,
\qquad
w(r,\omega)=e^{\kappa r}r^4u(r,\omega),
\qquad
\mathcal A=-\Delta_{\mathbb S^8}+12.
\tag{6}
\]

Then $w(R,\omega)=0$ and

\[
-\partial_r^2w+r^{-2}\mathcal A w+2\kappa\partial_rw
=2e^{\kappa r}r^4f.
\tag{7}
\]

Multiply (7) by $r e^{-2\sigma r}\partial_r\bar w$, integrate in $dr\,d\omega$, and take real parts. The result is

\[
\begin{split}
&\frac12\int_R^\infty e^{-2\sigma r}(1+2\sigma r)
\left(\|\partial_rw\|_{\mathbb S^8}^2
+r^{-2}\langle\mathcal Aw,w\rangle_{\mathbb S^8}\right)dr\\
&\quad+\frac R2e^{-2\sigma R}
\|\partial_rw(R,\cdot)\|_{\mathbb S^8}^2\\
&=2\Re\int_R^\infty\int_{\mathbb S^8}
r^5e^{(\kappa-2\sigma)r}f\,\partial_r\bar w\,d\omega\,dr.
\end{split}
\tag{8}
\]

The obstacle term has the favorable sign. For example, the first integration by parts contributes $+R e^{-2\sigma R}|w'(R)|^2/2$, while the angular boundary term is zero because $w(R)=0$.

There is no missing boundary condition at infinity in (8). First integrate to a finite outer radius. Since $u\in H^1_0$ for nonreal $z$, the nonnegative densities $e^{-2\sigma r}\|w'\|^2$ and $e^{-2\sigma r}r^{-2}\langle\mathcal Aw,w\rangle$ are integrable. A sequence of outer radii makes their radius-multiplied sum tend to zero. Along this sequence the outer boundary term vanishes. Monotone convergence handles the remaining nonnegative integral; the right side has compact radial support.

Put

\[
X=\|e^{-\sigma r}\partial_rw\|_{L^2(dr\,d\omega)},
\qquad
Y=\|e^{-\sigma r}r^{-1}w\|_{L^2(dr\,d\omega)}
=\|r^{-1}u\|_2,
\qquad F=\|rf\|_2.
\]

Since $\mathcal A\ge12$, equation (8) yields $X^2+12Y^2\le4FX$. Completing the square gives

\[
\boxed{
\|r^{-1}(K_D-z)^{-1}f\|_2
\le\frac1{\sqrt3}\|rf\|_2.
}
\tag{9}
\]

This bound is independent of $R$, $z$, every angular degree, and the fiber dimension. Extra multiplication weights give, for $s\ge1$,

\[
\|r^{-s}(K_D-z)^{-1}f\|_2
\le\frac1{\sqrt3}R^{2-2s}\|r^sf\|_2.
\tag{10}
\]

The whole-space version follows by sending the inner endpoint to zero for smooth solutions. This multiplier is the free nine-dimensional specialization of the method underlying [Burq, Planchon, Stalker and Tahvildar-Zadeh, *Strichartz estimates for the Wave and Schrödinger Equations with Potentials of Critical Decay*, Theorem 3](https://arxiv.org/pdf/math/0401019). The exterior boundary sign and all form-space consequences used here were derived above and below.

## Form-space lift

For $u=(K_D-z)^{-1}f$, integration against $r^{-2s}\bar u$ gives the weighted energy estimate

\[
\|r^{-s}\nabla u\|_2^2
\le C\left(
|\langle f,r^{-2s}u\rangle|
+(|z|+R^{-2})\|r^{-s}u\|_2^2\right).
\tag{11}
\]

The $R^{-2}$ term comes from $|\nabla r^{-s}|\le sR^{-1}r^{-s}$ and absorption of one half of the gradient term. Bounded cutoff weights justify the test, followed by removal of the cutoff.

For $f\in L^2_s$, (10) and (11) give

\[
\|(K_D-z)^{-1}f\|_{X_{-s}}
\le C_{s,E_*}R^{2-2s}\|f\|_{L^2_s}
\qquad(|z|\le E_*,\ R\ge1).
\tag{12}
\]

Indeed, with $U=\|r^{-s}u\|_2$, one has

\[
|\langle f,r^{-2s}u\rangle|
\le R^{-2s}\|f\|_{L^2_s}U,
\]

and the gradient bound is at most a constant times $(R^{1-2s}+\sqrt{|z|}R^{2-2s})\|f\|_{L^2_s}$. Taking adjoints of (12) gives the corresponding $Y_s\to L^2_{-s}$ estimate. For general $f\in Y_s$, use

\[
|\langle f,r^{-2s}u\rangle|
\le C_sR^{-2s}\|f\|_{Y_s}\|u\|_{X_{-s}}
\tag{13}
\]

in (11), insert this dual $L^2$ bound, and absorb the term linear in $\|r^{-s}\nabla u\|_2$. This proves (2). Compact smooth source approximation extends every step to $Y_s$.

## Zero Green bound

Use the derivative-shifted spaces

\[
Z_q=\{u:r^qu,r^{q+1}\nabla u\in L^2,\ \operatorname{tr}u=0\},
\qquad
W_{q+2}=(Z_{-q-2})^*.
\tag{14}
\]

The source space $W_{q+2}$ consists of $f=f_0+\operatorname{div}f_1$ with $r^{q+2}f_0,r^{q+1}f_1\in L^2$. The ordinary source space $Y_{q+2}$ embeds in it for $R\ge1$.

Set $a=q+1$, $u=r^{-a}v$, and test the weak equation against $r^ah$. The resulting bounded form on $\dot H^1_0(\Omega_R)$ is

\[
b_a(v,h)=\frac12\int_{\Omega_R}
\left(\nabla v-a\frac{x}{r^2}v\right)\cdot
\left(\nabla\bar h+a\frac{x}{r^2}\bar h\right)dx.
\tag{15}
\]

Its real part is exactly

\[
\Re b_a(v,v)=\frac12\left(\|\nabla v\|_2^2-a^2\|v/r\|_2^2\right).
\tag{16}
\]

The nine-dimensional Hardy inequality follows by integrating the square $|\nabla v+(7/2)xv/r^2|^2$ after zero extension across the sphere:

\[
\|v/r\|_2\le\frac27\|\nabla v\|_2.
\tag{17}
\]

Consequently $b_a$ is coercive whenever $|a|<7/2$, with coercivity constant $\tfrac12(1-4a^2/49)$. Multiplication by $r^{-a}$ identifies $\dot H^1_0$ with $Z_q$, with equivalent norms throughout this open interval. Lax–Milgram proves

\[
K_D:Z_q\xrightarrow{\sim}W_{q+2},
\qquad -\frac92<q<\frac52.
\tag{18}
\]

For an ordinary form source $f=f_0+\operatorname{div}f_1\in Y_{q+2}$, the transformed source satisfies

\[
\begin{split}
|\langle f,r^ah\rangle|
\le\bigg[
\frac27\|r^{q+2}f_0\|_2
+R^{-1}\left(1+\frac{2|a|}{7}\right)\|r^{q+2}f_1\|_2
\bigg]\|\nabla h\|_2.
\end{split}
\tag{19}
\]

Thus the inverse in (18) satisfies

\[
\|r^qG_D(0)f\|_2+\|r^{q+1}\nabla G_D(0)f\|_2
\le C_q\inf_{f=f_0+\operatorname{div}f_1}
\left(\|r^{q+2}f_0\|_2+R^{-1}\|r^{q+2}f_1\|_2\right).
\tag{20}
\]

This proves (5), uniformly in $R\ge1$. For the range (3), it also proves the zero version of (2), since $Y_s\hookrightarrow Y_{2-s}$ with norm at most $C_sR^{2-2s}$ and one may set $q=-s$.

For clarity, (5) is a Green-map estimate, whereas (18) is the isomorphism statement. The differential operator does not map all of the ordinary $X_q$ boundedly into $Y_{q+2}$; a formulation on those two ordinary spaces requires the graph domain $\{u\in X_q:K_Du\in Y_{q+2}\}$.

Uniqueness holds even if a homogeneous solution is initially only in $X_q$. Weighted Caccioppoli with test $\chi_L^2r^{2q+2}h$ shows $r^{q+1}\nabla h\in L^2$ from $r^qh\in L^2$. Thus $h\in Z_q$, and (16) gives $h=0$. In particular the Green operators constructed at different weights agree wherever their sources overlap and one solution lies in both target spaces.

The interval in (5) is sharp for unrestricted scalar data. At and above its upper endpoint a generic compact radial source has an excluded $r^{-7}$ tail. Below its lower endpoint the nonzero Dirichlet harmonic function $1-(R/r)^7$ lies in $Z_q$. At either endpoint, put $b=q+9/2\in\{0,7\}$ and choose a nonzero $\chi\in C_c^\infty((1,2))$. The test functions $u_L=r^{-b}L^{-1/2}\chi(\log(r/R)/L)$ have zero boundary trace and satisfy $\|r^qu_L\|_2\asymp1$, whereas $\|r^{q+2}\Delta u_L\|_2=O(L^{-1})$. Thus a bounded Green estimate fails at both endpoints as well.

## Boundary value and zero continuity

For compact sources in finitely many spherical harmonics, the usual radial Green construction gives the incoming and outgoing boundary value at each $\lambda>0$. More explicitly, in degree $\ell$ the two Bessel solutions have order $\nu=\ell+7/2$; the outgoing solution is $r^{-7/2}H^{(1)}_\nu(\sqrt{2\lambda}\,r)$, and the inner Dirichlet solution is the combination of $J_\nu$ and $Y_\nu$ vanishing at $R$. The outgoing denominator cannot vanish for positive real frequency: $J_\nu$ and $Y_\nu$ are real there and have nonzero Wronskian. On each finite set of angular degrees these formulas converge locally with one derivative as the nonreal parameter approaches $\lambda$ from the appropriate half-plane, and their $r^{-4}$ outgoing tail is uniformly in $X_{-s}$ for $s>1/2$.

Such sources are dense in $Y_s$. The uniform estimate (2) therefore extends these limits strongly to every source in $Y_s$, for $s\ge1$, with the same all-angular bound. This step uses the finite-degree formula only for existence on a dense set; no degree-dependent bound enters (2).

Now fix $1<s<5/2$ and a smooth radial source cutoff $\chi_M$, equal to one for $r\le M$ and zero for $r\ge2M$, with $M\ge2R$. Multiplication and duality give

\[
\|(1-\chi_M)f\|_{Y_1}\le C_sM^{1-s}\|f\|_{Y_s},
\qquad
\|\chi_Mf\|_{Y_{s+2}}\le C_sM^2\|f\|_{Y_s}.
\tag{21}
\]

The critical estimate at $s=1$ and the zero estimate at $q=-1$ control the tail contribution to $G_D(z)-G_D(0)$ by $C_{R,s,E_*}M^{1-s}$. For the compact source, (5) at $q=s$ gives

\[
\|G_D(0)\chi_Mf\|_{L^2_s}
\le C_sM^2\|f\|_{Y_s}.
\tag{22}
\]

In particular this zero solution is in unweighted $L^2$, and the ordinary form resolvent identity is applicable:

\[
\big(G_D(z)-G_D(0)\big)\chi_M
=zG_D(z)G_D(0)\chi_M.
\tag{23}
\]

Equations (12), (21), and (22) prove

\[
\|G_D(z)-G_D(0)\|_{Y_s\to X_{-s}}
\le C_{R,s,E_*}\left(M^{1-s}+|z|M^2\right).
\tag{24}
\]

The same identity and bound hold for the positive boundary values by their strong limiting construction. Taking $M\asymp|z|^{-1/(s+1)}$ proves (4), and first taking $M$ large and then $z$ small proves norm continuity without selecting a modulus.

## Use in the physical exterior

The scalar estimate (2) has exactly the radius factor $R^{2-2s}$. It can therefore compensate a Schur-remainder bound of the form $\|V(z)\|_{X_{-s}\to Y_s}\le C R^{2s-5/2}$: the product has norm $O(R^{-1/2})$. Any such $5/2$-gain bound must be established for the actual physical remainder; it is not a conclusion of the free argument.

The zero bound (5) permits weight improvement whenever that remainder produces a source in a correspondingly stronger $Y_{q+2}$ space. It is uniform over the full angular direct sum, so no unproved fixed-angular-momentum-to-global passage is needed. These free statements do not establish physical threshold regularity, remove a physical zero eigenspace, or prove absence of positive eigenvalues.
