# Adaptive Gram angular core

Date: 2026-10-12. Status: new exact Gram identity, angular-fiber energy split, and global supported-form deduction, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full for this continuation. This note removes the largest-row gap from the global $k^{7/12}$ core. It also permits a zero fourth angular row. The proof uses the existing coadjoint angular comparison and a regularization whose potential cost is independent of the largest Gram eigenvalue.

## Result

Let $\nu=(\nu_1,\nu_2,\nu_3,\nu_4)$ be an integral dominant orbital SO(9) type. Write

$$
n=\nu_1,\qquad \nu_3\ge\eta n>0,\qquad
C_\eta=2472+\frac{5600}{\eta^2}.
\tag{1}
$$

For $n\ge50176$, the actual bosonic form obeys, globally in the physical SU(3) coordinate $X$,

$$
\boxed{
T+V_4\ge F(\nu_2,\nu_3,\nu_4)
+\frac{n^2}{22|X|^2}-C_\eta n^{5/6}.
}
\tag{2}
$$

All configuration shapes are included. The statement has no lower bound on a Gram eigenvalue, no gap condition on the angular rows, and no positivity condition on $\nu_4$. In particular, the tied-largest-row wall and gaps $\nu_1-\nu_2=o(n)$ are covered with uniform constants.

On the supported region

$$
|X|^2\le\frac{n^{7/6}}{44C_\eta},
$$

the remainder can be absorbed, giving

$$
\boxed{
T+V_4\ge F(\nu_2,\nu_3,\nu_4)+\frac{n^2}{44|X|^2}.
}
\tag{3}
$$

After bounded fermion shifts, (3) gives an actual BFSS supported core through physical radius $\epsilon k^{7/12}$ for arbitrary scaled ordinary or superspin label families in a compact dominant set with third row bounded below. The precise total-type statement is given below.

## Exact regularization identity

Order the spatial Gram eigenvalues as

$$
q_1\ge\cdots\ge q_8>0,\qquad q_9=0,
\qquad Q=\sum_{i=1}^8q_i=|X|^2,\qquad S=Q-q_1.
$$

The actual SU(3) quartic potential has the established scalar lower bound

$$
V_4(X)\ge B(q)
:=\frac{Q^2}{4}-\frac12\sum_iq_i^2
+\frac14(2q_1-Q)_+^2.
\tag{4}
$$

For $t>0$, increase the eigenvalues by

$$
q'_1=q_1+7t,\qquad
q'_i=q_i+t\quad(2\le i\le8),\qquad q'_9=0.
\tag{5}
$$

The ordered first eigenvalue remains the largest. More importantly,

$$
Q'=Q+14t,\qquad 2q'_1-Q'=2q_1-Q.
$$

The positive-part term in (4) is therefore unchanged. Expanding its other two terms gives the exact identity

$$
\boxed{B(q')-B(q)=6tS+21t^2.}
\tag{6}
$$

The coefficient of the possibly very large $q_1$ cancels. Identity (6) holds on both the balanced and dominant branches of $B$, including their common boundary. It is not restricted to an already separated channel.

On the full-rank orbital fiber, put

$$
A(q)=\sum_{i<j}\frac{J_{ij}^2}{q_i+q_j}.
$$

Termwise operator order gives $A(q)\ge A(q')$. The regularized trace weight satisfies

$$
\begin{aligned}
\mathcal W(q')
&\le\frac{21}{2t}+\frac7{8t}+\frac1{7t}+\frac7t\\
&<\frac{19}{t}.
\end{aligned}
\tag{7}
$$

The four terms count, respectively, edges among indices $2,\ldots,8$, from index $1$ to those seven indices, from index $1$ to index $9$, and from the other seven indices to index $9$.

The [coadjoint angular comparison](anisotropic-angular-quantization.md#result), together with the scalar version of the [classical radius gap](classical-radius-gap.md#scalar-comparison), now gives

$$
\boxed{
\frac12A(q)+V_4(X)
\ge F(\nu_2,\nu_3,\nu_4)
+\frac{n^2}{11(Q+14t)}
-\frac{2451n}{t}-6tS-21t^2.
}
\tag{8}
$$

Here $2451=129\cdot19$. As in [positive-potential-angular-core.md](positive-potential-angular-core.md#regularized-gram-comparison), the classical scalar proof gives $m_\nu(q')/2+B(q')\ge F+n^2/(11Q')$ directly. No lower estimate with $B$ is inferred from an estimate with the larger physical potential.

The remaining issue is to bound $S$ in the only fiber regime where (8) is needed.

## Low-energy fiber shape

The two existing geometric inequalities needed here are

$$
B(q)\ge\frac34q_2q_3,
\tag{9}
$$

and

$$
C_7\ge\nu_3(\nu_3+5)+\nu_4(\nu_4+3),
\tag{10}
$$

where $C_7$ is the Casimir on indices $3,\ldots,9$. Their short derivations are recorded in [positive-potential-angular-core.md](positive-potential-angular-core.md#geometry-of-the-scalar-potential) and its lower-rank penalty section. Equation (9) follows by monotonicity from the tuple $(q_2,q_2,q_3,0,\ldots,0)$. Equation (10) follows from two adjacent orthogonal interlacings, whose minimal SO(7) type is $(\nu_3,\nu_4,0)$.

For any unit vector $v$ in the finite-dimensional multiplicity fiber, define

$$
e=\left\langle v,\left[\frac12A(q)+V_4(X)\right]v\right\rangle.
$$

Every internal denominator in $C_7$ is at most $2q_3$. Hence

$$
e\ge\frac{\nu_3(\nu_3+5)+\nu_4(\nu_4+3)}{4q_3}
\ge\frac{\eta^2n^2}{4q_3}.
\tag{11}
$$

If $e<5n^{4/3}$, it follows that

$$
q_3\ge\frac{\eta^2}{20}n^{2/3}.
\tag{12}
$$

Also $B(q)\le V_4(X)\le e$, since the angular form is nonnegative. Combining this with (9) gives

$$
q_2\le\frac{400}{3\eta^2}n^{2/3},\qquad
\boxed{S\le7q_2\le\frac{2800}{3\eta^2}n^{2/3}.}
\tag{13}
$$

Thus a low-energy fiber has bounded transverse Gram mass even if the first eigenvalue is arbitrarily large. This is an implication from the energy of the arbitrary vector currently being estimated. It does not impose an extra state hypothesis or assume an eigenfunction concentration statement.

## Complete fiber split

First recall the uniform scalar bound

$$
F(\nu_2,\nu_3,\nu_4)
\le F(n,n,n)=9\,2^{-4/3}n^{4/3}<4n^{4/3}.
\tag{14}
$$

There are three exhaustive cases.

* If $Q\le n^{2/3}/16$, the universal Casimir bound gives $e\ge n^2/(2Q)$. In particular,

    $$
    e\ge F(\nu_2,\nu_3,\nu_4)+\frac{n^2}{22Q},
    $$

    because $(1/2-1/22)n^2/Q\ge(80/11)n^{4/3}>4n^{4/3}$.

* If $Q>n^{2/3}/16$ and $e\ge5n^{4/3}$, the same conclusion follows from

    $$
    F+\frac{n^2}{22Q}
    \le\left(4+\frac{16}{22}\right)n^{4/3}<5n^{4/3}.
    $$

* In the remaining case, (13) holds. Choose $t=n^{1/6}$. Since $n\ge50176=224^2$,

    $$
    Q>\frac{n^{2/3}}{16}\ge14n^{1/6}=14t,
    $$

    so $Q+14t\le2Q$. Inserting (13) into (8) gives

    $$
    \begin{aligned}
    e
    &\ge F+\frac{n^2}{22Q}
    -\left(2451+\frac{5600}{\eta^2}\right)n^{5/6}
    -21n^{1/3}\\
    &\ge F+\frac{n^2}{22Q}-C_\eta n^{5/6}.
    \end{aligned}
    $$

This proves the same finite-dimensional lower bound for every unit $v$. No projection onto a low-energy angular subspace, spectral cutoff, or discarded-norm estimate occurs. The energy split is only a proof of a uniform operator inequality.

## Actual form and total type

The actual orbit-gradient inequality gives $T\ge A(q)/2$ fiberwise. Integrate the proved inequality over the full-rank Gram fibers. Although their complement has ambient measure zero, no cutoff around that set is needed: the final lower expression contains only the finite constant $C_\eta n^{5/6}$ and the positive radius multiplier. Moving the constant to the left, form-core approximation and Fatou's lemma extend the bound to the closed bosonic form. This proves (2), and absorption proves (3).

For total ordinary labels $\lambda^{(k)}$ satisfying

$$
\lambda^{(k)}_1/k\le M,\qquad
\lambda^{(k)}_3/k\ge a>0,
\tag{15}
$$

every orbital constituent obeys $|\nu_i-\lambda_i^{(k)}|\le D$ for a fixed fermion constant $D$. For sufficiently large $k$, one may use the common ratio

$$
\eta=\frac{a}{2(M+1)},\qquad
\nu_1\ge\frac a2k,\qquad \nu_1\le(M+1)k.
\tag{16}
$$

Thus all constants and onset conditions above are uniform in the orbital constituents and in the label family (15). The local Lipschitz homogeneity of $F$, including its one-sided zero-third-internal-row boundary, gives a total-type threshold shift $O(k^{1/3})$. Summing (2) over the constituents and adding $V_F\ge-B_3|X|$ therefore proves

$$
\boxed{
H_3\ge F(\lambda^{(k)}_2,\lambda^{(k)}_3,\lambda^{(k)}_4)
+\frac{(\lambda^{(k)}_1-D)_+^2}{22|X|^2}
-Ck^{5/6}-C'k^{1/3}-B_3|X|.
}
\tag{17}
$$

For a positive core statement, choose $\epsilon>0$ so that

$$
\epsilon^2\le\frac{(a/2)^{7/6}}{44C_\eta}.
\tag{18}
$$

If $u$ is supported in a ball of radius $0<\mathcal R\le\epsilon k^{7/12}$, (3) applies to every orbital constituent. At the maximal radius its positive term is of order $k^{5/6}$, whereas the Yukawa loss is $O(k^{7/12})$ and the threshold shift is $O(k^{1/3})$. Consequently, uniformly for all these radii and all sufficiently large $k$,

$$
\boxed{
q_3[u]\ge\left[
F(\lambda^{(k)}_2,\lambda^{(k)}_3,\lambda^{(k)}_4)
+\frac{(\lambda^{(k)}_1-D)^2}{88\mathcal R^2}
\right]\|u\|^2.
}
\tag{19}
$$

This is an actual supported-form estimate, not merely an eigenfunction-escape statement. It holds at every angular Weyl wall permitted by (15), including $\lambda_1=\lambda_2$ and $\lambda_4=0$.

The same conclusion holds with a fixed enlargement of the constants on the finite sum of ordinary constituents of an exact positive-superspin type satisfying (15). Radial multiplication need only preserve that ordinary reducing sum, as in the existing core arguments. No claim that it preserves exact superspin is used.

## Consequence and limitation

The radius exponent $7/12$ is strictly larger than the exterior complementary-gap exponent $8/15$. A joining radius $R_k=k^{9/16}$ lies strictly between them, and (19) has a margin of order $k^{7/8}$ there. Hence the angular wall itself no longer prevents the core/exterior overlap used by the existing subthreshold gluing argument.

This note supplies the core input only. Extending a full exclusion theorem to a selected family still requires that family's exact threshold upper remainder, occupied internal estimate, and exterior angular trade. In particular, allowing $\lambda_4=0$ in (19) does not supply a growing lower bound on the relative channel harmonic degree. No absence of embedded positive eigenvalues or conclusion about the original all-rank point-spectrum assertion follows from this core estimate.

The method's specific remaining angular restriction is $\nu_3/\nu_1\ge\eta>0$. The constant blows up like $\eta^{-2}$ because (12) uses the third-row SO(7) penalty to control transverse Gram mass. A regime with sublinear third total row needs a separate balance or a sharper transverse estimate. The numerical constants and the exponent $5/6$ have not been optimized.

## Tied-block covariance side result

The initial alternative was to use the vanishing quantum covariance in the tied block. This is exact, but ordinary Gaussian smoothing loses it. On the first four spatial rows, define the orbital generators

$$
K_1=(L_{23}-L_{14})/2,\quad
K_2=(L_{31}-L_{24})/2,\quad
K_3=(L_{12}-L_{34})/2.
$$

On a total highest-weight vector with $\lambda_1=\lambda_2$, the corresponding total SU(2) representation has spin zero. With $J=L+hS$, one consequently has $K_a\psi=-hS_a\psi$ and $\sum_a\|K_a\psi\|^2=O(h^2)$.

Let $P_A$ and $Q_A$ denote the sums of squared momenta and coordinates in these four rows. For the isotropic Gaussian Husimi convention of [localized-coherent-bound.md](localized-coherent-bound.md), each $K_a$ combines two disjoint plane generators. Applying its exact angular square identity to those two planes gives

$$
\boxed{
\int\sum_{a=1}^3 k_a^2\,d\mu_\psi
=\sum_{a=1}^3\|K_a\psi\|^2
+\frac{3\delta^2}{8}\langle P_A\rangle
+\frac{3h^2}{8\delta^2}\langle Q_A\rangle+12h^2.
}
\tag{20}
$$

There are no cross-smoothing terms between the disjoint planes. The constant is the sum of their exact Weyl and Gaussian ordering corrections.

With only $\langle P_A\rangle\le C$ and $\langle Q_A\rangle\le R^2$, choosing $\delta^2\asymp hR$ controls the added variance only by $O(hR)$, giving a root-mean-square error $O(\sqrt{hR})$. Thus exact annihilation of the tied-block generators does not by itself improve the previous scalar Husimi proof. This is a limitation of that available symbol estimate, not a lower bound on the actual quantum fluctuations. The adaptive Gram argument avoids the positive Gaussian smoothing and the threshold cusp entirely.
