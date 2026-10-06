# Imbalance-adapted live freezing

This is a new root derivation from the completed ordered-live-reference-heat proof. The earlier completed proof and the current broad-curvature source remain frozen. The point is to improve the actual freezing allowance for unbalanced splits before any tree summation. All notation and physical normalization are those of the completed source. An independent check is requested before promotion.

## Two independent Young parameters

Let N=p+q, p>=q>=1, h=pq, and z=N/sqrt(h)>=2. On the actual spectral box and cap put

\[
\delta_0=2L/r^{3/2},\qquad
\tau=z\delta_0,\qquad \varepsilon=\delta_0/z,
\qquad \kappa=1-\tau,\qquad 0<\tau<1.
\tag{1}
\]

Then 0<epsilon<1. The exact live angular coefficient has square at most delta_0². Apply angular Young with loss tau, and coherent curvature with its independent parameter epsilon. Angular and bare child kinetic have the same physical normalization, so

\[
q_{\rm ang}\ge\kappa q_{{\rm ang},0}
-\frac{\kappa\delta_0^2}{\tau}T_B
=\kappa q_{{\rm ang},0}-\kappa\varepsilon T_B.
\tag{2}
\]

The child expression repairs exactly as

\[
(1-\varepsilon)H_{\rm ch}-\kappa\varepsilon T_B
=c_0H_{\rm ch}+\kappa\varepsilon(V_{\rm int}+F_s),
\qquad c_0=1-(1+\kappa)\varepsilon\ge1-2\varepsilon>0.
\tag{3}
\]

The same full-Fock bound is F_s>=-B_s, where B_s=4(p²+q²−2)(a+16b)r. The full fast rearrangement now gives kappa N_b^ell and subtracts tau E_B, with E_B<=8h k sqrt(g) r. It discards only tau T_Y and tau V_lin, both nonnegative. Thus the actual compact-core and Dirichlet-closure inequality is

\[
\widetilde H_{N,m}\ge c_0H_{\rm ch}
+\kappa\mathcal N_b^\ell+(1-\eta)F_{\rm ex}
+M_m(B)+M_m(Y)-\Delta_{\rm curl}-R_{\rm imb},
\tag{4}
\]
\[
R_{\rm imb}=
4\kappa\varepsilon(p^2+q^2-2)(a+16b)r
+8\tau h k\sqrt g\,r
+\frac{1-\varepsilon}{\varepsilon}\frac{7NqL^4}{4r^2}
+\frac{16NqL^2}{\eta r^2}.
\tag{5}
\]

The mass coefficients remain one. No charge, fast state, or residual projection is discarded. The same nonnegative-form closure proof applies because c_0,kappa,1−eta are positive. Since Nq<=2h and p²+q²−2<=N²,

\[
\boxed{
R_{\rm imb}\le
C_0(a,b,L)\frac{N\sqrt h}{\sqrt r}
+\frac{32hL^2}{\eta r^2},\qquad
C_0=8L(a+16b)+16Lk\sqrt g+\frac74L^3.
}
\tag{6}
\]

The new leading rank factor is N sqrt(pq), rather than N². The result costs a stronger imbalance-dependent requirement on r, through tau<1; this tradeoff must stay explicit.

## Complete dressing

Use any established rank-independent bosonic connection constant beta_sq on the actual domain: either the small-transverse theorem, or the separately reviewed broad-curvature theorem once finished. The full fermion constant is C_F=622080. With theta_F,theta_B in (0,1), sequential dressing of (4) gives

\[
c=c_0\theta_F\theta_B,\qquad
\gamma_B=\frac\kappa{\sqrt g}
-\frac{c_0\theta_F\theta_B\beta_{\rm sq}}
{(1-\theta_B)r^3},\qquad \gamma_F=1-\eta,
\tag{7}
\]
\[
R_{\rm dressed}=R_{\rm imb}+\Delta_{\rm curl}^{\rm sup}
+\left[\frac{c_0\theta_F C_F}{1-\theta_F}
+\frac{8c_0\theta_F\theta_BC_{\rm sq}}{1-\theta_B}\right]
\frac h{r^2}.
\tag{8}
\]

Whenever gamma_B>0, the exact support, physical closure, residual multiplicity trace, child mass surplus, and center frequency of the completed local heat theorem remain unchanged with these coefficients. This is a substitution after the new actual freezing comparison, not an inference from its principal symbol.

## Inherited ambient coefficient

At total block rank n and ambient coefficient K>=n set gamma=(n/K)^(1/3), use X=gamma Z, and retain physical gap r and cap rho(Y)<=L gamma^(3/2)/sqrt(r). The canonical comparison uses r_Z=r/gamma. Equations (1)–(8) therefore transform with

\[
\delta_0=\frac{2L\gamma^{3/2}}{r^{3/2}},\quad
z=\frac n{\sqrt h},\quad
\tau=z\delta_0,\quad\varepsilon=\delta_0/z,
\quad c_0=1-(1+\kappa)\varepsilon.
\tag{9}
\]

The leading and quartic/mixed allowances in (6) become

\[
\boxed{
R_{\rm imb}^{(K)}\le
C_0\frac{\gamma^{3/2}n\sqrt h}{\sqrt r}
+\frac{32\gamma^3hL^2}{\eta r^2}.
}
\tag{10}
\]

The bosonic subtraction in (7) acquires gamma³/r³, and the two dressing scalar terms in (8) acquire gamma³h/r². For an actual physical curvature-column size c_curv, the defect is c_curv h/r; the broad-curvature value condition r²>=2C_1 c_curv is invariant under the ambient dilation. The fast gaps remain physical r times their coefficients. Child inverse temperature remains beta c at original mass, and the center frequency remains m sqrt(c).

## A summable gap scale

For a binary rank tree in ambient rank N, let gamma_v=(n_v/N)^(1/3), h_v=p_vq_v, z_v=n_v/sqrt(h_v), and take

\[
r_v\ge R\max\{1,\gamma_v^3z_v^2\},\qquad R>0.
\tag{11}
\]

Writing w=gamma_v^(3/2)z_v gives r_v>=R max(1,w²). Hence

\[
\tau_v\le\frac{2L}{R^{3/2}},\qquad
\frac{\gamma_v^{3/2}n_v\sqrt{h_v}}{\sqrt{r_v}}
\le\frac{h_v}{\sqrt R},\qquad
\frac{\gamma_v^3h_v}{r_v^2}\le\frac{h_v}{R^2}.
\tag{12}
\]

Using sum_v h_v<=N²/2, the entire undressed scalar freezing cost, for fixed eta, is at most

\[
\sum_v R_{{\rm imb},v}^{(N)}
\le\left(\frac{C_0}{2\sqrt R}
+\frac{16L^2}{\eta R^2}\right)N^2.
\tag{13}
\]

At the minimum gaps in (11), r_v/n_v<=2R: indeed n_v²/(Nh_v)<=2n_v/(Nq_v)<=2. Thus the previously conditional physical cutoff budget proportional to sum_v r_v/n_v would remain O(RN) at these gaps. No cutoff construction is asserted.

This last section budgets only the new freezing allowance and its fast coefficient. A full recursively near-unit child coefficient still needs a summable choice of all epsilon and dressing losses along every path. Curvature cost, chart labels, descendant support, complete charged terminal envelopes, and actual coverage remain separate. The existing fixed-gap cover obstruction is not removed by these algebraic estimates. No thermal limit follows here.


## Complete algebraic tree budget

A stronger gap choice also supplies the missing pathwise child-coefficient budget. This extends the preceding algebraic result; every physical covering condition remains a hypothesis. Fix uniform a,b,L, a valid rank-independent beta_sq and C_sq, a physical curvature-column bound c_curv<=C_curv at every node, and eta=1/2. In the broad-curvature version require R²>=2C_1 C_curv. Let 0<d_0<=1/8, write l_v=max(p_v,q_v), and set

    x_v=gamma_v z_v²,
    r_v >= R max(1,x_v),
    d_v=d_0(gamma_v−(l_v/N)^(1/3)),
    theta_F,v=theta_B,v=1−d_v.

Impose R^(3/2)>=48L and R³>=12 beta_sq sqrt(g)/d_0. Concavity gives d_v>=d_0 gamma_v q_v/(3n_v) and makes sum_path d_v<=d_0. Since n_v/q_v<=z_v², the actual angular loss satisfies

    epsilon_v <= (2L/R^(3/2)) gamma_v/z_v²
              <= (6L/R^(3/2))(gamma_v−(l_v/N)^(1/3)),
    tau_v <= 2L/R^(3/2).

The first inequality follows from sqrt(x)/max(1,x^(3/2))<=1. Therefore sum_path epsilon_v<=6L/R^(3/2). For c_v=c_0,v(1−d_v)², use 1−c_v<=2epsilon_v+2d_v. Every inherited inverse temperature then obeys

    b_* beta <= beta_v <= beta,
    b_*=1−12L/R^(3/2)−2d_0 >=1/2.

In particular each local c_v>=b_*. For the bosonic subtraction, the exact ambient coefficient is bounded by

    beta_sq gamma_v³/(d_v r_v³)
      <= (3 beta_sq/(d_0 R³)) gamma_v x_v/max(1,x_v³)
      <= 1/(4sqrt(g)).

Since kappa_v>=1/2, this leaves gamma_B,v>=1/(4sqrt(g)); gamma_F=1/2. Every child coefficient and all reference gaps are thus positive without a depth restriction.

The stronger gaps dominate (11), so (13) still bounds the freezing cost. Both dressing scalar allowances together obey

    (C_F+8C_sq) gamma_v³ h_v/(d_v r_v²)
      <= [3(C_F+8C_sq)/(d_0 R²)] h_v,

using gamma_v x_v/max(1,x_v²)<=1. The physical curvature cost is at most C_curv h_v/R. Hence the entire local scalar allowance sums to at most A_R N², where

    A_R=C_0/(2sqrt(R))+32L²/R²+C_curv/(2R)
        +3(C_F+8C_sq)/(2d_0 R²).

This tends to zero with R at fixed parameters. At the minimum gaps, r_v/n_v<=2R still follows from z_v²<=2n_v/q_v and gamma_v<=1. Consequently the same conditional full physical cutoff bound proportional to sum_v r_v/n_v costs O(RN), not O(N²).

Let every terminal child domain have the fixed operator cap M_term of the completed charged-cluster-tree-budget source, and use its unconditional inherited-ambient terminal envelope. Put

    F_R(beta)=log[(1+exp(−b_* beta R/2))
                     /(1−exp(−b_* beta R/(4sqrt(g))))],
    C_center(beta,m)=256/(1−exp(−b_*^(3/2) beta m))^9,
    C_leaf=8log(2)+18 beta M_term+9M_term²/(b_* beta).

The complete conditional recursive product for any binary rank tree then obeys

    W_tree <= exp{[beta A_R+8F_R(beta)+C_leaf]N²}
              * C_center(beta,m)^(N−1).

This uses only sum_v h_v<=N²/2, at most N−1 centers, the temperature interval above, and the already proved terminal envelope. Both occupation weights and the actual external representation normalization remain those of the local theorem. The reference center has frequency m sqrt(c_v), so the b_*^(3/2) argument is a conservative bound including both inverse temperature and frequency.

The product becomes a bound on the original heat trace only after an actual invariant cover/localization supplies the local domains, compatible retained child products, all complements, label counts and summed physical gradients. The new ordered chart does not require a near-central child amplitude hypothesis at each split, but its axial spectral box, bounded transverse ratio, physical cross cap, curvature bound, and positive gap remain actual restrictions. The fixed-gap directional-cover obstruction still applies to a naive exhaustive recursion. This result improves the available local/tree interface rather than asserting the missing global cover.
