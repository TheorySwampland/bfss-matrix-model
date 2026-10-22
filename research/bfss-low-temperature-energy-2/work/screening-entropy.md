# Screening entropy and the charged slow trace

The fast Fock space has the desired rank-uniform entropy scale: if its mean excitation number is \(N^2\eta\), its entropy is at most \(N^2\Phi_c(\eta)\), where \(\Phi_c(\eta)\sim\eta\log(2ec/\eta)\) at small density. This count includes representation labels, representation dimensions and their multiplicities. It avoids a \(q\log N\) loss.

That fact alone does not bound the energy needed to screen a slow gauge charge. The independent slow multiplicity can carry extensive entropy even when the screening number is a vanishing fraction of \(N^2\). A precise charged-sector trace comparison does suffice; combined with the Fock count and trace convexity, it gives a decaying bound on the **total** fast energy, including its charged-sector floor.

The [entry](../ENTRY.md) was read in full. The starting point is the retained charge floor in [thermal reset](fast-thermal-reset.md), together with the minimum screening degree in the earlier unit's [charge control](../../bfss-low-temperature-energy/work/cluster-charge-control.md). These are auxiliary theorems and obstructions, not a proof of that trace comparison for BFSS.

## Carrier count

Let \(\mathcal F\) have \(M\) bosonic and \(M\) complex fermionic modes, and let

\[
Q=\sum_{j=1}^M(n_{b,j}+n_{f,j}),\qquad
Z_Q(u)=\operatorname{Tr}_{\mathcal F}e^{-uQ}
=\coth(u/2)^M,\quad u>0.
\tag{1}
\]

One may enlarge smaller bosonic or fermionic mode spaces to obtain this bound. Suppose \(M\le cN^2\), with fixed \(c>0\). For \(\eta\ge0\), define

\[
\Phi_c(\eta)
=\eta\operatorname{arsinh}(c/\eta)
+c\operatorname{arsinh}(\eta/c),
\qquad \Phi_c(0)=0.
\tag{2}
\]

The following equalities and asymptotic follow by minimizing in \(u\):

\[
\begin{aligned}
\Phi_c(\eta)
&=\inf_{u>0}\{u\eta+c\log\coth(u/2)\},\\
u_{\rm opt}&=\operatorname{arsinh}(c/\eta),\\
\Phi_c(\eta)
&=\eta\log(2ec/\eta)+O(\eta^3/c^2)
\quad(\eta/c\downarrow0).
\end{aligned}
\tag{3}
\]

Indeed, \(-\partial_u\log\coth(u/2)=1/\sinh u\), and \(\log\coth(\tfrac12\operatorname{arsinh}(c/\eta))=\operatorname{arsinh}(\eta/c)\). The function \(\Phi_c\) is increasing and concave.

For every density matrix \(\rho_{\rm f}\) with \(\operatorname{Tr}\rho_{\rm f}Q=N^2\eta\), relative entropy against \(e^{-uQ}/Z_Q(u)\) gives

\[
\boxed{S(\rho_{\rm f})\le N^2\Phi_c(\eta).}
\tag{4}
\]

This assertion does not require a thermal fast marginal, a tensor-product state, or a neutral fast state. Likewise, writing \(D_{\le q}=\dim\mathbf1_{Q\le q}\mathcal F\),

\[
D_{\le q}\le e^{uq}Z_Q(u),\qquad
\log D_{\le q}\le N^2\Phi_c(q/N^2).
\tag{5}
\]

Consequently an extensive number \(q=N^2\eta\) of dilute charge carriers costs at most an extensive entropy with a coefficient tending to zero as \(\eta\downarrow0\). There is no residual \(\eta\log N\) in this statement.

## Representation bookkeeping

Let a compact residual gauge group \(G\) act on the slow and fast Hilbert spaces. Use the decompositions

\[
\mathcal H_{\rm s}=\bigoplus_\lambda V_\lambda\otimes A_\lambda,
\qquad
\mathcal F=\bigoplus_\lambda V_\lambda^*\otimes B_\lambda,
\qquad d_\lambda=\dim V_\lambda.
\tag{6}
\]

Only representations present on both sides contribute, and

\[
(\mathcal H_{\rm s}\otimes\mathcal F)^G
\simeq\bigoplus_\lambda A_\lambda\otimes B_\lambda.
\tag{7}
\]

The invariant vector in \(V_\lambda\otimes V_\lambda^*\) is normalized. Thus no extra factor \(d_\lambda\) occurs in the physical trace in (7). If \(Q\) commutes with \(G\), put

\[
m_{\lambda,q}=\dim\{B_\lambda:Q=q\},\qquad
D_q=\sum_\lambda d_\lambda m_{\lambda,q},\qquad
q_\lambda=\min\{q:m_{\lambda,q}>0\}.
\tag{8}
\]

Equations (4)–(5) bound the whole sum over \(\lambda\), rather than each tensor word separately. For an arbitrary physical state, its fast marginal is gauge invariant and has the form

\[
\rho_{\rm f}=\bigoplus_\lambda p_\lambda
\frac{1_{V_\lambda^*}}{d_\lambda}\otimes\rho_{B,\lambda}.
\]

Therefore

\[
H(p_\lambda)+\sum_\lambda p_\lambda
\{\log d_\lambda+S(\rho_{B,\lambda})\}
=S(\rho_{\rm f})\le N^2\Phi_c(\eta).
\tag{9}
\]

Coherences between inequivalent physical sectors do not invalidate this formula: partial tracing the slow representation factor removes them. Equation (9) controls the entropy of the fast representation data. It does **not** bound the entropy of the independent slow multiplicity space \(A_\lambda\).

## A sufficient charged trace estimate

Let the slow Hamiltonian be \(H_{\rm s}=\bigoplus_\lambda 1_{V_\lambda}\otimes h_\lambda\), and write

\[
z_\lambda(\beta)=\operatorname{Tr}_{A_\lambda}e^{-\beta h_\lambda},
\qquad z_0>0.
\tag{10}
\]

Here \(0\) is the trivial representation and \(z_\lambda\) is a **multiplicity trace**, not an isotypic trace. Assume that constants \(a,b\ge0\), independent of rank and fast gap, satisfy

\[
\boxed{
\log\frac{z_\lambda}{d_\lambda z_0}
\le a q_\lambda+bN^2\Phi_c(q_\lambda/N^2)
}
\tag{11}
\]

for every fast-screenable slow representation. The constants may depend on the fixed inverse temperature. This is the substantive slow-sector hypothesis.

For an ideal reference \(H_{\rm s}+RQ\) on the physical singlet space, let \(L=\beta R-a>0\). Then

\[
\boxed{
1\le\frac{Z_{\rm phys}(R)}{z_0}
\le\coth\!\left(\frac{L}{2(b+1)}\right)^{(b+1)cN^2}.
}
\tag{12}
\]

The lower bound uses the neutral Fock vacuum. For the upper bound, monotonicity of \(\Phi_c\) and \(q_\lambda\le q\) give

\[
\frac{Z_{\rm phys}(R)}{z_0}
\le\sum_{q\ge0}D_q
\exp\{bN^2\Phi_c(q/N^2)-Lq\}.
\tag{13}
\]

For any \(u>0\), (3) bounds the exponential involving \(\Phi_c\) by

\[
\exp\{buq+bcN^2\log\coth(u/2)\}.
\]

Choose \(u=L/(b+1)\) and sum \(D_q e^{-uq}\) using (1). This proves (12), including the sum over all screening degrees. In particular, no separate estimate on the number of representation labels is needed.

### Total fast energy

There is also a two-sided comparison theorem that controls the charged floor. Let

\[
H=H_{\rm s}+K+V,\qquad K\ge RQ\ge0,
\qquad K|0\rangle=0,
\tag{14}
\]

on the physical space (7), with \(K\) a gauge-invariant fast operator. Assume (11), the form inequality

\[
V\ge-\varepsilon K-\Delta,
\qquad 0\le\varepsilon<1,
\tag{15}
\]

and an admissible neutral-vacuum embedding whose compression obeys

\[
H\big|_{A_0\otimes|0\rangle}
\le h_0+\Delta.
\tag{16}
\]

All traces, form domains and parameter derivatives below are assumed admissible. If a moving vacuum is used, its kinetic compression cost is included in (16). Then, whenever \(\beta(1-\varepsilon)R>2a\),

\[
\boxed{
\frac{\langle K\rangle_H}{N^2}
\le\frac{4\Delta}{(1-\varepsilon)N^2}
+\frac{2(b+1)c}{\beta(1-\varepsilon)}
\log\coth\!\left(
\frac{\beta(1-\varepsilon)R-2a}{4(b+1)}
\right).
}
\tag{17}
\]

In particular, \(\Delta/N^2\to0\) with \(R\to\infty\) gives a vanishing fast-energy density, including the energy of minimal charged carriers.

To prove this, put \(H(t)=H_{\rm s}+tK+V\), \(f(t)=\log\operatorname{Tr}_{\rm phys}e^{-\beta H(t)}\), and \(\tau=(1+\varepsilon)/2\). The trace form comparison, followed by (12), yields

\[
f(\tau)\le\beta\Delta+\log z_0
+(b+1)cN^2\log\coth\!\left(
\frac{\beta(\tau-\varepsilon)R-a}{2(b+1)}\right).
\tag{18}
\]

The compression inequality gives \(f(1)\ge\log z_0-\beta\Delta\), by the Gibbs variational principle on the embedded neutral subspace. Finally, convexity gives

\[
\beta\langle K\rangle_H=-f'(1)
\le\frac{f(\tau)-f(1)}{1-\tau},
\]

which is (17). This proof compares physical traces; it does not replace a charged slow marginal by a neutral one. A local Dirichlet version alone does not give (17) for an actual localized density \(f\rho f\), since that density need not be the local Gibbs state.

## Why carrier entropy alone is insufficient

The following family isolates the missing slow-multiplicity input. It is not a BFSS counterexample. Fix \(\beta>0\), take \(G=U(1)\), and give all \(M=N^2\) bosonic and \(M\) fermionic fast modes charge \(-1\). The fast energy is \(K=R_NQ\). Let the slow Hilbert space contain one neutral vector and \(A_N\) independent vectors of charge \(+q_N\), all of slow energy zero. Choose

\[
R_N=N,\qquad q_N=N,\qquad
A_N=\lceil e^{2\beta N^2}\rceil.
\tag{19}
\]

The physical space consists of the neutral vacuum and \(A_ND_{q_N}\) states with fast energy \(R_Nq_N=N^2\). Consequently

\[
Z_{\rm phys}=1+A_ND_{q_N}e^{-\beta N^2},
\qquad
\frac{\langle K\rangle}{N^2}\longrightarrow1,
\qquad
\frac{\langle Q\rangle}{N^2}\sim\frac1N\longrightarrow0.
\tag{20}
\]

At the same time, the fast-marginal entropy satisfies

\[
\frac{S(\rho_{\rm f})}{N^2}
\le\Phi_1(1/N)\longrightarrow0.
\tag{21}
\]

The slow multiplicity entropy is approximately \(2\beta N^2\), and it is lost if those charged slow states are replaced by the sole neutral state. Everything here is gauge invariant, \(H_{\rm s}\ge0\), \(V=0\), and the neutral vacuum compression costs zero. Thus positivity of the slow Hamiltonian, gauge compatibility and the small carrier entropy together do not imply a uniform decaying fast-energy density. Condition (11) excludes this example: its left side is \(2\beta N^2+o(1)\), whereas its right side is only \(O(N\log N)\).

The displayed family uses a diagonal sequence \(R_N=N\), so by itself it is not an obstruction in the specified rank-first order. A variant also separates those orders without assuming a rank limit. Let \(k(N)=1+\nu_2(N)\), where \(\nu_2\) is the exponent of two dividing \(N\), and replace \(q_N\) by \(\lfloor N^2/2^{k(N)}\rfloor\). Keep \(A_N=\lceil e^{2\beta N^2}\rceil\), and use the externally variable energy \(K=RQ\). For every fixed \(k\), infinitely many ranks have \(k(N)=k\). Given \(R\ge2\), select \(k\) with \(2^k\in[R,2R)\). Along that rank subsequence the charged thermal weight tends to one, and

\[
\limsup_{N\to\infty}\frac{\langle K\rangle_R}{N^2}
\ge\frac{R}{2^k}>\frac12,
\qquad
\frac{S(\rho_{\rm f})}{N^2}\le\Phi_1(2^{-k})+o(1).
\tag{22}
\]

The pressure of this artificial family has different rank branches. No claim about BFSS rank dependence follows from it.

Conversely, suppose for the ideal family \(H_{\rm s}+RQ\) that \(p_N(R)=N^{-2}\log[Z_{\rm phys}(R)/z_0]\) converges to a finite function \(p(R)\) for every \(R\ge R_0>0\). The functions are decreasing, convex and nonnegative. Hence \(p\) has a finite limit at infinity, and the same convex secant gives

\[
\limsup_{N\to\infty}\frac{R\langle Q\rangle_R}{N^2}
\le\frac2\beta\{p(R/2)-p(R)\}\longrightarrow0.
\tag{23}
\]

This conditional route needs neither (11) nor pointwise positivity. It has no quantitative decay rate and assumes a full rank limit for the charge-penalized family. It therefore identifies another sufficient premise rather than settling the present charge question.

## BFSS consequence

For a scalar positivity-preserving invariant Schrödinger semigroup, a pointwise nonnegative twisted heat trace implies \(z_\lambda\le d_\lambda z_0\); hence (11) holds with \(a=b=0\). The [charge-neutralization note](charge-neutralization-channel.md) extends that positivity to the model with the actual BFSS gamma matrices but at most five active Yukawa directions, while retaining a general scalar invariant bosonic potential and kinetic term. Four unused gamma matrices supply a complex structure and an antiunitary symmetry whose square is \(-1\), making every ordered fermionic determinant nonnegative. The same note gives an explicit covariant Clifford-potential obstruction to deriving the sector bound from gauge invariance alone. The full nine-direction BFSS Yukawa operator is outside this positivity theorem.

There is a weaker sufficient target that does not require pointwise positivity. With normalized Haar measure, define the twisted slow heat trace and its absolute-value loss by

\[
F_N(g)=\operatorname{Tr}_{\mathcal H_{\rm s}}U(g)e^{-\beta H_{\rm s}},
\qquad
\delta_N=\frac1{N^2}\log
\frac{\int_G|F_N(g)|\,dg}{\int_GF_N(g)\,dg}.
\tag{24}
\]

Here \(\int F_N=z_0>0\), and the numerator is finite whenever the unprojected heat trace is finite. Character projection gives

\[
z_\lambda=\int_G\overline{\chi_\lambda(g)}F_N(g)\,dg
\le d_\lambda e^{N^2\delta_N}z_0.
\tag{25}
\]

Using (25) in the same trace-convexity argument gives

\[
\frac{\langle K\rangle_H}{N^2}
\le\frac{4\Delta}{(1-\varepsilon)N^2}
+\frac{2\delta_N}{\beta(1-\varepsilon)}
+\frac{2c}{\beta(1-\varepsilon)}
\log\coth\!\left(\frac{\beta(1-\varepsilon)R}{4}\right).
\tag{26}
\]

Thus a **subplanar** loss \(\delta_N\to0\) would suffice for ordered rank-first decay even if some twisted traces have a sign or phase. This is an exact reduction, not an established BFSS estimate on that loss. Equation (24) is a group-integrated absolute value of the twisted Hamiltonian trace; it must not be silently identified with the absolute value of a fermion determinant on each Euclidean path.

The BFSS task is therefore sharper than a raw representation count. The fast entropy and its rank dependence are already controlled by (4). What remains is a BFSS-specific estimate such as (11), or a physical neutralization channel with an equivalent slow energy and entropy cost. The existing lower screening-degree bound supplies \(q_\lambda\), but does not compare \(z_\lambda\) with \(z_0\). Neither the scalar positivity argument nor the generic obstruction resolves the actual Clifford/Yukawa slow trace. The global moving-frame and compression hypotheses in (14)–(16) also remain inputs for the full interacting model.
