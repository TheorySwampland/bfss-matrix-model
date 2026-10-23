# Binary static charge radiation

Date: 2026-10-23. Batch: 092. Status: actual radiation incidence in the additional ordinary type $(15,0,0,0)$ inside the unchanged complete Dirichlet observation. A static, numerically bounded charge reconstruction and its global physical spectral cutoff give an actual Hamiltonian intertwining defect. Together with the explicit outgoing packet, they give a compact physical source whose filtered radiation overlap exceeds $31/64$. The complete child Hamiltonian and the physical gauge and Clifford spaces are retained. This is one additional sector, not complete coverage or an aggregate-deficit bound. The deductions await independent review.

The unit [ENTRY](../ENTRY.md) and current [STATUS](../STATUS.md) were read. The numerical input is the already evaluated [compact charge lift](su3-numerical-compact-charge-lift.md), equations (17)–(20), together with its [retained graph](su3-numerical-retained-graph.md). No earlier coefficient calculation or certificate is rerun.

## Actual local input

Fix one unit real physical charge spinor and write

$$
Q^2=H:=H_3^{\rm phys},\qquad
S^2=K:=H_2^{\rm phys}+\tfrac12p_y^2.
\tag{1}
$$

Both charges are self-adjoint on their physical spaces. The true binary fast embedding $J$ uses the normalized cut vacuum, exact density and gauge reconstruction. Put $r=|y|$, $t_B=|B|/r$ and $\epsilon=2^{-12}$. The local correction at charge parameter zero is denoted $Z_R=Z_{0,R}$. For $R\ge2^{17}$ and a slow coefficient supported in

$$
2R\le r\le4R,\qquad t_B\le\epsilon/2,
\tag{2}
$$

the accepted actual estimates are

$$
\begin{aligned}
\|Z_Rf\|&\le2^{16}R^{-3/2}\|f\|_{\mathcal V},\\
\|Z_Rf\|_{D(Q)}&\le2^{16}R^{-1}\|f\|_{\mathcal V},\\
Q(J+Z_R)f-JSf&=\mathcal B_Rf,
\qquad \|\mathcal B_Rf\|\le2^{37}R^{-5/2}\|f\|_{\mathcal V},\\
\|f\|_{\mathcal V}^2&=\|f\|^2+\|Sf\|^2.
\end{aligned}
\tag{3}
$$

The compact correction has radial support $3R/2<r<9R/2$, child support $t_B<3\epsilon/4$ and fast support $|Y|<15/16$. Its minimal compressed-charge cokernel and all final support collars have already been included in (3). It is not an inverse with a discarded cokernel. The child operator in (1) is never replaced by a point projection or a scalar channel energy.

## Static radial assembly

Let $a\ge2^{17}$ and $R_j=2^{j/2}a$, $j\ge0$. Choose nonnegative scalar functions $\eta_j(r)$ supported in $[2R_j,4R_j]$ such that

$$
\sum_j\eta_j=\xi_a,\qquad
\xi_a=0\text{ for }r\le5a/2,\qquad
\xi_a=1\text{ for }r\ge3a,
\qquad |\eta'_j(r)|\le2^8/r.
\tag{4}
$$

One construction starts with a bump on $[2,4]$, equal to one on $[9/4,15/4]$ and with derivative at most eight, divides its radial translates by their sum, and multiplies by a switch from zero to one on $[5a/2,3a]$. The denominator is at least one on that switch and afterwards. At most three input annuli and at most five enlarged output annuli meet any point. The deliberately loose derivative in (4) includes the normalization derivative.

Choose $\theta(t_B)$ equal to one for $t_B\le\epsilon/4$, zero for $t_B\ge\epsilon/2$, with $|\theta'|\le8/\epsilon$. Define

$$
\vartheta_j=\eta_j\theta,\qquad
\vartheta=\xi_a\theta,\qquad
D f=J\vartheta f+\sum_j Z_{R_j}\vartheta_jf.
\tag{5}
$$

The sums are locally finite in physical output. On the charge graph, (3), finite overlap and the scalar charge product rule make $D:D(S)\to D(Q)$ bounded. On every bounded $K$ spectral window it is also an $L^2$-bounded identification. All the coefficients are static; no derivative of $Z_R$ in time or in the annular index is taken.

The exact first-order defect is

$$
\boxed{
\mathcal R:=QD-DS
=\sum_j\mathcal B_{R_j}\vartheta_j
-\sum_jZ_{R_j}\vartheta_jS
+J[S,\vartheta].
}
\tag{6}
$$

Indeed, applying (3) to $\vartheta_jf$ first gives a term $-Z_{R_j}S\vartheta_jf$. Its $-Z_{R_j}[S,\vartheta_j]f$ part cancels the correction's product-rule term exactly. The remaining bare terms sum to $J[S,\vartheta]$. This cancellation is why no derivative estimate for the correction is needed.

Here is one sufficient numerical envelope. Define

$$
\begin{gathered}
w_a(r)=\mathbf1_{\{r\ge2a\}}r^{-3/2},\\
\mathcal E_a=\{5a/2\le r\le3a\}
\cup\{r\ge5a/2,\ \epsilon/4\le t_B\le\epsilon/2\}.
\end{gathered}
\tag{7}
$$

Then, first on the compact slow core and subsequently on $D(S^2)$,

$$
\boxed{
\|\mathcal R f\|
\le2^{64}\left[
\sum_{k=0}^2\|w_a(r)S^kf\|
+\|\mathbf1_{\mathcal E_a}r^{-1}f\|
\right].
}
\tag{8}
$$

To check the allowance, the slow Euclidean gradients give $|\nabla t_B|\le2/r$, hence $\|[S,\vartheta_j]\|\le2^{18}/r$ on its annulus; the same bound applies to the summed exceptional cutoff. Insert this in $\|\vartheta_jf\|_{\mathcal V}$ and $\|\vartheta_jSf\|_{\mathcal V}$ in (6). On the input support, $R_j\ge r/4$, and the extra commutator factor $r^{-1}$ improves the decay. The largest scalar coefficient is less than $2^{37+18+5}=2^{60}$, where the final factor pays the replacement of $R_j$ by $r/4$ and both graph summands. The input/output overlap contributes less than four. Equation (8) leaves a further factor four. The sharp retained $R^{-5/2}$ term is weakened to $r^{-3/2}$ only after using $r\ge1$.

For the reducing spectral projection

$$
E=\mathbf1_{[0,9/4]}(K)
=\mathbf1_{[-3/2,3/2]}(S),
\tag{9}
$$

equations (3), (5) and (8) in particular give the convenient global bounds

$$
\|(D-J\vartheta)E\|\le2^{40}a^{-3/2},
\qquad \|\mathcal R E\|\le2^{68}a^{-1}.
\tag{10}
$$

These bounds require no propagation assertion. They use $\|S^kE\|\le(3/2)^k$, $r\ge2a$ on every reconstruction support, and $r\ge5a/2$ on $\mathcal E_a$.

## Physical spectral cutoff

Use the global physical spectral projection

$$
\mathcal P=\mathbf1_{[0,4]}(H)
=\mathbf1_{[-2,2]}(Q),
\qquad \mathcal J=\mathcal P D E.
\tag{11}
$$

This global projection is distinct from the compact Dirichlet observation. Its purpose is to put the output in the actual Hamiltonian domain: $\mathcal J$ is bounded, $\operatorname{Ran}\mathcal J\subset D(H)$, and $H\mathcal J$ is bounded because $H\mathcal P$ is bounded.

The gap between the input charge spectrum $[-3/2,3/2]$ and the discarded output charge spectrum proves

$$
\boxed{\|(1-\mathcal P)DE\|\le4\|\mathcal R E\|\le2^{70}a^{-1}.}
\tag{12}
$$

For example, on $Q\ge2$ the exact Sylvester identity is

$$
\mathbf1_{[2,\infty)}(Q)DE
=\int_0^\infty e^{-sQ}
\mathbf1_{[2,\infty)}(Q)\mathcal R E e^{sS}E\,ds.
\tag{13}
$$

Its norm is at most $2\|\mathcal R E\|$. The negative output spectrum uses the analogous formula with both exponents reversed. The two output spaces are orthogonal, so their combined norm is below the bound in (12). Endpoints can be assigned to either spectral piece. This argument is an actual separated-spectra identity; it does not require a derivative of the sharp spectral projection.

The crucial Hamiltonian identity is

$$
\boxed{
H\mathcal J-\mathcal J K
=Q\mathcal P\mathcal R E
+\mathcal P\mathcal R S E.
}
\tag{14}
$$

Both terms on the right are bounded, since $\|Q\mathcal P\|\le2$. To prove (14), use $QD-DS=\mathcal R$ in a charge-form pairing and commute $Q$ with its own spectral projection. The two middle terms cancel. The bounded spectral ranges then give the displayed actual operator identity. In particular no unfiltered expression $Q\mathcal R f$ is asserted to exist in $L^2$.

This is a different use of a physical energy cutoff from a moving-box Hamiltonian filter: there is no time-dependent projection, filter differentiation, slow-symbol expansion, or omitted physical boundary term.

## Quantitative comparison criterion

Let $f=Ef$ be a unit outgoing channel coefficient, and assume the literal full-child propagation estimates make

$$
\mathfrak I(f)
:=\int_0^\infty
\bigl(2\|\mathcal R e^{-itK}f\|
+\|\mathcal R e^{-itK}Sf\|\bigr)\,dt
<\infty.
\tag{15}
$$

Equation (14) and the actual-domain Duhamel formula give

$$
\left\|
\lim_{t\to\infty}e^{itH}\mathcal J e^{-itK}f
-\mathcal J f\right\|
\le\mathfrak I(f).
\tag{16}
$$

For the outgoing packet class of [angular tower incidence](binary-angular-tower-incidence.md), this limit is the same physical binary wave operator $Wf$. Indeed $(D-J\vartheta)e^{-itK}f\to0$ by (3) and outgoing escape. Equation (13) proves $(1-\mathcal P)De^{-itK}f\to0$: for each fixed $s$, the same outgoing estimate applies to $e^{sS}Ef$, while the integrable bound $e^{-s/2}\|\mathcal R E\|$ permits dominated convergence. For the specified packet, the identity $e^{sS}=\cosh(s\sqrt K)+S\sinh(s\sqrt K)/\sqrt K$ makes this assertion explicit: on its compact joint child/outer spectral support the two extra multipliers have every needed finite derivative, with constants allowed to depend on fixed $s$. Only their decay as $t\to\infty$ is used here. The negative branch is identical. Finally the cutoff $\vartheta$ tends to one on the captured coefficient. Thus every reconstruction has the same leading static embedding as the accepted wave operator.

Combining (10), (12) and (16) yields the explicit comparison

$$
\boxed{
\|Wf-J\vartheta f\|
\le\mathfrak I(f)+2^{70}a^{-1}+2^{40}a^{-3/2}.
}
\tag{17}
$$

The fixed charge used for $D$ need not preserve an ordinary angular type. The limit in (16) does preserve it, because its common leading embedding $J$ is covariant and the Hamiltonian propagators commute with rotations. A highest-weight input is not projected onto one charge sign or assigned a new angular type during this comparison.

The right side of (17) requires only a propagation bound for the full-child/free-outer coefficient in (8), together with compact initial-source localization. The next sections supply it for one explicit additional angular sector. No unspecified Hamiltonian reconstruction coefficient occurs in (17).

## Explicit child seed and scalar profile

Set

$$
r_0=2^{6016},\qquad a=r_0/16,\qquad
\ell_c=2^{120},\qquad q_*=2^{-20},\qquad
k_0=\sqrt{3/2},\qquad \delta_p=2^{-12}.
\tag{18}
$$

Here $a$ is the exterior assembly radius, whereas $q_*$ is the child charge cutoff. Let $b_9(x)=c_9(1-x^2)^9$ on $[-1,1]$, extended by zero, with $\|b_9\|_{L^2}=1$. Its $C^8$ regularity is sufficient. One has $c_9<2$ and $\|b'_9\|_{L^2}<16$ directly from the beta integrals.

In the physical SU(2) scalar channel, contract the degree-two harmonic tensor with the even Clifford $44$ to obtain a normalized angular singlet $\mathcal Y_0$. Define the free coefficient

$$
h_c(x)=\ell_c^{-1/2}|x|^{-4}
b_9(|x|/\ell_c-3)\mathcal Y_0(\widehat x).
\tag{19}
$$

The physical Weyl condition is even and its norm is one. The nine-dimensional radial half-density potential for orbital degree two is $[2(2+7)+12]/(2|x|^2)=15/|x|^2$, so

$$
q_{T_x}[h_c]
\le\frac{\|b'_9\|^2+30/4}{2\ell_c^2}
<2^8\ell_c^{-2}.
\tag{20}
$$

Apply the accepted compact-fast physical SU(2) isometry $J_2$, and set $b_0=J_2h_c$. The [numerical child charge coefficient](su2-numerical-charge-coefficient.md), equation (4), gives

$$
\|Q_2b_0\|
\le\sqrt{q_{T_x}[h_c]}
+(145\ell_c^{-1}+3\ell_c^{-5/2})
\sqrt{1+q_{T_x}[h_c]}
<2^9\ell_c^{-1}.
\tag{21}
$$

Thus $b_0$ is an actual unit physical singlet, supported in $|B|<4\ell_c+1<2^{123}$, and $q_A[b_0]<2^{-222}$. Smooth core approximation can replace the $C^8$ radial profile without changing any stated loose bound.

Choose the even child cutoff $\chi$ equal to one on $|q|\le q_*/2$ and zero on $|q|\ge q_*$. On the transition use the normalized integral of $s^8(1-s)^8$, with affine transition coordinate $2|q|/q_*-1$. This explicit $C^8$ switch obeys

$$
\|\chi^{(j)}\|_\infty\le2^{100}q_*^{-j},\qquad 0\le j\le8.
\tag{22}
$$

For example its normalization is $17!/(8!)^2<2^{18}$, and differentiating its degree-seventeen polynomial through order eight, including the affine scale, costs less than the displayed allowance. The exact filtered child is

$$
b=\chi(Q_2)b_0/\|\chi(Q_2)b_0\|,
\qquad
\|\chi(Q_2)b_0\|^2\ge1-2^{-180}.
\tag{23}
$$

The cutoff is an even function of the full $Q_2$, hence a function of the complete $A=Q_2^2$. No restriction to child point spectrum occurs.

For the outer radial momentum profile take explicitly

$$
\rho(k)=k^{-4}\delta_p^{-1/2}
b_9((k-k_0)/\delta_p).
\tag{24}
$$

It is normalized in $k^8\,dk$, supported in $[k_0-\delta_p,k_0+\delta_p]\Subset[1,5/4]$, and its first eight derivatives are bounded by $2^{150}$. For this last allowance, the polynomial derivative bound $2\cdot2^9\cdot18^j$ for $b_9^{(j)}$ and the scale $\delta_p^{-j-1/2}$ suffice. The lower-derivative product terms from $k^{-4}$ have an extra factor $\delta_p$ per derivative transferred away from the profile, which pays their finite factorial and binomial factors.

The actual channel packet is

$$
\widehat f(B,k\omega)
=b(B)\rho(k)e^{-ir_0k}Y_{13}(\omega)v_{44}.
\tag{25}
$$

The normalized highest vectors $Y_{13}$ and $v_{44}$ give exactly $\lambda=(15,0,0,0)$ by their highest-weight product. Its unit norm and spectral support are

$$
\|f\|=1,\qquad
\mathbf1_I(K)f=f,
\qquad
I=[3/4-1/128,3/4+1/128].
\tag{26}
$$

Indeed the outer kinetic-energy deviation is less than $2^{-10}$ and the child energy is at most $q_*^2=2^{-40}$. All physical momentum, Clifford and gauge factors are now specified.

## Numerical propagation and compact physical source

The [explicit outgoing packet](binary-explicit-outgoing-packet.md) proves, for $u_j(t)=e^{-itK}S^jf$, $0\le j\le3$,

$$
\begin{aligned}
\int_0^\infty\|w_a u_j(t)\|\,dt
&\le2^{510}r_0^{-1/2},\\
\int_0^\infty
\|\mathbf1_{\mathcal E_a}r^{-1}u_j(t)\|\,dt
&\le2^{515}r_0^{-3}.
\end{aligned}
\tag{27}
$$

Its proof uses exact finite propagation of $e^{isQ_2}$ in physical child position and four explicit integrations by parts. The outer harmonic has a finite half-integer Bessel expansion. Both transitions in $\mathcal E_a$ are included; there is no omitted cone boundary or unevaluated stationary-phase remainder.

Equations (8), (15) and (27) give the generous bound

$$
\mathfrak I(f)\le2^{600}r_0^{-1/2}.
\tag{28}
$$

Choose the invariant compact cutoff $\eta$ of the packet note, supported in $r_0/2<r<2r_0$ and $|B|<\epsilon r/4$, and put $f_c=\eta f/\|\eta f\|$. That note gives

$$
\|f-f_c\|\le2^{602}r_0^{-3},\qquad
q_K[f_c]<7/8.
\tag{29}
$$

The static cutoff $\vartheta$ is one on the support of $f_c$. Define the actual compact physical source $g=Jf_c$. Its norm is one, its ordinary type is still $(15,0,0,0)$, and its support lies in $B_{3r_0}\Subset B_{2^{6019}}$.

The physical form is controlled by the already evaluated unprojected charge lift, not by squaring a norm residual without its graph. Apply equation (10) of the [numerical retained graph](su3-numerical-retained-graph.md) with annular lower radius $r_0/2$. It gives directly

$$
\sqrt{q_H[g]}
\le\sqrt{7/8}+2^{15}r_0^{-1}\sqrt{15/8}<1.
\tag{30}
$$

Finally, (17), (28), (29) and contractivity of $J\vartheta$ prove

$$
\boxed{
\|Wf-g\|
\le2^{600}r_0^{-1/2}
+2^{70}a^{-1}+2^{40}a^{-3/2}
+2^{602}r_0^{-3}
<2^{1200}r_0^{-1/2}
=2^{-1808}<\tfrac1{16}.
}
\tag{31}
$$

Here $J\vartheta f_c=Jf_c$, so the last source comparison uses exactly $\|\vartheta(f-f_c)\|\le\|f-f_c\|$. All constants and the starting radius in (31) are numerical. The previous unevaluated radius $S_{13}$ is not used.

## Unchanged Dirichlet incidence

Keep exactly the complete physical observation and filter

$$
\begin{gathered}
R=2^{6019},\qquad S_{m obs}=R+2^{14},\\
P=e_{B_{S_{m obs}}}\mathbf1_{[0,4]}
(H_{B_{S_{m obs}}}^{\rm phys})r_{B_{S_{m obs}}},
\qquad F(E)=E e^{-(E-3/4)^2}.
\end{gathered}
\tag{32}
$$

The complete observation $P$ is unchanged; it is not the global projection $\mathcal P$ used temporarily in (11). Since $g$ is supported strictly inside $B_R$ and has physical form energy below one, it has the same Dirichlet form value and

$$
\|(1-P)g\|^2<\tfrac14.
\tag{33}
$$

Set $w=Wf$. It is a unit actual absolutely continuous vector of type $(15,0,0,0)$ with energy support in $I$. Equations (31) and (33) give

$$
\operatorname{Re}\langle w,Pg\rangle
\ge\|Pg\|^2-\|w-g\|>\tfrac{11}{16}.
\tag{34}
$$

On $I$, $|F(E)-3/4|<1/32$. The exact physical spectral theorem and (34) therefore prove

$$
\boxed{
\operatorname{Re}\langle w,F(H)Pg\rangle
>\tfrac34\cdot\tfrac{11}{16}-\tfrac1{32}
=\tfrac{31}{64}.
}
\tag{35}
$$

Equivalently, the actual reducing radiation projection onto the constructed channel's type $(15,0,0,0)$ and energy window $I$ has $\|P_{{\rm rad},15}F(H)P\|>31/64$. The projection can be defined by transporting the corresponding reducing channel projection through the isometry $W$; it is not merely projection onto the single wavepacket $w$.

This supplies the fixed-observation incidence missing from [angular tower incidence](binary-angular-tower-incidence.md) for its concrete $L=13$ member. The type is outside the old $(6,6,6,0)$ sector and the finite charge orbit generated solely from it, while lying below the allowed point-state first-row cutoff for every $p\ge2$, as established there.

For an old radiation projection $P_{\rm old}\le\Pi_{(6,6,6,0)}$, the additional reducing range is orthogonal to it. With $P_{\rm new}=P_{\rm old}+P_{{\rm rad},15}$ and $\mathcal T_P(A)=\|(1-A)F(H)P\|_{\rm HS}^2$, orthogonal projection and (35) give the quantitative improvement

$$
\boxed{
\mathcal T_P(P_{\rm old})-\mathcal T_P(P_{\rm new})
=\|P_{{\rm rad},15}F(H)P\|_{\rm HS}^2
>\left(\frac{31}{64}\right)^2.
}
\tag{36}
$$

The finite rank of the unchanged Dirichlet observation makes every Hilbert–Schmidt norm in (36) finite. Testing in the single unit source $g$ is enough for its strict lower bound.

The result does not cover every retained angular label, every child/macro datum, or the complete finite observation multiplicity. It gives no upper bound on the aggregate deficit $\|(1-P_{\rm rad})F(H)P\|_{\rm HS}^2$ and does not reach the exclusion threshold $2^{-18030}$. The positive point-spectrum assertion and the original infinite $T_0$ graph question remain unresolved.
