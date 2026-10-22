# Full child-kernel observation

## Result

The previously constructed binary amplitude pairing extends to an ordinary Hilbert-space operator between the **complete** physical zero-mode kernels at adjacent ranks. It has a concrete positive observation form: the rescaled probability of the actual projection onto the full cutoff child kernel converges in operator norm to the amplitude Gram operator.

Write

$$
\mathcal K_n=\ker H_n,\qquad \Pi_n=\mathbf1_{\{0\}}(H_n),\qquad M=N-1.
\tag{1}
$$

At each fixed rank these kernels are finite dimensional, as follows below from the accepted exterior estimate. No uniqueness, prescribed kernel dimension, or selection of one child vector is required. There is a bounded linear map

$$
\mathsf A_N:\mathcal K_N\longrightarrow\mathcal K_M,
\qquad
\langle\Omega,\mathsf A_N\Psi\rangle
=\mathscr A_N(\Omega,\Psi),
\tag{2}
$$

where the right side is the existing sesquilinear pairing of [the strong channel note](binary-weak-channel-asymptotic.md), with the inner product conjugate-linear in its first slot.

Let $\mathsf B_R$ be the actual full-child exterior observation operator constructed below. For every fixed $9<q<19/2$ allowed by the strong interface,

$$
\boxed{
\left\|9R^9\mathsf B_R-\mathsf A_N^*\mathsf A_N\right\|_{\mathcal K_N\to\mathcal K_N}
=o\left(R^{-(q-9)/2}\right).
}
\tag{3}
$$

This gives uniform quantitative observation on $(\ker\mathsf A_N)^\perp$ when that space is nonzero. It does not prove that $\mathsf A_N$ is nonzero or injective. The complete invisible subspace is characterized by a finite ninth moment of this full-child projection. The identified charge and Hamiltonian responses with moments eleven and thirteen cannot change the limiting amplitude operator.

The new steps are the whole-kernel physical projection, its operator convergence, and an actual projected growing-test construction of $\mathsf A_N^*$. The established one-derivative interface, strong asymptotic and quadratic primitive are used at their stated interfaces, without another Dirac reconstruction or re-audit.

## Uniform zero-mode moment

The input in equation (5) of [the ground-measure note](ground-measure.md) is an exterior **operator** estimate. Its radius $R_{n,c}$ depends on the fixed rank and coefficient $c$, not on a chosen zero vector. The multiplier argument in equations (6)–(7) of that note uses only the common zero equation and normalization. Restoring the norm gives, for every $\Psi\in\mathcal K_n$ and $0<p<5$,

$$
\|\,|X|^{p/2}\Psi\|^2
\le (2R)^p\left[1+\frac{64}{(5-p)^2}\right]\|\Psi\|^2,
\qquad
R>R_{n,(p+5)/(4\sqrt2)}.
\tag{4}
$$

Consequently

$$
\boxed{
\|\langle X\rangle^{p/2}\Psi\|
\le C_{n,p}\|\Psi\|\quad(\Psi\in\mathcal K_n),
\qquad 0<p<5.
}
\tag{5}
$$

Uniqueness of a zero mode is not used in this extension of that argument. In particular the weighted zero spaces used for the earlier pairing equal the full kernels as sets, and their weighted and unweighted norms are equivalent at fixed rank. Equation (5), rather than a kernel-dimension assumption, justifies replacing the weighted anti-dual by the ordinary Hilbert dual in (2).

There is also a compactness consequence. The unit ball of $\mathcal K_n$ has the uniform tail bound $C_{n,p}^2R^{-p}$. On every fixed ordinary coordinate ball, insert a smooth compact scalar cutoff $\zeta$. The zero-mode IMS identity bounds $q_n[\zeta\Psi]$ uniformly on that unit ball. The matrix potential is bounded below on the cutoff support, so this also gives a uniform local ordinary $H^1$ bound. Rellich compactness applies in the finite-dimensional coordinate and fermion space; the physical gauge-invariant subspace is closed. Combining local compactness with the uniform tail bound makes the entire unit ball compact in $L^2$. Thus

$$
\boxed{\dim\mathcal K_n<\infty.}
\tag{6}
$$

The rank-one child has a one-dimensional trivial kernel, so the same statements apply when $N=2$. No spectral gap above zero is inferred. None of the constants in (4)–(6), or the dimensions themselves, is asserted to be uniform in rank.

## Physical projection onto the whole child kernel

Use the same intrinsic coordinates, physical density unitary, full relative module $\mathcal F_{\mathrm{rel}}$, and global normalized fast column $J_{\mathrm{ref}}$ as in [the common-target construction](binary-intrinsic-channel-gluing.md). Let $\mathsf R_{\mathrm{tube}}$ denote restriction to that physical tube followed by its unitary coordinate identification. A binary double cover, when required, carries its unitary normalized pullback and the physical Weyl condition. All integrals below use that same normalization; no covering multiplicity is added to a probability.

The reference column is normalized in each fast fiber, including its physical fast cutoff, and tensors the complete slow Clifford module. Put

$$
\begin{aligned}
L(C)&=\delta_N|C|,\qquad
\mathsf U_C=e^{i|c|^{-3}A(c/|c|)},\\
V(C)&=J_{\mathrm{ref}}(C)\mathsf U_C\chi(U/L(C))\Pi_M,
\end{aligned}
\tag{7}
$$

as a map from $\mathcal K_M\otimes\mathcal F_{\mathrm{rel}}$ to the actual child-fast fiber. The child projection and operators in (7) are tensored with the identity on the relative module when needed. The order is the original physical order; the dilation is not moved through the cutoff.

The Gram operator is exactly

$$
G(C)=V(C)^*V(C)
=\left.\Pi_M\chi(U/L(C))^2\Pi_M\right|_{\mathcal K_M}
\otimes I_{\mathrm{rel}}.
\tag{8}
$$

Choose any $4<p_c<5$. Equation (5) and the support of $1-\chi^2$ give

$$
0\le I-G(C)\le C_{M,p_c}|C|^{-p_c}I.
\tag{9}
$$

Hence one common sufficiently large $R_0$ works for every child vector. For $|C|>R_0$, define

$$
\boxed{
E(C)=V(C)G(C)^{-1/2},\qquad
E(C)^*E(C)=I,\qquad
\mathsf P(C)=E(C)E(C)^*.
}
\tag{10}
$$

This is an exact fiber isometry and an exact orthogonal projection onto the full physical cutoff child-kernel image. It is basis independent. Normalizing each child vector separately would not yield such a linear isometry because cutoff child vectors need not remain mutually orthogonal. The inverse square root in (10) corrects their complete Gram matrix. Equation (9) also gives $\|G^{-1/2}-I\|\le C|C|^{-p_c}$.

For a parent vector, define its whole-child coefficient

$$
e_\Psi(C)=E(C)^*(\mathsf R_{\mathrm{tube}}\Psi)(C)
\in\mathcal K_M\otimes\mathcal F_{\mathrm{rel}}.
\tag{11}
$$

Its exterior squared norm is an actual projected probability. More formally, with $\mathsf E^*$ the direct-integral operator associated with $E(C)^*$, set

$$
\begin{aligned}
\mathsf O_R&=\mathbf1_{\{|C|>R\}}\mathsf E^*
\mathsf R_{\mathrm{tube}}\big|_{\mathcal K_N},\\
\mathsf B_R&=\mathsf O_R^*\mathsf O_R,\\
\langle\Psi,\mathsf B_R\Psi\rangle
&=\int_{|C|>R}\|e_\Psi(C)\|^2\,dC,
\qquad 0\le\mathsf B_R\le I_{\mathcal K_N}.
\end{aligned}
\tag{12}
$$

This operation retains all child zero modes and every relative Clifford component. It does not project away the complementary child continuum in the parent equation, assert that the chosen tube covers the parent, or combine overlapping physical channels as if their probabilities were disjoint.

## Uniform Hilbert-valued asymptotic

Fix orthonormal bases of the finite-dimensional parent and child kernels only for this proof. Each matrix coefficient of $V^*\mathsf R_{\mathrm{tube}}$ is the unnormalized linear channel coefficient used for the pairing in the strong channel note. Its scalar child normalization differs from one by $O(|C|^{-p_c})$. The previous normalized strong asymptotic therefore also holds for this unnormalized coefficient: its difference has a weighted $L^2$ moment of order $p_0+2p_c>q$.

For the chosen $9<q<19/2$, choose the allowed parameters $4<p_0<5$, $2<s<9/4$ with $q\le p_0+2s$. Apply the established strong result to the finite list of basis pairs and sum. Multiplication by $G^{-1/2}$ does not change the leading coefficient, by (9); its additional term also has a finite $q$th moment. Thus there is a bounded linear remainder map

$$
\begin{aligned}
W_q:\mathcal K_N&\longrightarrow
L^2\bigl(\{|C|>R_0\},|C|^q\,dC;
\mathcal K_M\otimes\mathcal F_{\mathrm{rel}}\bigr),\\
e_\Psi(C)&=|C|^{-9}(\mathsf A_N\Psi)\otimes Y_*(C/|C|)
+(W_q\Psi)(C),
\qquad \|Y_*\|_{L^2(S^8)}=1.
\end{aligned}
\tag{13}
$$

The operator and identity are independent of the auxiliary bases. Taking a finite basis of the domain also proves uniform tail convergence:

$$
\varepsilon_q(R):=
\left\|\mathbf1_{\{|C|>R\}}|C|^{q/2}W_q\right\|_{\mathrm{op}}
\longrightarrow0.
\tag{14}
$$

This step does not presume that a pointwise scalar asymptotic can be summed over an uncontrolled infinite child basis. The prior uniform moments and compactness justify the finite sum first.

Let $\mathsf F_R\Psi=\mathbf1_{\{|C|>R\}}|C|^{-9}(\mathsf A_N\Psi)\otimes Y_*$. Then

$$
\mathsf F_R^*\mathsf F_R
=\frac{\mathsf A_N^*\mathsf A_N}{9R^9},
\qquad
\|\mathsf O_R-\mathsf F_R\|
\le R^{-q/2}\varepsilon_q(R).
\tag{15}
$$

Expanding the two Gram operators gives the explicit estimate

$$
\left\|9R^9\mathsf B_R-\mathsf A_N^*\mathsf A_N\right\|
\le6\|\mathsf A_N\|\varepsilon_q(R)R^{-(q-9)/2}
+9\varepsilon_q(R)^2R^{-(q-9)}.
\tag{16}
$$

This proves (3). In particular the eigenvalues of $9R^9\mathsf B_R$, with multiplicity, converge to the squared singular values of $\mathsf A_N$. Every rate exponent strictly below $1/4$ is available. The endpoint and rank-uniform rates remain unproved.

## Observation and invisible subspace

Put $\mathcal V_N=(\ker\mathsf A_N)^\perp$. If $\mathcal V_N\ne\{0\}$, let $\sigma_N>0$ be the smallest nonzero singular value of $\mathsf A_N$. For each $0<\eta<1$, there is a fixed-rank radius after which

$$
\boxed{
\frac{1-\eta}{9R^9}\|\mathsf A_N\Psi\|^2
\le\langle\Psi,\mathsf B_R\Psi\rangle
\le\frac{1+\eta}{9R^9}\|\mathsf A_N\Psi\|^2,
\qquad\Psi\in\mathcal V_N.
}
\tag{17}
$$

In particular the lower bound is at least $(1-\eta)\sigma_N^2\|\Psi\|^2/(9R^9)$. For a general parent vector the valid uniform version keeps the absolute error:

$$
9R^9\langle\Psi,\mathsf B_R\Psi\rangle
\ge \sigma_N^2\operatorname{dist}(\Psi,\ker\mathsf A_N)^2
-o(R^{-(q-9)/2})\|\Psi\|^2.
\tag{18}
$$

There is no lower bound for all parent zero modes unless injectivity is established separately. If $\mathsf A_N=0$, (17) is empty and no positive singular value is assigned.

Equation (13) also promotes the scalar ninth-moment law to an operator law. Define the bounded finite-radius operator by its quadratic form

$$
\langle\Psi,\mathsf M_9(T)\Psi\rangle
=\int_{R_0<|C|<T}|C|^9\|e_\Psi(C)\|^2\,dC.
\tag{19}
$$

The cross term and squared-remainder term converge in operator norm, using $q>9$ and (14). There is a finite self-adjoint operator $\mathsf C_{R_0}$ such that

$$
\boxed{
\mathsf M_9(T)
=\log(T/R_0)\mathsf A_N^*\mathsf A_N
+\mathsf C_{R_0}
+o(T^{-(q-9)/2})
}
\tag{20}
$$

in operator norm. Consequently

$$
\boxed{
\Psi\in\ker\mathsf A_N
\quad\Longleftrightarrow\quad
\int_{|C|>R_0}|C|^9\|e_\Psi(C)\|^2\,dC<\infty.
}
\tag{21}
$$

On this invisible subspace the stronger $q$th moment is uniformly bounded and

$$
\left\|\mathsf O_R\big|_{\ker\mathsf A_N}\right\|^2
=o(R^{-q}).
\tag{22}
$$

The full-child condition in (21) is stronger than vanishing against a selected child vector. It still does not control other binary or multi-cluster channels, child-continuum components, or parent mass outside this tube.

There is a necessary dimension condition for any proposed injectivity theorem:

$$
\dim\ker\mathsf A_N
\ge\max(0,\dim\mathcal K_N-\dim\mathcal K_M).
\tag{23}
$$

The equivariance and parity rules of the previous pairing become $\mathsf A_NU_N(g)=U_M(g)\mathsf A_N$ and $\mathsf A_N\Gamma_N=\Gamma_M\mathsf A_N$. Thus (23) also holds separately on each common representation and parity block, with any unmatched parent block necessarily invisible. No such unmatched block or kernel-dimension inequality is asserted to occur in the actual model.

## Actual growing-test dual

The amplitude adjoint has a concrete construction from physical compact shell tests. Put $Z(C)=|C|^2Y_*(C/|C|)$ and take the same radial smoothing cutoff as in [the smoothed-amplitude note](binary-smoothed-channel-amplitude.md). Define

$$
k_R(C)=-\frac1{11}[\Delta_C,\chi(|C|/R)]Z(C),
\qquad
\mathsf T_R\Omega
=\mathsf R_{\mathrm{tube}}^*
\bigl[V(C)(\Omega\otimes k_R(C))\bigr].
\tag{24}
$$

For each finite $R$, this is an actual physical $L^2$ test vector supported in a center shell, with the original child and fast cutoffs. It is not declared to lie in a global charge domain merely from its $L^2$ definition. Its pairing with a parent zero vector is exactly the unnormalized smoothed flux:

$$
\langle\mathsf T_R\Omega,\Psi\rangle
=\mathscr A_{N,R}(\Omega,\Psi).
\tag{25}
$$

The established flux convergence, applied to the finite parent and child bases, gives

$$
\boxed{
\Pi_N\mathsf T_R\longrightarrow\mathsf A_N^*
\quad\text{in operator norm }\mathcal K_M\to\mathcal K_N.
}
\tag{26}
$$

The original weak interface permits a rate $o(R^{-\delta})$ for every $0<\delta<1/2$ in (26). The unprojected test has norm $O(R^{9/2})$; no convergence of $\mathsf T_R$ itself is claimed. The inverse-square-root Gram normalization could also be used in (24), since its difference has vanishing flux, but the raw $V$ keeps the exact earlier linear pairing.

Equation (26) identifies a growing-test limit inside the actual parent zero kernel. It does not construct a global growing solution of the coupled BFSS equations or prove that its zero-mode projection is nonzero. In particular,

$$
(\Pi_N\mathsf T_R)^*(\Pi_N\mathsf T_R)
\longrightarrow\mathsf A_N\mathsf A_N^*
\tag{27}
$$

is positive but can vanish. Positivity alone has not removed the inner-boundary kernel.

## Why the quadratic primitive does not close injectivity

For the actual quadratic primitive in [the threshold-response note](binary-quadratic-threshold-primitive.md), write $P_+=1-\Pi_M$ and $v_B=P_+(f_B\Omega)$. Its proved factorizations are

$$
A_B\Omega=iHv_B,\qquad
Q_\alpha A_B\Omega=iS_\alpha H^{3/2}v_B,\qquad
HA_B\Omega=iH^2v_B.
\tag{28}
$$

Every displayed source lies in the positive child spectral subspace. The response $(H+K_C)^{-1}H^aF$, with $P_+F=F$, remains there. The component $\Pi_M f_B\Omega$ is killed by $H$ and absent from all these sources. Adding any child zero vector to a primitive changes none of them. Thus the primitive is determined only modulo the very zero-mode space seen by the boundary-amplitude map.

There is a second obstruction independent of a choice of child frame. The proved charge and Hamiltonian responses have finite center moments eleven and thirteen. First multiply such a full-child response by the existing physical child cutoff $\chi(U/L(C))$, then embed it through the normalized fast column and take the actual full-child projection (10). Every map is now defined on the actual tube and is a contraction at each center. Hence its projected coefficient retains the corresponding moment above nine and contributes zero to the leading amplitude in (13). In the undressed canonical child frame, before inserting the physical cutoff, its projection is already exactly zero because $\Pi_M b=0$; the moment argument also handles the physical moving cutoff and dilation. Removing or adding these identified response vectors therefore cannot change the leading amplitude operator. Their remainders in the complete parent reduction still require their own estimates.

Finally, positivity of a return operator $\mathsf S$ controls $\langle a,\mathsf S a\rangle$. A growing-test source identity contains $\langle Z,\mathsf S a\rangle$, with $Z$ different from $a$, and has no resulting sign. The positive static Gram form of the child source is not a positive lower bound for either $\mathsf A_N^*\mathsf A_N$ or the inner-boundary contribution. The source note also retains the companion diagonal term for the unitarily conjugated child family, so its virtual return cannot be isolated as a new physical attractive scalar term.

The remaining concrete question is whether the actual operator $\mathsf A_N$ has a nontrivial invisible subspace, and whether other controlled channels remove it. Equations (3), (17), (20), and (26) turn that question into a finite-dimensional, physically defined observation problem at each fixed rank. They do not decide its answer or the original positive point-spectrum existence problem.

## Provenance

The unit entry was reread in full for batch 76. The forum is closed, there is no partner, and no other unit or `AGENTS2.md` was read. The Markdown style skill is applied. The accepted exterior estimate and its moment argument supply (4); the established common target, full sesquilinear pairing and strong asymptotic are used without re-audit. The parent lead independently identified the same whole-kernel Gram construction before drafting and assigned this note. A focused helper identified the primitive quotient and positive-return obstruction. Only this new owned note is written; no historical note, shared metadata or commit is changed. The new conclusions remain pending independent review.
