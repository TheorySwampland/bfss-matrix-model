# Binary slow-denominator contraction

## Result

The complete moving response to both direct vacuum-derivative terms is below the target charge scale. With the notation of the [physical square column](binary-square-column.md), put

$$
r_{\mathrm{der}}=-i\sum_hD_hp_hu,
\qquad r_{\mathrm{lap}}=-\frac12Q(\Delta_bJ)u,
\qquad D_h=Q\partial_hJ.
\tag{1}
$$

On the natural compact data,

$$
\|u\|\le C,\qquad \|p_*u\|\le CN^{7/6},\qquad
|U|_{\mathrm{HS}}\le Ld\text{ on the physical cutoff support},
\qquad d\asymp N^{5/6},
\tag{2}
$$

the actual ordered finite Schur row satisfies

$$
\boxed{
\|GW_\chi r_{\mathrm{der}}\|\le CN^{-7/12},
\qquad
\|GW_\chi r_{\mathrm{lap}}\|\le CN^{-5/6}.
}
\tag{3}
$$

The proof of the first estimate controls the full moving numerator, the noncommuting slow denominator, and the genuine off-axis fast energy. It uses the [transport theorem](binary-transport-defect.md) as an input. No small $\widehat su$ premise is needed. The complete child curvature, Yukawa and Gauss action remain in the slow operator, including its action on intermediate nonsinglets.

This is forty-second-batch exploration, pending independent review. [ENTRY.md](../ENTRY.md) was reread in full. A focused helper supplied the slow Clifford commutator and the connected numerator route. The energy-defect commutator and the full vacuum-Laplacian estimate are developed here. The completed metric, quartic, orbit-square and mixed $SM$ estimates are inputs and are not reaudited. The remaining physical nonmetric column is identified at the end; neither a complete charge lift nor the original growing-rank positive point-spectrum assertion is proved.

Retain the exact operators

$$
\begin{gathered}
M=N-1,\quad t=\frac{\sqrt{NM}}d,\quad
\delta=\frac t{\sqrt d},\quad \rho=N^{-1/2},\\
P=JJ^*,\quad Q=1-P,\quad S=QsQ,\quad
\widehat s=J^*sJ,\quad B=E+S,\quad R=B^{-1},\\
C=C_0+C_1=Q\mathcal QP,\quad G_j=C_j^*,\quad G=C^*,
\quad K=\{E,S\},\\
W_\chi=\chi_1R^2-\chi_2RV\chi_1R^2-\chi_2R^2V\chi_1R.
\end{gathered}
\tag{4}
$$

All fields and the inverse use the same completion as in the transport theorem. The physical cutoffs have the already imposed natural child-radius support and lie in the region where the completion equals the physical coefficients. Scalar cutoff order is never changed through $R$.

## Exact center comparison

Let $c$ be the relative center, and let $r(c)$ be the actual cross-center distance. Extend it using the same center saturation already used in $E$, so globally

$$
cd\le r\le Cd,\qquad |\nabla r|\le C.
\tag{5}
$$

The symbol $c$ in the lower bound is an absolute positive constant. The center function agrees with the physical distance on the cutoff support. Define the positive slow operator

$$
\Lambda_r=\widehat s^2+2r.
\tag{6}
$$

This is an exact comparison inside an intertwiner, not a change to the pre-existing $R$. It retains the full slow denominator. In terms of the preceding fixed-reference denominator $\Lambda=\widehat s^2+2d$, the exact relation is

$$
\Lambda_r^{-1}=\Lambda^{-1}
 -\Lambda^{-1}\,2(r-d)\,\Lambda_r^{-1}.
\tag{7}
$$

No commutativity of $r$ with $\widehat s$ is assumed. Positivity gives the actual graph estimates

$$
\|\Lambda_r^{-1}\|\le C/d,
\qquad
\|\widehat s\Lambda_r^{-1}\|
+\|\Lambda_r^{-1}\widehat s\|\le C/\sqrt d.
\tag{8}
$$

The second bound follows from the quadratic form $\Lambda_r\ge\widehat s^2+cd$ and adjunction, rather than from commuting $\widehat s$ with $\Lambda_r$.

All physical sections are neutral under the residual central torus, and $E,S,R,J,D_h$ preserve that neutrality. The exact scalar-center square in the accepted [fast analysis](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), equation `fast:neutral-square`, implies

$$
E(c,0)^2=r(c)\mathscr N
\quad\text{on the central-neutral fast space}.
\tag{9}
$$

Here $\mathscr N$ is total instantaneous boson plus fermion occupation. This follows after retaining the reconstructed slice kinetic term and the central orbital/spin generator; it is not a scalar replacement of the noncommuting fast square.

Let $\Pi_2$ be its central-neutral occupation-two projection and put

$$
T=(E^2-2r)\Pi_2=\Pi_2(E^2-2r)\Pi_2.
\tag{10}
$$

The first vacuum derivative has occupation two and is central-neutral, so $(E^2-2r)D_h=TD_h$. Equation (9) says $T(c,0)=0$ for every center in the chart; center displacement alone is no longer left in this defect.

## Slow Clifford commutator

Write the complete compressed slow charge as

$$
\widehat s=\sum_{i,q}a_{i,q}p_{i,q}
 +V_s(U)+\beta,
\qquad a_{i,q}=\theta_s^q(\Gamma^iv),
\qquad \beta=\sum_h a_h\alpha_h.
\tag{11}
$$

The child potential $V_s$ is the full canonical quadratic BFSS charge multiplier. The real Berry form is $\alpha_h=-iJ^*\partial_hJ$. Both $V_s$ and $\beta$ are linear in slow Clifford generators. For a fixed spin component $\theta_{q\mu}=\theta_{s,\mu}^q$, set

$$
c_{i\mu}=(\Gamma^iv)_\mu,
\qquad w_{q\mu}=\{V_s+\beta,\theta_{q\mu}\}.
\tag{12}
$$

The coefficient $w_{q\mu}$ is a scalar multiplier. The exact Clifford relation gives

$$
\begin{aligned}
\{\widehat s,\theta_{q\mu}\}
 &=\sum_i c_{i\mu}p_{i,q}+w_{q\mu},\\
[\Lambda_r,\theta_{q\mu}]
 &=[\widehat s,\{\widehat s,\theta_{q\mu}\}]\\
 &=i\sum_i c_{i\mu}\partial_{i,q}(V_s+\beta)
   -i\sum_k a_k\partial_k w_{q\mu}.
\end{aligned}
\tag{13}
$$

Thus the commutator is Clifford-linear multiplication and contains no slow derivative on its input. This identity is on the whole slow Clifford Hilbert space. No slow square is replaced by a singlet Hamiltonian.

For each fixed $\mu$, the BFSS part $Z_{q\mu}^{\mathrm{BFSS}}$ of (13) obeys the Hilbert-valued row bound

$$
\left\|\sum_{q\text{ child}}Z_{q\mu}^{\mathrm{BFSS}}g_q\right\|
\le C\sqrt N\,|U|_{\mathrm{HS}}
      \left(\sum_{q\text{ child}}\|g_q\|^2\right)^{1/2}.
\tag{14}
$$

Its center entry is zero. To see (14), differentiate the quadratic commutator potential in (11). Each real Clifford coefficient is a fixed spin contraction of the matrix entries of $\operatorname{ad}(U_i)$, with only a fixed number of spatial slots. The adjoint Casimir gives

$$
\sum_{q,k,\nu}|z_{q\mu;k\nu}(U)|^2
\le CN|U|_{\mathrm{HS}}^2.
\tag{15}
$$

For a real Clifford linear form its squared operator norm is one half the squared Euclidean coefficient norm. Splitting complex coefficients into real and imaginary parts changes only an absolute factor. Cauchy–Schwarz in the input index $q$ proves (14) for arbitrary slow-Hilbert-valued columns. This use of the derivative of $V_s$ retains its Yukawa/Gauss content through (13).

The Berry part of (13) depends only on its curvature:

$$
Z_{q\mu}^{\mathrm{Berry}}
=i\sum_{i,k}c_{i\mu}a_k\mathcal F_{(i,q),k},
\qquad \mathcal F=d\alpha.
\tag{16}
$$

The global moving-vacuum Gram implies

$$
|\mathcal F_{hk}|\le C\|D_h\|\|D_k\|,
\qquad \|D_h\|^2\le C\omega_h/d^2.
\tag{17}
$$

Since $\sum_h\omega_h=O(N^2)$ and $\sum_h\omega_h^2=O(N^2)$ for the singleton, (17) gives the sufficient weighted row bound

$$
\left\|\sum_q\omega_q Z_{q\mu}^{\mathrm{Berry}}g_q\right\|
\le C\frac{N^2}{d^2}
      \left(\sum_q\omega_q\|g_q\|^2\right)^{1/2}.
\tag{18}
$$

This coarse curvature bound is already more than adequate below; a Taylor cancellation of the curvature is unnecessary here.

## Nonlocal moment and denominator

Let $x=(x_j)$ be the trace-orthonormal child coordinates, so $|x|=|U|_{\mathrm{HS}}$ and their number is $O(N^2)$. For $f$ supported in $|U|_{\mathrm{HS}}\le R_U$, the actual inverse obeys

$$
\boxed{
\bigl\||U|_{\mathrm{HS}}\Lambda_r^{-1}f\bigr\|
\le C\left(\frac{R_U}{d}+\frac N{d^{3/2}}\right)\|f\|.
}
\tag{19}
$$

Indeed $[\widehat s,x_j]=-ia_j$ is constant bounded Clifford multiplication and $[r,x_j]=0$. The resolvent commutator is exactly

$$
[x_j,\Lambda_r^{-1}]
=\Lambda_r^{-1}
 \bigl(\widehat s[\widehat s,x_j]
       +[\widehat s,x_j]\widehat s\bigr)
 \Lambda_r^{-1}.
\tag{20}
$$

Each term has norm $Cd^{-3/2}$ by (8). Summing the coordinate column costs $O(N)$, and moving $x_j$ to the source gives (19). Bounded coordinate cutoffs and the closed positive form justify the identity before removing those cutoffs. The result also holds for arrays of $f$ with any fixed scalar weights, by applying the same operator estimate to each entry. In particular it applies to the compact derivative array $(p_hu)_h$. The unsaturated child coordinate in $V_s$ is the one bounded in (19); the slow charge was never saturated.

For fixed $i,\mu$, keep every factor in

$$
\sum_q\omega_q\theta_{q\mu}\Lambda_r^{-1}p_{i,q}u
=\Lambda_r^{-1}\sum_q\omega_q\theta_{q\mu}p_{i,q}u
 +\Lambda_r^{-1}\sum_q\omega_q
   [\Lambda_r,\theta_{q\mu}]\Lambda_r^{-1}p_{i,q}u.
\tag{21}
$$

The first term has norm at most $C\sqrt N d^{-1}\|p_*u\|$: now the kinetic Clifford relation is used only on the adjacent constant-coefficient sum, where the momenta commute, and $\omega_q^2\le N\omega_q$. The BFSS part of the second term is bounded by (14) and (19), with $R_U=Ld$. Its Berry part uses (18). Therefore

$$
\boxed{
\left\|d^{-2}\sum_q\omega_q\theta_{q\mu}
                 \Lambda_r^{-1}p_{i,q}u\right\|
\le C\left[
 \frac{\sqrt N}{d^3}\left(1+\frac N{d^{3/2}}\right)
 +\frac{N^2}{d^6}\right]\|p_*u\|.
}
\tag{22}
$$

At natural separation $N/d^{3/2}=O(N^{-1/4})$. Thus (22) is $O(N^{-5/6})$ on (2). It applies to every slow spin component, not only the nine selected kinetic spinors. This will allow bounded center-dependent spin/spatial matrices in the numerator.

## Moving numerator

The even charge column $C_0$ is a multiplier of occupation two, linear in slow Clifford generators. Its pair coefficients are convergent analytic sums of one-color-insertion words of size

$$
d^{-1}A T_qB\otimes\theta_{q\mu}.
\tag{23}
$$

The three origins are the moving connection, the quadratic bosonic charge multiplier, and the centered orbit-spin multiplier. Their scalar vacuum parts vanish after $Q$; the orbit-density cancellation is already included. Fixed spin and spatial matrices and the finite list of indices $\mu$ are implicit. The pair coefficient of $D_h$ has the same one-insertion structure, without a slow Clifford generator.

Consequently the coefficient

$$
F_h(b)=G_0(b)D_h(b)
\tag{24}
$$

is a connected single trace with two color insertions, linear in slow Clifford variables. A pair-to-pair vacuum contraction is a single trace; normal ordering has already removed the disconnected product of vacuum traces. At scalar children, color invariance and the exact singleton trace Gram give

$$
F_{i,q}(c,0)
=d^{-2}\omega_q\sum_{\mu=1}^{16}f_{i\mu}(c)\theta_{q\mu},
\qquad |f_{i\mu}(c)|\le C.
\tag{25}
$$

The coefficients may be complex. The fixed finite spin/spatial dependence includes the slice metric and center angle; no axial restriction on the center is made.

The full moving difference has the Hilbert-column bound

$$
\boxed{
\left\|\sum_h\bigl(F_h(c,U)-F_h(c,0)\bigr)g_h\right\|
\le C\frac{\sqrt N\,|U|_{\mathrm{HS}}}{d^3}
       \|g\|_{\ell^2_*}.
}
\tag{26}
$$

To verify the rank power, expand the connected trace around $U=0$, retaining the center as a parameter. Every remainder word contains two differentiated color insertions and at least one internal matrix $U_j/d$. Normalize the input insertion $T_h$ by $\sqrt{\omega_h}$; these form, up to fixed realification and spin factors, a Hilbert–Schmidt orthonormal basis. The scalar superoperator $X\mapsto AXB$ has Hilbert–Schmidt norm $\|A\|_{\mathrm{HS}}\|B\|_{\mathrm{HS}}$. For a trace word with one $U$ insertion, cyclicity places that insertion on one of its two factors, whose Hilbert–Schmidt norm is $C|U|_{\mathrm{HS}}$; the other factor has norm $C\sqrt M$. The resulting coefficient tensor has Euclidean norm at most $C\sqrt M|U|_{\mathrm{HS}}$. The normalized output-center color requires the trace functional separately; its contribution is at most $C|U|_{\mathrm{HS}}$ and is smaller. The output child colors use the ordinary orthonormal trace basis.

All higher internal factors are bounded in operator norm by the fixed tube radius times $d$, and their scalar majorant is summable on the smaller tube. Including the factor $d^{-3}$ proves the same coefficient-tensor bound for the full remainder. Finally each row entry is a slow Clifford linear form. Its operator norm is bounded by its Euclidean coefficient norm, after real/imaginary splitting. Cauchy–Schwarz in the normalized input index gives (26) on arbitrary Hilbert-valued arrays. No scalar-covector estimate is substituted for this row bound.

The physical cutoff in $G_0\chi_1D_h$ is a multiplier and commutes with both coefficients. Apply (22) to (25), keeping the bounded $f_{i\mu}(c)$ on the left of the resolvent; they need not commute through it. Apply (26) on $\operatorname{supp}\chi_1$, where $|U|_{\mathrm{HS}}\le Ld$, followed by (8). This proves

$$
\boxed{
\left\|G_0\chi_1\sum_hD_h\Lambda_r^{-1}p_hu\right\|
\le C\left(\frac{\sqrt N}{d^3}
           +\frac{N^2}{d^6}\right)\|p_*u\|
=O(N^{-5/6}).
}
\tag{27}
$$

The harmless $1+N/d^{3/2}$ from (22) is absorbed into $C$. The first term in the moving intertwiner is therefore controlled with its actual nonlocal denominator.

## Genuine energy defect

The remaining fast defect $T$ in (10) has an additional connected estimate after the retained row:

$$
\boxed{
\|T C_0\|\le C\frac{\sqrt N\,|\widetilde U|_{\mathrm{HS}}}{d},
\qquad \|G_0\chi_1T\|\le C\sqrt N.
}
\tag{28}
$$

Here $\widetilde U$ is the same saturated internal tuple used in $E$; it equals $U$ on the physical cutoff support. To derive the first bound, use the instantaneous Fock frame, chosen equivariantly under the central torus. The exact fast square is number-preserving quadratic. At scalar children its one-particle matrices give $r\mathscr N$ plus a multiple of the central generator, the latter vanishing on the neutral space. Subtract those scalar-center one-particle matrices. Their remaining boson and fermion matrices $A_B,A_F$ satisfy

$$
\|A_B\|_{\mathrm{HS}}+\|A_F\|_{\mathrm{HS}}
\le C|\widetilde U|_{\mathrm{HS}}.
\tag{29}
$$

This is the analytic one-internal-insertion estimate, with the energy factor $d$ restored. On the neutral occupation-two space, $T$ is exactly their second quantization. Acting on a pair coefficient $F$ replaces it by $A_\sigma F+F A_\sigma^{\mathsf T}$, with the corresponding two-species blocks if needed.

Insert the one-color form (23). The two restricted Casimir orientations imply

$$
\sum_q\|A_\sigma A T_qB\|_{\mathrm{HS}}^2
 +\sum_q\|A T_qB A_\sigma^{\mathsf T}\|_{\mathrm{HS}}^2
\le CN\|A_\sigma\|_{\mathrm{HS}}^2
\tag{30}
$$

for bounded undifferentiated factors, with their summable majorants implicit. The slow coefficient remains Clifford-linear. Its real/imaginary Clifford estimate, followed by the bounded pair-tensor-to-vacuum map, proves the first part of (28). This argument uses the scalar coefficient Casimir in (30), not a generally false identification of an operator-valued Hilbert–Schmidt norm with its one-particle operator norm. Adjointness and $|U|_{\mathrm{HS}}\le Ld$ prove the second part of (28).

To bring $T$ next to that row, commute it through the actual $R^2$ exactly. Since $[E^2,T]=0$, write

$$
\begin{gathered}
A_T=[S,T],\qquad C_T=[K,T],\\
[B^2,T]=SA_T+A_TS+C_T,\\
R^2T=TR^2-R^2(SA_T+A_TS+C_T)R^2.
\end{gathered}
\tag{31}
$$

There is no change of inverse. The completed finite-occupation bounds give

$$
\|T\|\le Cd,\qquad
\|A_T\|_{X_k\to X_k}\le C_k td,\qquad
\|C_T\|_{X_k\to X_k}\le C_k t d^{3/2}.
\tag{32}
$$

These are bounded finite-band multipliers. For the middle estimate retain the exact terms

$$
[S,T]=(KE-EK)\Pi_2-2[S,r]\Pi_2
        +(E^2-2r)[S,\Pi_2].
\tag{33}
$$

Here $[S,E^2]=KE-EK$, $[S,\Pi_2]=O(t)$ is the established moving finite-band commutator, and $[S,r]$ is bounded Clifford multiplication by the actual center gradient. On the finite occupation blocks in (33), $E=O(\sqrt d)$ and $K=O(t\sqrt d)$. This proves (32), including the derivative of the variable center energy. The last estimate follows by composing the finite-band bounds for $K$ and $T$.

For $g_h=\Lambda_r^{-1}p_hu$, the vacuum Gram and (8) give

$$
\left\|\sum_hD_hg_h\right\|_{X_k}
\le Cd^{-2}\|p_*u\|.
\tag{34}
$$

The main term in (31), using (28), is bounded by $C\sqrt N d^{-3}\|p_*u\|$. Each commutator term has bound $Ct^2d^{-5/2}\|p_*u\|$. For example use the actual graph maps

$$
\|G_0\chi_1R^2S\|\le C\delta,
\quad \|G_0\chi_1R^2\|\le Ct/d,
\quad \|SR^2\|\le C/\sqrt d,
\quad \|R^2\|\le C/d.
\tag{35}
$$

Together (31)–(35) prove

$$
\boxed{
\left\|G_0\chi_1R^2T
              \sum_hD_h\Lambda_r^{-1}p_hu\right\|
\le C\left(\frac{\sqrt N}{d^3}
           +\frac{t^2}{d^{5/2}}\right)\|p_*u\|.
}
\tag{36}
$$

The common-core identity (31) extends by these graph bounds. It does not require a second derivative of $u$ or independent membership of $SA_TR^2\sum_hD_hg_h$ in $L^2$: the displayed bounded compositions provide the form extension. Every cutoff remains to the left of its original inverse factors.

## Complete first-derivative response

The transport identity with the variable comparison is exactly

$$
\begin{aligned}
B^2D_h
 &=D_h\Lambda_r+TD_h
   +S\mathcal L_h+\mathcal L_h\widehat s+KD_h,\\
R^2D_h
 &=D_h\Lambda_r^{-1}
   -R^2(TD_h+S\mathcal L_h
             +\mathcal L_h\widehat s+KD_h)\Lambda_r^{-1}.
\end{aligned}
\tag{37}
$$

No derivative of $r$ is omitted here: $2r$ is added as multiplication on the right of $D_h$, which commutes with it. Its derivative is retained in (33) when $S$ actually reaches $T$.

The proved transport row, $\|\sum_h\mathcal L_hg_h\|_{X_k}\le C_k(t/d)\|g\|_{\ell^2_*}$, and (8), (35) give the same $Ct^2d^{-5/2}\|p_*u\|$ allowance for the last three terms of (37) as in the previous batch. No commutation of $\widehat s$ with $\Lambda_r^{-1}$ is needed for $\mathcal L_h\widehat s\Lambda_r^{-1}$. Combining (27) and (36) therefore yields

$$
\|G_0\chi_1R^2r_{\mathrm{der}}\|
\le C\left(\frac{\sqrt N}{d^3}
           +\frac{t^2}{d^{5/2}}
           +\frac{N^2}{d^6}\right)\|p_*u\|.
\tag{38}
$$

For completeness the fast-odd retained row also contributes below target. With $R'=(-E+S)^{-1}$, the accepted exact parity identity is

$$
M_-:=\frac12(R^2-R'^2)=-R^2KR'^2.
\tag{39}
$$

Since $r_{\mathrm{der}}$ is fast-even, $G_1\chi_1R^2r_{\mathrm{der}}=G_1\chi_1M_-r_{\mathrm{der}}$. The bound $\|G_1\chi_1R\|\le C\rho$, the weighted $K$ estimate, and the first vacuum Gram give

$$
\|G_1\chi_1R^2r_{\mathrm{der}}\|
\le C\frac{\rho t}{d^2}\|p_*u\|
=O(N^{-5/6}).
\tag{40}
$$

The two ordered Schur corrections were already bounded in the [connected response calculation](binary-connected-response.md#correction-to-the-derivative-response) by

$$
\|GW_{\mathrm{corr}}r_{\mathrm{der}}\|
\le C\frac{t^2}{d^{5/2}}\|p_*u\|.
\tag{41}
$$

Equations (38)–(41) prove the first part of (3) for the complete $GW_\chi$, rather than only its leading row.

## Full vacuum Laplacian

Let

$$
H_{kh}=Q\partial_kD_h-D_h\mathcal A_k,
\qquad \mathcal A_k=J^*\partial_kJ=i\alpha_k.
\tag{42}
$$

The exact phase decomposition is

$$
Q\Delta_bJ=\sum_hH_{hh}+2\sum_hD_h\mathcal A_h.
\tag{43}
$$

The [covariant Hessian construction](binary-transport-defect.md#covariant-hessian) gives only occupation two and four in $H_{kh}$. Sum its two-excitation coefficient over $k=h$. Each analytic word has the color pattern $\sum_qAT_qBT_qC$ or its transposed/conjugate version. Both Casimir orientations and operator Cauchy–Schwarz give an operator-matrix bound $CN/d^2$ after summing the scalar majorant. The one-particle dimension is $O(M)$, so its scalar pair coefficient has Hilbert–Schmidt norm $CN\sqrt M/d^2$. Hence

$$
\left\|\Pi_2\sum_hH_{hh}\right\|\le CN\sqrt M/d^2.
\tag{44}
$$

For the four-excitation sector, write $v_h=B_h^+J$ as its pair tensor. Its unsymmetrized coefficient is $\sum_hv_h\otimes v_h$. The scalar Gram matrix $\mathsf G_{hk}=\langle v_h,v_k\rangle$ obeys $0\le\mathsf G\le Cd^{-2}\operatorname{diag}(\omega_h)$ by the accepted full moving Gram. Therefore

$$
\left\|\sum_hv_h\otimes v_h\right\|^2
\le\sum_{h,k}|\mathsf G_{hk}|^2
\le Cd^{-4}\sum_h\omega_h^2
\le CN^2/d^4.
\tag{45}
$$

The fixed-degree symmetrization/antisymmetrization map into four-particle Fock space has absolute norm. Thus the four-excitation column is $CN/d^2$, smaller than (44). This is a scalar Hessian trace calculation; it does not contract a slow Clifford generator or impose a selected charge equation.

Use the equivariant radial phase of the actual compression theorem. On the natural physical support its established coefficient estimate is

$$
\|\alpha\|_{\ell^2}\le C|U|_{\mathrm{HS}}^2/d^3\le C/d.
\tag{46}
$$

The last term of (43), by the vacuum Gram, has norm at most $Cd^{-1}\|\alpha\|_{\ell^2_*}\le C\sqrt N/d^2$. Equations (43)–(46) give the full coefficient estimate, including its Berry terms,

$$
\boxed{
\|Q\Delta_bJ\|_{X_k}
\le C_k\frac{N\sqrt M}{d^2}
\quad\text{on the physical support}.
}
\tag{47}
$$

The complete even response row has norm $Ct/d$ on such fixed-degree compact multipliers. Consequently

$$
\|GW_\chi r_{\mathrm{lap}}\|
\le C\frac td\frac{N\sqrt M}{d^2}\|u\|
=C\frac{NM\sqrt N}{d^4}\|u\|
=O(N^{-5/6}),
\tag{48}
$$

which proves the second part of (3). The two finite Schur corrections are included through that full-row bound.

## Remaining physical column

Together with the preceding completed metric, quartic, orbit-square and mixed $SM$ bounds, (3) removes both direct vacuum-derivative terms from the actual nonmetric target. The remaining physical pieces of the exact column are

$$
Q\left[(\mathcal F_b\Omega)u
 +\frac12\sum_A\{L_A,M_A\}(\Omega u)
 +V_c\Omega u\right],
\qquad
\left(Y_z+\sum_AS_AL_A\right)\Omega u.
\tag{49}
$$

Every operator in the anticommutator still acts on all coefficients to its right. The odd source in (49) retains both of its finite Schur corrections. No estimate for their combined $GW_\chi$ response is asserted here, and the selected moving vacuum is not substituted for the physical quadratic vacuum on a noncommuting child background. These geometric and interaction terms remain the obstruction to a complete retained-charge lift by this construction. The separate compact-child probability requirement and the exact positive spectral-atom question are also unchanged.

The subsequent [interaction-response theorem](binary-interaction-response.md) bounds the even geometric and ordered orbit columns in (49) by $O(N^{-7/12})$ under its explicit compact kinetic/curvature assumptions. The entire odd response, including both ordered Schur corrections, has the same bound with the additional initial premise $\|\widehat su\|\le CN^{1/6}$. Availability of a suitable normalized compact child state, a common sixteen-charge correction and exact atom retention remain unproved; that extra charge premise is not a conclusion of the derivative theorem above.
