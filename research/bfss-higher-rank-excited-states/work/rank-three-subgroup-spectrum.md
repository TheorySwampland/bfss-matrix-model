# Rank-three subgroup spectrum

Date: 2026-10-12. Status: new exact branching, Casimir, and supported-form deduction, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. This is the rank-three counterpart of [rank-four-subgroup-spectrum.md](rank-four-subgroup-spectrum.md). It retains a useful estimate when the fourth angular row is zero or bounded, including the largest-row tie where the smooth global-core argument in [positive-potential-angular-core.md](positive-potential-angular-core.md) does not apply.

## Invariant fiber

Split the spatial indices into $A=\{1,2,3\}$ and $B=\{4,\ldots,9\}$. Write $C_3,C_6$ for their commuting subgroup Casimirs and $C_9=\mathcal C_9(\nu)I$. For an integral dominant orbital type $\nu=(a,b,c,0)$, put

$$
d=a-c,\qquad M_\nu=d(d+1),\qquad
c_3=\frac{(a+c)^2}{2}+b^2,\qquad
\ell_3=\frac{13a+10b+7c}{2}.
\tag{1}
$$

Stable harmonic-tensor duality gives

$$
V_\nu^{\operatorname{SO}(6)}\simeq S_{(a,b,c)}(\mathbb C^3)|_{\operatorname{SO}(3)}.
\tag{2}
$$

The same source used for the rank-four case applies with three frame vectors: [Goodman, *Multiplicity-Free Spaces and Schur-Weyl-Howe Duality*, Theorem 10.1(c) and §10.3](https://sites.math.rutgers.edu/~goodman/pub/webnuslect.pdf). Its stable range includes three frames in dimension nine. An SO(6)-invariant fiber exists precisely when $\nu_4=0$.

For the SO(3) torus embedded as $\operatorname{diag}(z,1,z^{-1})$, the GL(3) highest vector has SO(3) weight $a-c$ and is SO(3) highest. Every other GL(3) weight lies in the convex hull of permutations of $(a,b,c)$, so its projected torus weight is at most $a-c$. Since spin $j$ has Casimir $j(j+1)$,

$$
\boxed{\max\operatorname{spec}(C_3|_{V_\nu^{\operatorname{SO}(6)}})=M_\nu.}
\tag{3}
$$

At the equal-axis rank-three stratum $q_1=q_2=q_3=s>0$, $q_4=\cdots=q_9=0$, the exact angular bottom is therefore

$$
\boxed{
\lambda_{\min}A_s
=\frac{\mathcal C_9(\nu)-M_\nu/2}{s}
=\frac{c_3+\ell_3}{s}.
}
\tag{4}
$$

The physical kinetic energy has the additional factor $1/2$.

## Full-representation comparison

The next inequalities hold for every integral dominant $\nu=(a,b,c,e)$, including $e>0$, with $d=a-c$ and $M_\nu=d(d+1)$. In that case the exact invariant fiber is absent, but the transfer argument still bounds the full representation.

An SO(6) highest weight is $\tau=(\tau_1,\tau_2,\tau_3)$ with $\tau_1\ge\tau_2\ge|\tau_3|$. Put $t=\tau_1+\tau_2+|\tau_3|$. The SO(9) representation $W=(\tau_1,\tau_2,|\tau_3|,0)$ contains the SO(6) dual type $\tau^*$ with trivial SO(3) action: realize trace-free Young tensors entirely in $B$, selecting the appropriate chirality when the third row is nonzero. Contracting a component of type $V_j\otimes V_\tau$ in $V_\nu$ against this dual gives an SO(6)-invariant SO(3) type $j$ in $V_\nu\otimes W$.

Some SO(9) constituent $V_\eta$ therefore contains that invariant type. Necessarily $\eta_4=0$. The tensor highest-weight shift from [rank-four-subgroup-spectrum.md](rank-four-subgroup-spectrum.md#transfer-from-a-nontrivial-subgroup-type) gives

$$
\|\eta-\nu\|_1\le t.
\tag{5}
$$

Applying (3) to $\eta$ and using $|(\eta_1-\eta_3)-(a-c)|\le t$ yields

$$
j(j+1)\le M_\nu+(2d+1)t+t^2.
\tag{6}
$$

Since

$$
\mathcal C_6(\tau)=\tau_1^2+\tau_2^2+\tau_3^2+4\tau_1+2\tau_2,
\quad t^2\le3|\tau|^2,\quad 2t\le4\tau_1+2\tau_2,
$$

summing over the simultaneous subgroup decomposition gives

$$
\boxed{
C_3\le M_\nu+\max\{3,d+\tfrac12\}\,C_6,
}
\tag{7}
$$

and the sharper nonlinear bound

$$
\boxed{
C_3\le M_\nu+\sqrt3(2d+1)\sqrt{C_6}+3C_6.
}
\tag{8}
$$

## Collapsed neighborhood

Suppose $q_i\le S$ for $i\in A$ and $q_j\le\varepsilon$ for $j\in B$, with $q_9=0$. Put $u=S+\varepsilon$. The same termwise comparison as in the rank-four note gives

$$
A_q\ge\frac{C_9-C_3/2}{u}
+\left(\frac1{2\varepsilon}-\frac1u\right)C_6.
\tag{9}
$$

For $\varepsilon/u<1/5$, insert (8) and complete the scalar square in $\sqrt{C_6}$:

$$
\boxed{
A_q\ge\frac{\mathcal C_9(\nu)-M_\nu/2}{u}
-\frac{3(2d+1)^2\varepsilon}{8u(u-5\varepsilon)}.
}
\tag{10}
$$

The error vanishes as the six-direction block collapses. Alternatively, (7) gives the exact coefficient without an error when $\varepsilon/u\le(\max\{3,d+1/2\}+2)^{-1}$.

For $e=0$, the constrained classical minimum in (4) has coefficient $c_3/s$. An explicit realization uses the rank-four note's skew block $L_{a,c}$ on $A_1,A_2,B_1,B_2$, together with a simple rotation of size $b$ on $A_3,B_3$. Its null-null block vanishes and its active-active squared norm is $(a-c)^2$. Optimality follows by the coherent-vector classical limit of (8): when the null-null classical block is zero, $\langle C_6\rangle=O(k)$, so division by $k^2$ gives $|L_{AA}|^2\le(a-c)^2$.

The scalar lower potential at this coordinate is $B(s,s,s,0,\ldots,0)=3s^2/4$. Applying the established scalar radius proof to the explicit realization gives, for every $s>0$,

$$
E_0(s):=\frac{c_3}{2s}+\frac34s^2
\ge F(b,c,0)+\frac{a^2}{33s}.
\tag{11}
$$

For $a>0$, its minimum occurs at $s_*=(c_3/3)^{1/3}$ and equals $g=3^{4/3}c_3^{2/3}/4$. Since $c_3\le3a^2$, (11) at $s_*$ gives $F(b,c,0)\le(293/297)g$. Averaging (11) with $E_0\ge g$ yields

$$
E_0(s)\ge\frac{295}{293}F(b,c,0)+\frac{a^2}{66s}.
\tag{12}
$$

Set $s=q_3$, $S=q_1$, $\varepsilon=q_4$, and

$$
\delta=\frac{q_1-q_3+q_4}{q_3},\qquad u=(1+\delta)s.
$$

For a nonzero integral weight, $(2d+1)^2\le9a^2\le18c_3$. By (10), monotonicity $V_4\ge B\ge3s^2/4$, and $T\ge A_q/2$,

$$
T+V_4\ge\theta E_0(u)+\frac{\ell_3}{2u},
\qquad \theta=\frac{1-12\delta}{1-5\delta},
\tag{13}
$$

when $\delta<1/12$. The potential coefficient $(1+\delta)^{-2}$ is at least $\theta$ because their difference has positive numerator $5\delta+23\delta^2+12\delta^3$. When $e>0$, the additional positive angular term $(e^2+e)/(2u)$ is discarded in (13).

For $\delta\le1/2048$, one has $\theta(295/293)\ge1$ and $22(1+\delta)/\theta<23$. Since $Q\ge3s$, (12)--(13) prove the actual supported-form estimate

$$
\boxed{
T+V_4\ge F(\nu_2,\nu_3,0)+\frac{\nu_1^2}{23Q},
\qquad \frac{q_1-q_3+q_4}{q_3}\le\frac1{2048}.
}
\tag{14}
$$

It holds for every integral dominant orbital type, including $\nu_4>0$; the zero type follows by nonnegativity. Full-rank fiber integration and closed-form approximation pass (14) through collapse, exactly as for the rank-four supported estimate, without a divergent negative multiplier or a derivative of an eigenframe.

## Scope

The leading coefficient in (14) has fourth row zero. For angular sequences with third row comparable to $k$ and fourth row bounded, the fixed fermion shift and local Lipschitz homogeneity of $F$ recover the target total-type threshold with an $O(k^{1/3})$ loss. The estimate remains available at a tie of the largest rows.

For a fourth row of order $k$, replacing $F(\nu_2,\nu_3,0)$ by $F(\nu_2,\nu_3,\nu_4)$ can cost leading energy, so that replacement is not justified by (14). The positive-potential cone estimate treats fixed rank-three neighborhoods asymptotically for arbitrary fourth-row scaling by a different mechanism. No global anisotropic nonbinding or positive-eigenvalue conclusion follows from this rank-three comparison alone.
