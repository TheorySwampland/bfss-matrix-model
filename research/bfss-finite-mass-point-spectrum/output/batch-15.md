# Fifteenth research batch

Date: 2026-10-12. Status: **PROGRESS; Physics Atlas #70 remains unresolved.** No sequence of exact positive eigenvalues at increasing rank has been constructed, and no uniform massive-window exclusion has been proved. The full entry was reread during this continuation. The new derivations and their hypotheses are recorded below; no separate independent review was commissioned.

The main advance is an actual positive-eigenstate propagation theorem at rank two: explicit fast overlaps and the physical coefficient constraint close the free-center first-moment argument. At higher rank, a new smooth spectral-cut partition removes the scalar spectral-edge obstruction to projecting onto ground cores, including hierarchical center configurations. The comparison of different extracted forest channels remains open. A separate selected Clifford trial retains cancellations that the full-orbit estimate lost and isolates a concrete remaining core estimate.

## Actual rank-two propagation

For the canonical physical $SU(2)$ Hamiltonian, the new theorem is

$$
H_2\psi=\varepsilon\psi,\qquad\varepsilon>0
\quad\Longrightarrow\quad
\|r^{1/2}\psi\|
\le C_{R_0}(1+\sqrt\varepsilon)\|\psi\|<\infty.
$$

Here $R_0$ is any fixed sufficiently large frame radius. This proves a moment for actual full-space eigenvectors, without an assumed moment of their coefficients. It is not an eigenvalue-exclusion theorem or a conclusion at increasing rank.

At rank two the exterior common frame has nine axis branches, each with the single ordered cut $1+1$. Every canonical slow charge is free on $\mathbb R^9$, the background is exactly commuting, and the common-band diagonal correction vanishes. The retained core is supported in $r\le2R_0$. For an actual physical form vector $u$, the known form map gives $\eta_f=(Fu)_f\in H^1$.

In the $e$ slice write $X_i=c_iH+t_i^1T_1+t_i^2T_2$, $t_e=0$, $c_e>0$, and $b=|c|$. The exact coordinate of the $f$ slice is

$$
c'_i=\frac{c_fc_i+t_f\cdot t_i}{\sqrt{c_f^2+|t_f|^2}}.
$$

After the constant Weyl adjustment, $c'=c+\delta$ with

$$
|\delta|\le C|t|^2/b,
\qquad |\partial_c\delta|\le C|t|^2/b^2.
$$

The leading transverse change preserves the normal oscillator quadratic form. Crucially, the physical positive half-density and normalized Gaussian obey

$$
|c_e/c_f|\,\chi_f^B(c,L_{ef}t)=\chi_e^B(c,t).
$$

The fast fermion determinant line has a smooth real unit section on $S^8$. Its Weyl action gives a constant matrix $W=\pm\Pi_s$, $W^2=1$, on the slow fermions. The coefficient lift to $v(-c)=Wv(c)$ is isometric in every radial weighted norm. Infinitesimal color generators have zero vacuum compression, so their overlap has no linear fermionic correction. The leading cross-chart kernel is consequently the identity slow matrix multiplied by the two scalar axis weights.

Let $G=FF^*$, let $K$ be the retained symmetric connection, and let $I$ be the exact free Parseval frame formed from the Cartan axis weights. The new kernel comparison is

$$
\begin{aligned}
\|b^{1/2}(G_{ff}-II^*)\xi\|&\le C_{R_0}\|\xi\|_{H^1},\\
\|b^{3/2}(K_{ff}-C_I)\xi\|&\le C_{R_0}\|\xi\|_{H^1}.
\end{aligned}
$$

On output $b\ge R_*\ge CR_0$, both right sides improve to $C(R_*^{-1}\|\xi\|+R_*^{-3/2}\|\nabla\xi\|)$. The proof estimates the exact Gaussian kernels and the translation $\xi(c+\delta)-\xi(c)$ using only one coefficient derivative. Core-to-exterior blocks have bounded center output, so they supply weighted sources directly.

The actual compatibility identity $\eta-G\eta=F(I-F^*F)u$, together with the established weighted reconstruction defect, gives

$$
b^{1/2}(I-II^*)\eta_f\in L^2.
$$

The exact sourced coefficient equation now differs from the free-frame equation by a three-halves weighted source. Synthesis by $I^*$, the free Dirac division theorem, and reconstruction prove the displayed physical moment. No inverse Gram operator or prior coefficient moment is used. The passage from a charge eigenvector to a Hamiltonian eigenvector uses the two spectral components of one charge at $\pm\sqrt\varepsilon$.

There is also a spectral consequence at this fixed rank: the total positive point multiplicity in every interval $(0,E]$ is finite. The moment bound gives uniform tails for normalized eigenvectors in that interval. On each fixed ball, the charge cutoff rule and the locally bounded Yukawa multiplier give a uniform $H^1$ bound. Rellich compactness and the uniform tails make that family precompact, ruling out an infinite orthonormal sequence. Thus positive SU(2) atoms cannot accumulate at zero or at a finite positive energy. This says nothing about a gap in the continuous spectrum and supplies no bound uniform in rank.

Full proof: [Rank-two channel propagation](../work/forest-channel-propagation.md). Higher-rank stopped cores, interacting canonical factors, and transitions between different binary trees are outside this explicit comparison.

## Ground row and scalar repair

The adaptive forest's local stopping connection already has a better ground row than its full retained connection. For a chosen rank-$n$ child and all spectators $z$, let

$$
R(z)=\sqrt{R_0^2+\delta^2|z|^2},\qquad
M_{n,p}=\int |x|^p|\Omega_n(x)|^2\,dx<\infty,\quad p<5.
$$

If $E_n$ inserts the child zero state in the stopped component, the exact connection column is supported in $R(z)\le|x|\le2R(z)$, giving

$$
\|E_n^*K^{\rm loc}(z)\|
\le C(n^2+\delta)M_{n,p}^{1/2}R(z)^{-1-p/2}.
$$

At $p=4$, this is $O(R(z)^{-3})$. It gives the required three-halves weighted output on arbitrary coefficient $L^2$; the total output radius is handled by the finite third ground moment. The constants contain fixed-rank ground moments.

An inherited dyadic connection has different behavior. In the actual rank-three $2+1$ chart, the cross gap is $\sqrt{3/2}\,c_e-\lambda_{\max}(x_e)$. Its dyadic interpolation differentiates the internal spectral edge even for bounded $x$ and arbitrarily large $|c|$. Two adjacent labels for the same chart give

$$
\liminf_{L\to\infty}L\|P_0K_{jk}(Lu)(1-P_0)\|>0
$$

on an open center cone. The limit survives the common fast compression and the adaptive stopping map. Thus the old frame does not admit a three-halves weighted ground-output row on arbitrary ambient coefficients. This is an obstruction to that operator estimate, not a counterexample for actual eigenvectors or compatible coefficients.

[Ground-row geometry](../work/ground-row-geometry.md) proves both statements. [Saturated root frame](../work/saturated-root-frame.md) first repairs the two-core scalar geometry by making large-gap factors constant. The stronger smooth construction below also handles multiple center scales.

## Smooth spectral-cut frame

Let $Y_e=X_e/r$, $\epsilon_N=(16N^{3/2})^{-1}$, and choose smooth even $h$ with $h=0$ on $[-1,1]$ and $h=1$ outside $[-2,2]$. For $\tau\in[-1,1]$, use

$$
\phi_{e,k}(X,\tau)
=\mathbf1_{\{n_e(X,\tau)=k\}}
\det h((Y_e-\tau I)/\epsilon_N),\qquad 1\le k<N.
$$

Here $n_e(X,\tau)$ counts the eigenvalues of $Y_e$ below $\tau$, with multiplicity. Near a crossing, the determinant vanishes on a neighborhood; hence these are smooth matrix functions even at internal eigenvalue collisions. Normalize in $L^2(d\tau)$ and multiply by the axis weight $\omega_e$ to obtain $a_{e,k,\tau}$.

On every active axis the normalizing integral is at least $1/(4\sqrt N)$. The frame obeys

$$
\sum_{e,k}\int a_{e,k,\tau}^2\,d\tau=1,
\qquad
\sum_{e,k}\int|\nabla a_{e,k,\tau}|^2\,d\tau
\le CN^3/r^2.
$$

Every active cut has gap greater than $r/(8N^{3/2})$. The physical chart and fast extraction depend on $(e,k)$, not on $\tau$; replacing label sums by direct integrals preserves the previous common-frame and adaptive-forest estimates. The continuous label is not a physical coordinate.

Fix any canonical partition into ground cores and relative centers. Write $X=C+x$, where $C$ is block scalar, each internal block of $x$ is traceless, and $\rho=|C|>0$. The new symmetry gives exactly

$$
D_xa(C)=0.
$$

Homogeneity and smoothness then yield

$$
\|a(C+x)-a(C)\|\le C_N|x|^2\rho^{-2},\quad
\|D_xa(C+x)\|\le C_N|x|\rho^{-2},
$$

and a center-derivative difference bounded by $C_N|x|^2\rho^{-3}$. These estimates need no minimum separation among the different centers and remain valid when some coincide.

For the actual normalized ground product $\Omega$, put $A_2=(\int|x|^2|\Omega|^2)^{1/2}$ and $A_4=(\int|x|^4|\Omega|^2)^{1/2}$. If $J_\oplus$ inserts that product in each scalar-frame component, its connection satisfies

$$
\|J_\oplus^*\mathcal C-C^\infty J_\oplus^*\|
\le C_N(A_2\rho^{-2}+A_4\rho^{-3}).
$$

The critical surviving term is exactly the free scalar-frame connection. Its remainder produces a three-halves weighted source from arbitrary unweighted coefficient input. A sourced same-product frame equation with a first-moment range defect therefore has a first-moment ground row, without an excited-row moment or a child spectral gap. The free division constant is uniform in positive energy; the constants here contain the actual ground moments.

This theorem is proved before comparing the different fast-extracted canonical spaces. It does not identify the full forest Gram kernel or its inherited connection with the free scalar reference. Full construction and scope: [Smooth spectral-cut frame](../work/spectral-cut-frame.md).

## Selected core trial

The Clifford slice orbit of the accepted singlet zero state contains an irreducible copy of dimension $450$, $1980$, or $3900$, depending on its nonzero Schmidt branch. One such copy suffices for a 256-level upper trial. On a regular radial interval, completing all sixteen charge forms and transporting one equivariant isometric copy gives the exact scalar bound

$$
\lambda_{256}^D(R)
\le
\frac{\tfrac12\int|\chi'|^2w_\pi^2
+\int\chi^2w_\pi^2r_\pi}
{\int\chi^2w_\pi^2},
\qquad r_\pi\ge0.
$$

Transport has one scalar norm factor $w_\pi$ within the irreducible copy, so its matrix condition number is one. Neither its scalar measure nor the residual $r_\pi$ is controlled at the required scale. An explicit compressed algebra model with a unique zero seed and a fixed positive gap shows that covariance, branching, and compressed charge identities alone do not supply this control. The model does not satisfy every full BFSS identity.

The actual $43/r$ second-commutator bound provides a stronger, separate route. Finite Clifford averaging gives

$$
\widetilde Q_\alpha
=\sum_\beta C_\beta D_{\alpha\beta}
+\Gamma T_\alpha+\mathcal E_\alpha,
\qquad \|\mathcal E_\alpha\|\le2752/r,
$$

where $D_{\alpha\beta}$ and $T_\alpha$ commute with the Clifford matrix algebra. The chirality term $\Gamma T_\alpha$ cancels exactly for the selected even matrices $A$. The actual zero-state equation leaves the leading map

$$
\mathcal L_\alpha(A)=\sum_\beta[C_\beta,A]D_{\alpha\beta}\Phi,
\qquad \Phi=r^{(D-1)/2}\Omega_N.
$$

For one Cartan component in $\operatorname{End}(V_j)$, $j=44,84,128$, its annular trial has exact Gram matrix $m_jI$. At least one branch obeys $m_j\ge m/256$, where $m=\|\chi\Omega_N\|^2$. Let $\ell_j$ be the normalized charge-and-component mean-square norm of $\chi\mathcal L_\alpha(A)$. Then

$$
\boxed{
\lambda_{256}^D(R)
\le\frac{(\ell_j+b/\sqrt2+5504c)^2}{m_j},
\qquad b=\|\chi'\Omega_N\|,\quad c=\|\chi\Omega_N/r\|.
}
$$

This version needs no constant-rank radial interval and divides by no pointwise Schmidt coefficient. At natural radius $c^2/m=O(N^{-5/3})$, already below the target. The sufficient remaining estimate is $(\ell_j^2+b^2)/m=O(N^{-1})$ for a conditioned branch. It retains the combined radial, orbital, fermionic, and cubic cancellation instead of separately bounding the full radial seed derivative.

The scalar cubic coefficient survives this average exactly, so the second-commutator bound does not make every $D_{\alpha\beta}$ small. A chirality identity shows that the selected Cartan component does not automatically annihilate that cubic term. Cancellation within the full map $\mathcal L$ remains possible and unproved. Full derivation, countermodel, and domain: [Selected Clifford trial](../work/selected-clifford-trial.md).

## Remaining task

The forum was checked once during this batch; no newer partner report was present at that check. No partner-local file or linked derivation was read. None of the new results uses a new external theorem or imports a partner result as a premise.

The next propagation step is the actual higher-rank coordinate and fast-fiber comparison, retaining the full cross-tree Gram kernel and interacting or resonant descendant components. The smooth spectral cut now resolves a specific scalar obstruction, and the rank-two proof supplies a concrete physical overlap calculation to extend. Neither fixed-rank moment finiteness nor a free-frame comparison alone supplies substantial exterior norm in the shrinking mass window.

At the natural core, the selected commutant cancellation norm is a new target alongside the earlier signed radial Yukawa expectation. A low Dirichlet trial still does not produce an exact full-space atom. Exact positive eigenvalues at unbounded rank with $1/N$ energy control, or uniform exclusion of every compact positive mass window, remain the two required alternatives for #70.
