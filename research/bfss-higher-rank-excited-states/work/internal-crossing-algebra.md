# Internal crossing algebra

Date: 2026-10-14. Status: finite-fiber algebraic deduction, pending independent review. This note proves a two-step observability identity for the collinear Cartan–root Yukawa operator and the decorated triangle-to-double-pair derivative. It does not prove a propagation reduction, radiation positivity, or a BFSS spectral conclusion.

The unit [ENTRY.md](../ENTRY.md) was reread in full. The normalization and the underlying Hamiltonian calculation are those of [the triangle–pair transition](triangle-pair-transition.md). The complete splitting tensors below use [the decorated Yukawa vertex](decorated-yukawa-vertex.md), developed in the same research batch. All tensor products of fast fermion factors are graded, and the complete Cartan Clifford module is retained.

## Result

Let $a,b>0$, $s=a+b$, and let the real unit transverse bend be $u$. Define

$$
\lambda=\frac{s^3}{2a^3b^3},
\qquad c=\frac ab+\frac ba+1.
\tag{1}
$$

Each oriented one-quantum root fiber is $U_\pm=8_B\oplus8_{F,\pm}$. The two chiralities correspond to the two orientations of the collinear root. The actual first bend derivative gives even splitting maps

$$
K_\pm:U_\pm\longrightarrow W_\pm:=U_\pm\widehat\otimes U_\pm,
\qquad K_\pm^*K_\pm=\lambda I.
\tag{2}
$$

The common positive scale $hz$ has been removed from $K_\pm$. Let $L_D$ be the corresponding derivative from both triangle orientations into the double-short-pair occupation, and let $Y_T$ be the actual collinear resonant Cartan–root Yukawa operator on the two triangle occupations. Then

$$
\boxed{
\|L_DY_T\psi\|^2=\frac{4\lambda c}{s}\|\psi\|^2
\quad\text{for every }\psi\in\ker L_D.
}
\tag{3}
$$

In particular $\ker L_D\cap\ker(L_DY_T)=0$. This includes every fast Bose/Fermi decoration and every Cartan Clifford vector, at $a=b$ as well as $a\ne b$. No nonzero subspace of $\ker L_D$ is invariant under $Y_T$.

If $L$ denotes the derivative into all other resonant occupations, then $\ker L\subseteq\ker L_D$, so (3) also proves $\ker L\cap\ker(LY_T)=0$. Thus the result does not require the long-pair output to be the only additional derivative output.

## Root Clifford generator

Fix one orientation, write its fast fermion chirality as $S$, and denote the opposite chirality by $S'$. A real Spin(8) triality tensor has matrices $\sigma_i:S'\to S$, $i=1,\ldots,8$. Define the real matrices

$$
(G_A)_{\mu i}=(\sigma_i)_{\mu A},
\qquad
q_A=i\begin{pmatrix}0&-G_A^t\\G_A&0\end{pmatrix},
\qquad A=1,\ldots,8.
\tag{4}
$$

The triality identity implies

$$
q_A^*=q_A,
\qquad \{q_A,q_B\}=2\delta_{AB}I,
\qquad \{q_A,P\}=0,
\qquad P=\operatorname{diag}(I_8,-I_8).
\tag{5}
$$

In creation-annihilation notation, $q_A=i(F^\dagger G_AB-B^\dagger G_A^tF)$ on the one-quantum fiber. Formula (15) of the transition note is therefore exactly

$$
Y_e=\frac{i}{\sqrt{2r_e}}\sum_Aq_A\eta_{e,A}.
\tag{6}
$$

Here $\eta_e$ is the oriented Cartan difference restricted to $S'$. The root generator and Cartan generator anticommute in the full graded module. Thus $iq_A\eta_{e,A}$ is Hermitian. Replacing the Cartan operator by an expectation value would destroy this algebra.

For a positively oriented chain of short roots $e_1,e_2$ and long root $e_0=e_1+e_2$, use $r_{e_1}=a$, $r_{e_2}=b$, $r_{e_0}=s$. Their Cartan generators obey

$$
\eta_0=\eta_1+\eta_2,
\qquad
\{\eta_{j,A},\eta_{j,B}\}=2\delta_{AB},
\qquad
\{\eta_{1,A},\eta_{2,B}\}=-\delta_{AB}.
\tag{7}
$$

The last identity is the inner product $-1$ of adjacent $A_2$ roots in the trace metric. All identities hold for the reversed chain too, with its corresponding spinor chirality.

## Splitting tensor

For clarity the actual tensor used in (2) is recorded here. Take the canonical short-root order $U_{21}\widehat\otimes U_{32}$ for source $U_{31}$; the reversed orientation has the same formulas on the other spinor chirality. Put

$$
d=\frac12\left(\frac1a-\frac1b\right),
\qquad q=\frac12\left(\frac1a+\frac1b\right),
\qquad \gamma(u)\gamma(v)\big|_S
=\sigma(u)\sigma(v)^t.
$$

For bosonic source $w$,

$$
\begin{aligned}
(K_{BB}w)_{ij}
&=\frac{-\delta_{ij}(u\cdot w)+(s/a)u_iw_j+(s/b)u_jw_i}{\sqrt{2abs}},\\
K_{FF}w
&=\frac{-d(u\cdot w)I-q\gamma^{u,w_\perp}|_S}{\sqrt{2s}}.
\end{aligned}
\tag{8}
$$

The $FF$ order in (8) is first short root before second short root. The fermion ordering opposite to this convention changes the displayed tensor by its graded interchange, not its physical map. For fermionic source $\chi$,

$$
\begin{aligned}
(K_{BF}\chi)_{i\nu}
&=\frac1{\sqrt{2a}}
\left[\frac{u_i}{a}I+\frac{\gamma(u)\gamma_i|_S}{2b}\right]_{\nu\chi},\\
(K_{FB}\chi)_{\mu j}
&=\frac1{\sqrt{2b}}
\left[\frac{u_j}{b}I+\frac{\gamma(u)\gamma_j|_S}{2a}\right]_{\mu\chi}.
\end{aligned}
\tag{9}
$$

The scalar terms in (9) include the longitudinal gauge-spin contribution. Omitting them gives the wrong Ward identity. All matrices in (8)–(9) are real in a real gamma basis.

The Clifford relation and direct substitution of (8)–(9) give the exact identities

$$
\boxed{
\left(\sqrt a\,q_A^{(1)}+\sqrt b\,q_A^{(2)}\right)K
=\sqrt s\,Kq_A,
\qquad K^*K=\lambda I.
}
\tag{10}
$$

The lifted generators are $q_A^{(1)}=q_A\otimes I$ and $q_A^{(2)}=P\otimes q_A$. They anticommute across the two factors. Equation (10) is a Ward identity for the actual derivative tensor, not an assumption inferred from its dimension or from its bosonic restriction. It may be checked in the four $BB$, $BF$, $FB$, and $FF$ blocks using the triality identities defining (5). The [integer-arithmetic certificate](decorated-yukawa-vertex.py) clears the square roots and denominators and verifies these homogeneous polynomial identities exactly in both chiralities and all eight generator components; its interpolation argument extends the finite checks to every $a,b>0$.

## Relative generator

Define the collective and relative Clifford generators on $W$ by

$$
Q_A=\frac{\sqrt a\,q_A^{(1)}+\sqrt b\,q_A^{(2)}}{\sqrt s},
\qquad
R_A=\frac{\sqrt b\,q_A^{(1)}-\sqrt a\,q_A^{(2)}}{\sqrt s}.
\tag{11}
$$

They satisfy

$$
\{Q_A,Q_B\}=\{R_A,R_B\}=2\delta_{AB}I,
\qquad \{Q_A,R_B\}=0,
\qquad Q_AK=Kq_A.
\tag{12}
$$

Two useful compressions follow without decomposing the 256-dimensional target into irreducible Spin(8) representations:

$$
\boxed{K^*R_AK=0,\qquad K^*R_AR_BK=\lambda\delta_{AB}I.}
\tag{13}
$$

For the first identity, $K^*R_AK$ anticommutes with all eight irreducible source Clifford generators. Consequently it is a scalar multiple of the source parity $P$. But $K$ is even and $R_A$ is odd, so the compression is odd, whereas $P$ is even. It must vanish.

For the second identity, $K^*R_AR_BK$ commutes with every source $q_C$, so Schur's lemma makes it scalar. If $A=B$, it equals $K^*K=\lambda I$. If $A\ne B$, the matrices $R_A,R_B$ are imaginary and antisymmetric in the real basis of (4); their product is real and antisymmetric because they anticommute. Since $K$ is real, the compression is real and antisymmetric too. A scalar identity matrix with that property is zero. This proof uses the physical real bend direction in (8)–(9).

## Internal defect

Let $Y_W=Y_{e_1}+Y_{e_2}$ and $Y_U=Y_{e_0}$, acting on the complete fast–Cartan space. Equations (6)–(12) give

$$
\begin{aligned}
J:=Y_WK-KY_U
&=\frac{i}{\sqrt{2s}}\sum_A R_AK\,\zeta_A,\\
\zeta_A&=\sqrt{\frac ba}\,\eta_{1,A}
-\sqrt{\frac ab}\,\eta_{2,A}.
\end{aligned}
\tag{14}
$$

The collective Cartan term cancels because $\eta_0=\eta_1+\eta_2$. By (7),

$$
\{\zeta_A,\zeta_B\}=2c\delta_{AB}I.
\tag{15}
$$

The compressions (13) now yield

$$
\boxed{
K^*J=0,
\qquad
J^*J=\frac{\lambda}{2s}\sum_A\zeta_A^2
=\frac{4\lambda c}{s}I.
}
\tag{16}
$$

Thus the short-root internal evolution fails to intertwine $K$ with long-root internal evolution by an injective map into $(\operatorname{Ran}K)^\perp$. This conclusion is stronger than showing a selected bosonic vector acquires a fermion. It includes arbitrary entanglement of the source excitation and all Cartan variables.

## Triangle cancellation

Use the canonical factorization

$$
T_+=W_+\widehat\otimes U_-,
\qquad T_-=U_+\widehat\otimes W_-,
\qquad D=W_+\widehat\otimes W_-.
$$

Then, with consistent physical fermion ordering, the double-short-pair derivative is

$$
L_D(A,B)=(I\otimes K_-)A+(K_+\otimes I)B.
\tag{17}
$$

An overall relative phase convention can be absorbed into the second summand throughout. Since both $K_\pm$ are injective, the complete cancellation kernel consists precisely of

$$
\psi_C=\bigl((K_+\otimes I)C,-(I\otimes K_-)C\bigr),
\quad C\in U_+\widehat\otimes U_-\widehat\otimes\mathcal F_C,
\quad \|\psi_C\|^2=2\lambda\|C\|^2.
\tag{18}
$$

Here $\mathcal F_C$ is the Cartan Clifford module. The fast kernel dimension is 256 before tensoring that module. The formula follows from

$$
(W_+\otimes\operatorname{Ran}K_-)
\cap(\operatorname{Ran}K_+\otimes W_-)
=\operatorname{Ran}K_+\otimes\operatorname{Ran}K_-.
$$

On the target set $Y_D=Y_{W_+}+Y_{W_-}$, and on the two source summands set $Y_T=Y_{W_+}+Y_{U_-}$ and $Y_T=Y_{U_+}+Y_{W_-}$ respectively. The maps $K_\pm$ are even and act trivially on Cartan variables, so spectator Yukawa terms commute through them. Using $L_D\psi_C=0$ and (14),

$$
L_DY_T\psi_C
=(J_+\otimes K_-)C-(K_+\otimes J_-)C.
\tag{19}
$$

The first term belongs to $(\operatorname{Ran}K_+)^\perp\otimes\operatorname{Ran}K_-$; the second belongs to $\operatorname{Ran}K_+\otimes(\operatorname{Ran}K_-)^\perp$. They are orthogonal, including for entangled Cartan vectors. Equations (2) and (16) give

$$
\|L_DY_T\psi_C\|^2
=2\lambda\frac{4\lambda c}{s}\|C\|^2
=\frac{4\lambda c}{s}\|\psi_C\|^2,
$$

which proves (3). The coefficient is $2s^2(a^2+ab+b^2)/(a^4b^4)>0$; at $a=b=1$ it is exactly $24$.

## Scope

The exact input is the actual splitting tensor and the actual collinear Cartan–root Yukawa term. The conclusion rules out a nonzero derivative-dark triangle subspace invariant under this Yukawa operator alone. It is a finite-fiber two-step statement. It does not identify the full transport generator with $Y_T$, and an added connection or other internal term could alter $L_DA_T$ for a total generator $A_T$. A separate derivation must establish the relevant transport generator and control the time-dependent crossing before using (3) in a radiation argument.

The algebra leaves the physical rotation/parity selection unresolved. Restricting (3) to vectors of a physical sector does not weaken its positive constant when that restriction is defined, but constructing the sector-dependent global packet and its radiation map remains necessary.
