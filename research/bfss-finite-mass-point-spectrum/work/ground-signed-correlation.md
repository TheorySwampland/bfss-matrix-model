# A signed ground correlation

Status: the degree-ten part of the remaining actual-ground response has a precise Clifford contraction kernel. Its two-form and three-form weights are exactly $5,-9$. This identifies a narrower response for a further Ward estimate, but does not give it a sign or make its expectation vanish. The available radial completion retains a rank-dependent fermion remainder, so no $N^{-1}$ energy bound follows by absorption. Written 2026-10-12; this is a new derivation without a separate independent review.

## Actual response

Retain the actual ground state, radial cutoff, and notation of [the ground polarization Ward identity](ground-polarization-ward.md). In particular,

$$
K_8=21\Pi_{44}-11\Pi_{84},\qquad
D_{8,I}=i\sum_{\alpha,\beta}(\gamma^I)_{\alpha\beta}
\iota_\beta\iota_\alpha K_8,\qquad
R_I=iC^t\gamma^IC.
\tag{1}
$$

The pure Clifford degrees of $K_8,D_{8,I},\Gamma D_{8,I}$ are eight, six, and ten. Let

$$
W_I=
\begin{cases}
5\Gamma D_{8,I},&|I|=2,\\
-9\Gamma D_{8,I},&|I|=3.
\end{cases}
\tag{2}
$$

The degree-ten contribution to the previously isolated cross term is exactly

$$
\boxed{
\mathfrak C_{\chi,10}
=\frac1{315392}\operatorname{Re}
\sum_{|I|=2,3}
\left\langle\frac{\chi}{r}W_I\Omega,\mathcal K_I\right\rangle.
}
\tag{3}
$$

The denominator is $64\cdot4928$. Here $\mathcal K_I$ are the actual shifted charge descendants, with

$$
\mathcal K_I
=\frac1r
\begin{cases}
(-9\chi iF_I+(\chi-r\chi')R_I/2)\Omega,&|I|=2,\\
(48\chi\tau_I+3\chi iF_I+(\chi-r\chi')R_I/2)\Omega,&|I|=3.
\end{cases}
\tag{4}
$$

Thus (3) retains the actual state equation and the full cutoff source.

## Exact contraction kernel

For every charge label $\alpha$,

$$
\boxed{
\sum_{\beta,I}(\gamma^I)_{\alpha\beta}C_\beta W_I=0,
\qquad
\sum_{\beta,I}(\gamma^I)_{\alpha\beta}W_IC_\beta=0.
}
\tag{5}
$$

The second identity is the adjoint of the first. The separate contractions responsible for it are

$$
\begin{aligned}
\sum_{\beta,|I|=2}(\gamma^I)_{\alpha\beta}C_\beta D_{8,I}
&=72i\,\iota_\alpha K_8,\\
\sum_{\beta,|I|=3}(\gamma^I)_{\alpha\beta}C_\beta D_{8,I}
&=40i\,\iota_\alpha K_8.
\end{aligned}
\tag{6}
$$

Since $\Gamma K_8=K_8$ and $\Gamma C_\alpha=-C_\alpha\Gamma$,

$$
\Gamma\iota_\alpha K_8=-\frac12\{C_\alpha,K_8\}.
\tag{7}
$$

Consequently the corresponding contractions with $\Gamma D_8$ are $36i\{C_\alpha,K_8\}$ and $20i\{C_\alpha,K_8\}$. Their weighted sum in (2) vanishes because $5\cdot36-9\cdot20=0$.

Here is a finite representation derivation of the coefficients in (6). The spinor representation occurs four times in the odd part of $\operatorname{End}(S_{256})$, from the maps between $128$ and each of $44,84$ in the two directions. The four nonzero covariant families $C_\alpha$, $\iota_\alpha K_8$, $\{C_\alpha,K_8\}$, and $\Gamma C_\alpha$ occupy degrees one, seven, nine, and fifteen. They exhaust these copies. Hence the covariant families on the left of (6), which can have only degrees five and seven, must be proportional to $\iota_\alpha K_8$.

Their constants are fixed by Hilbert--Schmidt contraction. The explicit branch matrices in [the preceding note, equation (37)](ground-polarization-ward.md) give

$$
\begin{aligned}
\|K_8\|_{\rm HS}^2&=29568,\qquad
\sum_\alpha\|\iota_\alpha K_8\|_{\rm HS}^2=8\|K_8\|_{\rm HS}^2,\\
\sum_{|I|=2}\|D_{8,I}\|_{\rm HS}^2&=576\|K_8\|_{\rm HS}^2,\\
\sum_{|I|=3}\|D_{8,I}\|_{\rm HS}^2&=320\|K_8\|_{\rm HS}^2.
\end{aligned}
\tag{8}
$$

Pairing either left side of (6) with $\iota_\alpha K_8$ and summing over $\alpha$ gives $i\sum_I\|D_{8,I}\|_{\rm HS}^2$: only the exterior-contraction part of $C_\beta\iota_\alpha K_8$ contributes to its degree-six pairing. Dividing by the first-line norm in (8) gives $72i$ and $40i$.

Equation (5) is an identity of multiplication matrices. It does not imply $\mathfrak C_{\chi,10}=0$. In (3), the charge acts on $\chi C_\beta\Omega$ before the Clifford matrices are summed; a Clifford contraction cannot be moved through that differential operator without the commutator terms.

## Ward attempt and remaining source

The covariant odd multipliers $\{C_\alpha,K_8\}$ and $i[C_\alpha,K_8]$ provide natural compactly supported charge tests. Expanding their Ward identities requires keeping the first-order terms. There is a useful exact way to see the issue. In the actual Clifford decomposition

$$
\widetilde Q_\alpha
=\sum_\beta C_\beta D_{\alpha\beta}
+\Gamma T_\alpha+\mathcal E_\alpha,
\qquad
\|\mathcal E_\alpha\|\leq2752/r,
\tag{9}
$$

the coefficients $D_{\alpha\beta},T_\alpha$ commute with the radial Clifford matrices. If $B$ is an odd radial Clifford multiplier with constant abstract coefficients, then on the actual zero state,

$$
\boxed{
[\widetilde Q_\alpha,B]\Phi
=\sum_\beta\{C_\beta,B\}D_{\alpha\beta}\Phi
+\{\mathcal E_\alpha,B\}\Phi.
}
\tag{10}
$$

Indeed, before using the zero equation the left side contains $\sum_\beta[C_\beta,B]D_{\alpha\beta}\Phi+2\Gamma BT_\alpha\Phi+[\mathcal E_\alpha,B]\Phi$. Substituting $\Gamma T_\alpha\Phi=-\sum_\beta C_\beta D_{\alpha\beta}\Phi-\mathcal E_\alpha\Phi$ gives (10). Scalar cutoff commutators must additionally be retained for a cutoff test.

For the degree-nine family $B=\{C_\alpha,K_8\}$, the anticommutator in (10) has Clifford degree eight. Thus eliminating the actual normal charge term changes the apparent degree-ten commutator response into a contraction response. Dropping that normal term would incorrectly create an additional independent Ward constraint. The contraction-kernel identity (5) by itself supplies no sign for the real pairing (3).

## Absorption limit

The positive norm identity from the preceding note gives

$$
|\mathfrak C_\chi|\leq C_{\rm pol}cs,\qquad
s=\sqrt2\|\chi\mathscr T\Omega+\chi'\Omega/2\|.
\tag{11}
$$

A bound $s\leq C(\mathcal L_\chi+b+c)$ with rank-independent $C$, where $\mathcal L_\chi$ is the full selected leading norm, would make this cross term absorbable by Young's inequality. The [actual radial completion](selected-radial-form.md#quantitative-residual) presently retains a different remainder: after controlling its cubic normal part, the available derivative estimate still contains $\|\chi\mathcal F\Phi/r\|$, with only a coefficient bound $\|\mathcal F\|\leq72+288(N^2-1)$ available. Kernel exclusion alone does not remove that term.

Using that coefficient estimate in (11) introduces a contribution of order $(N^2-1)c^2$. On a fixed natural-radius annulus its ratio to $m=\|\chi\Omega\|^2$ is of order $N^{1/3}$. It therefore does not provide the required rank-independent absorption remainder. An actual-state bound for the relevant fermion remainder, including its cubic shift, would be needed.

The specific unresolved response remains

$$
\frac32\langle\chi^2[
F_2+\mathcal P(F_2)-2F_{\rm rad}]\rangle_\Omega
+\mathfrak C_\chi,
\tag{12}
$$

with (3) and (5) isolating its degree-ten cross correlation. No nonpositive form or upper bound of order $N^{-1}$ for (12) has been established. The new contraction kernel narrows the algebraic target without replacing the actual-ground expectation by a full-fiber coefficient estimate.
