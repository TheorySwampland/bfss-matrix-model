# Binary source observation module

Date: 2026-10-22. Batch: 078. Status: the first four normal Taylor constraints of the original radial source have an exact ordered shape-operator recurrence. The third constraint introduces both the actual quartic potential coefficient and a new, independent shape observation. Its three-row auxiliary Gram has determinant $(1467/8)h^4[1+O(h^{4/3})]$. The first three constraints admit arbitrary initial degree-five shape data after choosing the degree-seven data, even when their scalar-reference forcing is zero. This is a finite nonclosure result, not a physical invisible eigenstate or a no-go theorem for the full infinite system.

The unit [ENTRY](../ENTRY.md) was read in full. The original source and its adjoint are those of [source adjoint reduction](binary-source-adjoint-reduction.md); the exact scalar reference and complete forcing are those of [source potential return](binary-source-potential-return.md). The first shape row from [source radial closure](binary-source-radial-closure.md) is used without rerunning its old certificate. New finite calculations below concern the next ordered words and the second shape return. Only this note is retained; the new arithmetic was evaluated inline through uv run. The companion [source shape coordinate](binary-source-shape-coordinate.md) treats the actual inverse shape coefficients and the distinct ordered-preparation obstruction.

All statements remain in the original $(\Lambda,C)=((6,6,6,0),-1)$ sector. Here $s=|q|$ is the physical normal-position radius. It is not the Fourier radial momentum varied by the original Gaussian family.

## Actual scalar equation

Use the original pulled-back eigenfield $z$, with every filter and endpoint operator in its original order, and its complete $T$ occupation $z_T$. Let

$$
\begin{aligned}
H_{\rm sh}&=\frac{p_R^2+p_C^2}{2}+2\sqrt2R,
&A&=H_{\rm sh}-E,
&t&=h^2,\\
a_\pm&=\frac{R}{\sqrt2}\pm\sqrt{\frac32}\,C,
&\chi&=\frac32,\\
\delta(R,C,s)&=\sqrt{a_+^2+\chi s^2}
+\sqrt{a_-^2+\chi s^2}-a_+-a_- .
\end{aligned}
\tag{1}
$$

The fixed regular chart has $a_\pm$ bounded away from zero. The exact scalar-reference equation is

$$
\left(A-\frac{h^2}{2}\Delta_q+\delta(R,C,s)\right)z_T=F,
\qquad
F=P_Td_{\rm src}-P_T\mathcal R_cz
-\left(K_{\rm ax}+\frac{6h^2}{R^2}\right)z_T.
\tag{2}
$$

Here $\mathcal R_c=A_c-H_{\rm sc}$ and $d_{\rm src}$ have their complete meanings in the cited potential-return note. Thus $F$ retains the mechanical-axis term, all retained occupation couplings, internal matrices, endpoint conjugation, fixed-filter commutator, physical fast complement, and tubular-filter/Cauchy contribution. In particular the tubular $\chi(H_\Omega)$ has not been replaced by $\chi(E)$.

The actual scalar potential has the local expansion

$$
\delta(R,C,s)=\sum_{j\ge1}\alpha_j(R,C)s^{2j},
\qquad
\alpha_j=\binom{1/2}{j}\chi^j
\left(a_+^{1-2j}+a_-^{1-2j}\right).
\tag{3}
$$

Write $B=\alpha_1$, $C_2=\alpha_2$ and $D_3=\alpha_3$ when displaying ordered words. Explicitly,

$$
B=\frac{\chi}{2}(a_+^{-1}+a_-^{-1}),\qquad
C_2=-\frac{\chi^2}{8}(a_+^{-3}+a_-^{-3}),\qquad
D_3=\frac{\chi^3}{16}(a_+^{-5}+a_-^{-5}).
\tag{4}
$$

These are genuine shape multipliers from the physical triangle potential. They commute with each other, but not with $A$.

## Finite radial jet

Let $u_l(R,C,s)$, for $l=5,7$, be the two actual angular contractions against the source pieces $T_l$, before the fixed tangential average. All other angular components remain in $F$. Write their regular normal jets, and the corresponding contractions of $F$, as

$$
u_l=s^l\sum_{n\ge0}u_{l,n}(R,C)s^{2n},
\qquad
f_l=s^l\sum_{n\ge0}f_{l,n}(R,C)s^{2n},
\qquad c_l=u_{l,0}.
\tag{5}
$$

Only finitely many Taylor coefficients are used below. No convergence of an eigenfield Taylor series is assumed. These statements require the indicated normal jets and tangential differential graphs; they apply first to smooth pullbacks and otherwise only after that regularity is established.

The actual normal Casimir eigenvalues are $l(l+6)$, so

$$
\Delta_q\bigl(s^{l+2n+2}T_l(\widehat q)\bigr)
=4(n+1)(n+l+4)s^{l+2n}T_l(\widehat q).
\tag{6}
$$

Taking finite jets of (2) gives the exact recurrence

$$
\boxed{
2t(n+1)(n+l+4)u_{l,n+1}
=A u_{l,n}
+\sum_{j=1}^{n}\alpha_j u_{l,n-j}
-f_{l,n}.
}
\tag{7}
$$

No projection of a product such as $A\alpha_j$ has been replaced by $\alpha_jA$. The sign of the last term follows from moving the radial Laplacian coefficient to the other side of (2).

Let $g^{\rm cut}$ be the original tangential Gaussian/odd-Hermite factor, with its fixed chart cutoff and common normalization, and put $Gv=\langle g^{\rm cut},v\rangle_{R,C}$. For a field annihilated by the original radial source family, the established normal-position constraint is

$$
(s\partial_s-5)Gu_5+(s\partial_s+13)Gu_7=0.
\tag{8}
$$

The fixed normal cutoff equals one near $q=0$ and therefore contributes no local Taylor coefficient there. Substitution of (5) into (8) yields

$$
\boxed{
m\,Gu_{5,m}+(m+9)\,Gu_{7,m-1}=0,
\qquad m\ge1.
}
\tag{9}
$$

This is the consequence of the original Fourier-radial Gaussian family already proved by its exact adjoint reduction. No additional position multiplier has been declared an observed source.

## Ordered word

Define

$$
\begin{aligned}
\Delta_{l,n}&=(2t)^n n!(l+4)_n,
&\Delta_{l,0}&=1,\\
P_{l,0}&=I,
&P_{l,n+1}
&=A P_{l,n}
+\sum_{j=1}^{n}
\frac{\Delta_{l,n}}{\Delta_{l,n-j}}
\alpha_jP_{l,n-j},\\
F_{l,0}&=0,
&F_{l,n+1}
&=A F_{l,n}
+\sum_{j=1}^{n}
\frac{\Delta_{l,n}}{\Delta_{l,n-j}}
\alpha_jF_{l,n-j}
+\Delta_{l,n}f_{l,n}.
\end{aligned}
\tag{10}
$$

Here $(x)_n$ is the rising factorial. Every ratio in (10) is an explicit positive integer times $t^j$. Induction in (7) gives

$$
u_{l,n}=\Delta_{l,n}^{-1}(P_{l,n}c_l-F_{l,n}).
\tag{11}
$$

The normalization between the two harmonic degrees is particularly simple:

$$
\frac{m+9}{m}\frac{\Delta_{5,m}}{\Delta_{7,m-1}}=180t
\quad\text{for every }m\ge1.
\tag{12}
$$

Set

$$
d=A c_5+180t c_7,\qquad
W_m=P_{5,m}-P_{7,m-1}A,\qquad
R_m=F_{5,m}+180tF_{7,m-1}.
\tag{13}
$$

The first four members of the resulting observation module have the exact common form

$$
\boxed{
G\!\left(P_{7,m-1}d+W_mc_5\right)=GR_m.
}
\tag{14}
$$

The new finite ordered-word calculation is

| $m$ | $P_{7,m-1}$ | $W_m$ |
| --- | --- | --- |
| $1$ | $I$ | $0$ |
| $2$ | $A$ | $18tB$ |
| $3$ | $A^2+22tB$ | $18t(AB+BA)+720t^2C_2$ |
| $4$ | $A^3+22tAB+48tBA+1056t^2C_2$ | $18t(A^2B+ABA+BA^2)+t^2(720AC_2+1584C_2A+1188B^2)+47520t^3D_3$ |

In particular the coefficient of $C_2A$ is $1584$, whereas that of $AC_2$ is $720$. Treating these two words as interchangeable would lose an actual shape derivative. A finite free-word calculation with exact integer coefficients verified (10), (12), and every entry of this table for $m\le4$.

For clarity, the first three complete forcing combinations are

$$
\begin{aligned}
R_1={}&f_{5,0},\\
R_2={}&A f_{5,0}+18t f_{5,1}+180t f_{7,0},\\
R_3={}&A^2 f_{5,0}+18tA f_{5,1}
+40tB f_{5,0}+720t^2f_{5,2}\\
&+180tA f_{7,0}+3960t^2f_{7,1}.
\end{aligned}
\tag{15}
$$

Equation (10) supplies the fourth forcing without dropping any term. Equations (14)--(15) are differential identities for the actual field. They do not assert that a shape multiplier preserves $\operatorname{Range}(\mathbb H_h-E)$.

## New shape row

The third equation of (14) requires the shape row

$$
q_2=(A^2+22tB)g^{\rm cut}
\tag{16}
$$

acting on $d$, in addition to $q_0=g^{\rm cut}$ and $q_1=Ag^{\rm cut}$. The multiplier $B$ is real, and the adjoint of $A^2+22tB$ has the same ordered expression on these test functions. At the fourth equation the adjoint reverses the $AB$ and $BA$ words.

Its independence can be quantified by a new finite calculation. Before the fixed cutoff, use

$$
g=g_{01},\qquad
\varepsilon=h^{2/3},\qquad
E_{\rm sh}=4a_0+\varepsilon,\qquad
K=\varepsilon^{-1}(H_{\rm sh}-E_{\rm sh}).
\tag{17}
$$

Here $g_{jk}=\varphi_j^\sigma(R-R_0)\varphi_k^\sigma(C)$ uses normalized Hermite functions, with the original $R_0=\sqrt2a_0$ and $\sigma=\varepsilon$.

The previously known first vector is

$$
Kg=2g_{11}-\frac{\sqrt2}{4}g_{21}
-\frac{\sqrt6}{4}g_{03}.
\tag{18}
$$

One further application of the actual scalar shape operator gives

$$
\begin{aligned}
K^2g={}&\frac92g_{01}
-\frac{\sqrt6}{4}g_{03}+\frac{\sqrt{30}}8g_{05}
-\sqrt6\,g_{13}\\
&+\frac{15\sqrt2}{4}g_{21}
+\frac{\sqrt3}{4}g_{23}
-\sqrt6\,g_{31}+\frac{\sqrt6}{8}g_{41}.
\end{aligned}
\tag{19}
$$

The displayed Hermite functions are mutually orthonormal. Direct finite arithmetic yields

$$
\operatorname{Gram}[g,Kg,K^2g]
=
\begin{pmatrix}
1&0&9/2\\
0&9/2&-3/2\\
9/2&-3/2&123/2
\end{pmatrix},
\qquad
\det=\frac{1467}{8}.
\tag{20}
$$

Equivalently,

$$
r_2=K^2g-\frac92g+\frac13Kg,
\qquad
r_2\perp\operatorname{span}\{g,Kg\},
\qquad
\boxed{\|r_2\|^2=\frac{163}{4}.}
\tag{21}
$$

All profiles in (18)--(21) have odd $C$-Hermite index. This calculation preserves the original charge-conjugation parity.

Let $Q_{01}$ be the orthogonal projection off $\operatorname{span}\{q_0,q_1\}$ in the auxiliary shape space. The fixed cutoff is restored using its original common scalar, not by introducing separately normalized preparations. Its commutators with $H_{\rm sh}$ and $H_{\rm sh}^2$ are retained; their source-side norms are $O(h^N)$ for every fixed $N$, since the transition is separated from the Gaussian center.

The smooth actual multiplier $B$ satisfies

$$
\|(B-B(R_0,0))g^{\rm cut}\|\le C\varepsilon.
\tag{22}
$$

Since $Q_{01}g^{\rm cut}=0$, (19)--(22) give, with the cutoff terms retained in the stated remainder,

$$
\boxed{
\|Q_{01}q_2\|
=\frac{\sqrt{163}}2h^{4/3}+O(h^{8/3}),
\qquad
\det\operatorname{Gram}[q_0,q_1,q_2]
=\frac{1467}{8}h^4[1+O(h^{4/3})].
}
\tag{23}
$$

These estimates hold on the fixed regular shape chart for sufficiently small $h$. They are auxiliary shape Grams. They are not the Gram after the actual nonunitary physical filters.

For $E$ in a fixed compact set, the three-row observation map

$$
d\longmapsto
\bigl(\langle q_0,d\rangle,\langle q_1,d\rangle,
\langle q_2,d\rangle\bigr)
\tag{24}
$$

has a right inverse of norm $O(h^{-4/3})$. This follows by orthogonalizing the rows: their successive residual norms are $1+O(h^\infty)$, $(3/\sqrt2)h^{2/3}+O(h^\infty)$, and the first quantity in (23). The bounded triangular subtractions involve $E_{\rm sh}-E$ and the fixed shape coefficients.

## Finite nonclosure

The first three equations of (14) can be written

$$
\begin{aligned}
\langle q_0,d\rangle&=GR_1,\\
\langle q_1,d\rangle&=GR_2-18t\,G(Bc_5),\\
\langle q_2,d\rangle&=GR_3-
G\!\left([18t(AB+BA)+720t^2C_2]c_5\right).
\end{aligned}
\tag{25}
$$

The independence in (23) is an explicit finite obstruction to eliminating $d$ using only these three equations. For any chosen smooth admissible $c_5$ and any prescribed three right sides, (24) supplies a $d$ satisfying (25). Then

$$
c_7=\frac{d-Ac_5}{180h^2}
\tag{26}
$$

and the recurrence (7) supplies the required finite normal jets. In particular this construction is possible with $R_1=R_2=R_3=0$ and arbitrary $c_5$. It preserves the allowed shape parity. Its explicit coefficient costs include $h^{-4/3}$ in (24) and $h^{-2}$ in (26).

This is a statement about finite formal jets of the scalar-reference equation. It neither constructs a full eigenfield nor satisfies the infinitely many later source constraints, the full coupled physical equation, or its boundary conditions. The actual forcing in (2) is constrained by that full equation and has not been treated as independent physical input.

The first multiplier already displays the missing shape observation quantitatively. With

$$
v^{\rm cut}=n_g^{-1}\theta Kg,\qquad
c_\theta=n_g^{-1}[H_{\rm sh},\theta]g,
\qquad e_0=E_{\rm sh}-E,
\tag{27}
$$

the exact cutoff identity is
$Ag^{\rm cut}=e_0g^{\rm cut}+\varepsilon v^{\rm cut}+c_\theta$.
Combining the first two equations of (25) therefore gives

$$
\boxed{
18h^2\,G(Bc_5)
=G(R_2-e_0R_1)
-h^{2/3}\langle v^{\rm cut},d\rangle
-\langle c_\theta,d\rangle.
}
\tag{28}
$$

The coefficient of the normalized extra shape row after division by $18h^2$ is
$(1/(6\sqrt2)+O(h^\infty))h^{-4/3}$.
Thus this jet identity itself does not provide a small relative coefficient for that unobserved row.

Likewise, isolating the quartic multiplier in the third equation would require

$$
720h^4\,G(C_2c_5)
=GR_3-\langle q_2,d\rangle
-18h^2G((AB+BA)c_5).
\tag{29}
$$

Both terms on the right are additional observations. In particular

$$
[A,B]v=-h^2\nabla B\cdot\nabla v
-\frac{h^2}{2}(\Delta B)v,
\tag{30}
$$

where the derivatives are in $(R,C)$. Commuting $A$ past $B$ therefore creates an actual derivative row; it does not justify deleting one. The fourth equation of (14) exhibits the next new multiplier $D_3$, the independent product $B^2$, and two different orders of the $A,C_2$ words.

## Scope

Right composition by a radial input derivative is permitted because it still prepares a member of the original linear radial source family. It supplies the exact constraint (8) and its jets. Applying the actual Hamiltonian supplies (7) with the full forcing (2). Neither operation permits arbitrary left multiplication of a physical range vector by $B$, $C_2$, a shape coordinate, or a momentum operator.

Nor does multiplication inside the auxiliary preparation commute with the fixed ordered physical source map. If that map is written $\mathcal K_h$, then $\mathcal K_h\mu\Phi_h$ differs from $\mu_{\rm phys}\mathcal K_h\Phi_h$ by the actual preparation commutator. The companion shape-coordinate note retains this separate defect. The present calculation never replaces either source by the other.

The finite result is therefore precise: the first four actual scalar radial jets generate the ordered relations (14), and the first three require three independent shape rows with the explicit Gram (23). They do not close on the original tangential Gaussian row. A proof of exhaustive physical point coupling still needs control of these new rows and the full forcing, or a different argument for the infinite system. No conclusion about invisible eigenstates follows from the finite nonclosure alone.
