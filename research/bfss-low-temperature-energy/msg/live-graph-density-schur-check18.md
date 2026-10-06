# Moving normal density derivative check

**PASS.** This independent audit checks [the Schur determinant candidate](live-graph-density-schur18.md) and its [contracted Casimir input](live-graph-density-casimir18.md), after reading the complete entry, problem, and current slice task. The proposed explicit constants are valid. The gradient estimate can be sharpened using orthogonality, and the full fixed transverse fiber has an exact factor sixteen in place of the ambient factor eighteen. The statements concern the ordinary coordinate Jacobian at $K=0$, with the actual diagonal frame fixed. They do not identify or bound a Haar-normalized physical restriction density.

## Fixed-frame definition

Use the real physical Hilbert–Schmidt metric. Let $F$ be the fast color space, $m=\dim_{\mathbb R}F$, $\Omega\ge rI$ its root-frequency operator, and

$$
\mathcal A_Xk=i[k,X],\qquad
R=\mathcal A_D\Omega^{-1}:F\longrightarrow\mathfrak{su}(N)^9,
\qquad R^*R=I.
$$

Let $P_0$ project onto all nine traceless diagonal components. At fixed $D,A$, define

$$
B=P_0\mathcal A_Y\Omega^{-1},\qquad
T=R^*\mathcal A_{D+A+Y}\Omega^{-1},\qquad
V=T-B^*B.
\tag{1}
$$

The slice calculation confirms the ordinary coordinate Jacobian $\det\Omega\,|\det V|$ relative to base times orthonormal normal-fiber product measure. The sign of the quadratic correction is negative. Its origin is the exact moving-normal adjoint relation; the diagonal part of $[K_F,A_S]$ is zero, so no $A$ contribution belongs in $B$.

Work in an invertible region and put

$$
f(Y)=\log|\det V(Y)|,\qquad
W=V^{-1},\qquad \|W\|\le C,
\qquad \|B\|\le c\le\frac{2\tau}{r}.
\tag{2}
$$

On the positive determinant patch this is simply $\log\det V$. No symmetry of $V$ or $W$ is assumed. All derivatives below hold the actual $D,R,\Omega,A$ fixed. The normal-fiber tangent space is then a fixed real orthonormal subspace of the ambient configuration space.

The geometric caps supply an explicit admissible inverse bound: if $\|T-I\|\le\alpha=2(\sqrt\Delta\,\sigma+\tau)/r$ and $\alpha+c^2<1$, then $\|V-I\|\le\alpha+c^2$ and one may take $C=(1-\alpha-c^2)^{-1}$. Thus $C$ stays bounded for sufficiently large $r$ at fixed degree and amplitudes.

For a physical orthonormal fast-normal basis $e_a$, set

$$
T_a=R^*\mathcal A_{e_a}\Omega^{-1},\qquad
B_a=P_0\mathcal A_{e_a}\Omega^{-1}.
$$

The candidate's differential formulas are exact:

$$
V_a=T_a-B_a^*B-B^*B_a,
\qquad V_{aa}=-2B_a^*B_a.
\tag{3}
$$

## Contracted Casimir estimate

In the problem's normalization, the real adjoint matrices corresponding to an orthonormal Hermitian color basis are Hilbert–Schmidt orthogonal with squared norm $2N$, and their quadratic Casimir is $2NI$. For any compatible ambient coefficient matrix $Q$,

$$
\sum_a\left|\left\langle Q,\mathcal A_{e_a}\Omega^{-1}\right\rangle_{\mathrm{HS}}\right|^2
\le\frac{2N}{r^2}\|Q\|_{\mathrm{HS}}^2.
\tag{4}
$$

One may first sum over all nine ambient species and all color directions. Bessel's inequality in each species proves (4), with the transpose dictated by the real Hilbert–Schmidt pairing. Restricting to an orthonormal normal subspace decreases the contraction. This proves the asserted estimate for $B_a$ after insertion of $P_0$, as well as the analogous estimate for $T_a$.

The derivative-matrix square sum for $T$ obeys

$$
S_T:=\sum_a\|T_a\|_{\mathrm{HS}}^2
\le\frac{2Nm}{r^2}.
\tag{5}
$$

There is no extra factor nine here. In an ambient species sum, write $R_I$ for the $I$th color block of $R$. After extending $\Omega^{-1}$ by zero outside $F$, its square is at most $r^{-2}I$. Cyclicity and the Casimir give an upper bound $(2N/r^2)\sum_I\operatorname{Tr}(R_I^*R_I)=2Nm/r^2$, because $R$ is an isometry.

For $B$, the exact full ambient derivative contraction is

$$
\boxed{
S_{B,\mathrm{amb}}:=\sum_{I,a}\|B_{Ia}\|_{\mathrm{HS}}^2
=18\operatorname{Tr}_F\Omega^{-2}
\le\frac{18m}{r^2}.
}
\tag{6}
$$

Indeed, for any fast color $k$,

$$
\sum_a\|P_{\mathrm{Cartan}}i[k,t^a]\|^2
=\sum_{h\,\mathrm{Cartan}}\|i[h,k]\|^2
=2\|k\|^2.
$$

The first equality is Parseval; the last is the squared length two of an $\mathfrak{su}(N)$ root in the stated color normalization. Summing over nine species and the weighted fast input basis proves (6).

For the complete fixed $D$-transverse fast fiber, the sharper identity is

$$
\boxed{
S_B:=\sum_{a\,\mathrm{normal}}\|B_a\|_{\mathrm{HS}}^2
=16\operatorname{Tr}_F\Omega^{-2}
\le\frac{16m}{r^2}.
}
\tag{7}
$$

Only an input fast root equal to the root of $e_a$ can produce diagonal output. For each real root color, the matching opposite-phase input has diagonal commutator norm square two. The normal fiber has eight real spatial directions for each of its two real root colors, so the species factor is eight instead of nine. This proves (7) directly in the physical metric. For an arbitrary orthonormal subspace of the normal fiber, the equality becomes an inequality.

## Gradient bound

Differentiating the determinant gives

$$
f_a=\operatorname{Tr}(WT_a)
-\left\langle B(W+W^*),B_a\right\rangle_{\mathrm{HS}}.
\tag{8}
$$

The coefficient is $B(W+W^*)$. Replacing it by $2BW$ would require a symmetry assumption and is unnecessary.

Both terms can be paired with the same ambient derivative $\mathcal A_{e_a}\Omega^{-1}$, with combined dual matrix

$$
Q_{\mathrm{tot}}=RW^*-B(W+W^*).
$$

The two summands have orthogonal ranges: $R$ has fast longitudinal output, while $B$ has diagonal output. Hence

$$
\|Q_{\mathrm{tot}}\|_{\mathrm{HS}}^2
=\|W\|_{\mathrm{HS}}^2+\|B(W+W^*)\|_{\mathrm{HS}}^2
\le mC^2(1+4c^2).
$$

Applying (4) proves the sharper explicit gradient estimate

$$
\boxed{
|\nabla_Yf|^2
\le\mathcal G:=\frac{2Nm}{r^2}C^2(1+4c^2).
}
\tag{9}
$$

The originally proposed bound with $(1+2c)^2$ in place of $1+4c^2$ is therefore also valid. The sharpened bound has exactly the candidate scale $O(Nm/r^2)(1+\tau^2/r^2)$.

## Contracted Hessian bound

The second derivative is

$$
f_{aa}=-2\operatorname{Tr}(WB_a^*B_a)
-\operatorname{Tr}[(WV_a)^2].
$$

For the first term use $|\operatorname{Tr}(WP)|\le C\operatorname{Tr}P$ when $P\ge0$. For the second use $|\operatorname{Tr}M^2|\le\|M\|_{\mathrm{HS}}^2$. Minkowski's inequality in the derivative-index times matrix Hilbert space gives

$$
\left(\sum_a\|V_a\|_{\mathrm{HS}}^2\right)^{1/2}
\le\sqrt{S_T}+2c\sqrt{S_B}.
$$

Consequently,

$$
\boxed{
\sum_a|f_{aa}|
\le2CS_B+C^2(\sqrt{S_T}+2c\sqrt{S_B})^2.
}
\tag{10}
$$

Using the full ambient value in (6) proves precisely the proposed explicit constant:

$$
\boxed{
\sum_a|f_{aa}|
\le\mathcal H_{18}:=
\frac m{r^2}\left[36C+C^2(\sqrt{2N}+2c\sqrt{18})^2\right].
}
\tag{11}
$$

For the fixed transverse fast fiber, (7) improves this to

$$
\boxed{
\sum_a|f_{aa}|
\le\mathcal H_{16}:=
\frac m{r^2}\left[32C+C^2(\sqrt{2N}+8c)^2\right].
}
\tag{12}
$$

These are absolute contracted diagonal-Hessian estimates in a physical orthonormal basis. In particular, $|\Delta_Yf|\le\mathcal H_{16}$ on the normal fiber. They do not assume the individual second derivatives have a particular sign.

## Physical kinetic allowance

At fixed $D$, the leading factor $\det\Omega$ in the ordinary Jacobian is constant in $Y$. Thus only $f=\log|\det V|$ enters its fast derivatives. If this coordinate density is denoted by $J$, consider the weighted fast Dirichlet form

$$
q_J[\psi]=\frac1{2N}\int J(Y)|\nabla_Y\psi|^2\,dY.
$$

The unitary $\phi=J^{1/2}\psi$ gives, on the compact smooth core,

$$
q_J[\psi]=\frac1{2N}\int|\nabla_Y\phi|^2\,dY
+\int U_J(Y)|\phi|^2\,dY,
$$

$$
\boxed{
U_J=\frac{|\nabla_Yf|^2}{8N}+\frac{\Delta_Yf}{4N}.
}
\tag{13}
$$

The positive sign of the Laplacian term follows by integration by parts of the cross term in $|\nabla\phi-\phi\nabla f/2|^2$. With the actual kinetic coefficient $1/(2N)$, the useful lower and absolute allowances are therefore

$$
\boxed{
U_J\ge-\frac{\mathcal H_{16}}{4N},\qquad
|U_J|\le\frac{\mathcal G}{8N}+\frac{\mathcal H_{16}}{4N}.
}
\tag{14}
$$

The bound with $\mathcal H_{18}$ is also valid. Since $m\le N(N-1)$, these allowances are $O(N^2/r^2)$ when $C,c$ are uniformly bounded. Their normalization by $N^2$ is therefore $O(r^{-2})$. The nonnegative gradient term need not be spent in a lower-bound argument.

As a factor check, take one fast root at $N=2$ and $Y=0$. Then $T_a=0$ and the transverse fiber has sixteen real coordinates. Equation (7) gives $S_B=32/r^2$, so $\Delta_Yf=-2S_B=-64/r^2$ at that point, and $U_J=-8/r^2$ for the kinetic coefficient $1/(2N)$. This agrees with direct expansion of $\log\det(I-B^*B)$.

## Audit disposition

The Schur determinant, its two fast differential formulas, the Bessel input, the proposed contracted scales, and both proposed explicit constants pass. The only required algebraic care is the nonsymmetric coefficient $B(W+W^*)$ in the gradient calculation; the verified bounds already accommodate it. Orthogonality improves the gradient constant, and the fixed normal fiber improves the ambient factor eighteen to sixteen.

The five formulas in the linear Casimir note also pass under its stated fixed-frame assumptions. Its absence of an extra species factor in the contracted Hessian follows from the rank-$m$ isometry $R$, as in (5). An independent checker separately verified the constants in (9)–(14), including the nonsymmetric trace pairing and both exact values of $S_B$.

This audit does not promote the ordinary coordinate Jacobian to the normalized Haar localization or singlet restriction density. It proves no bound for additional Haar factors, slow-horizontal derivatives, or the full transported supercharge. Those remain separate questions. Frozen source, status, journal, and commit files were not changed.
