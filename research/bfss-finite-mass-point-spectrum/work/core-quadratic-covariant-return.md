# Covariant return in the quadratic slice

## Result

The actual minimal complementary charge has exponentially small shifted cokernel on every buffered quadratic-slice source. This supplies the native domain argument missing from the preceding [returned-metric construction](core-quadratic-returned-metric.md). It closes that construction's entire Moore–Penrose range defect, proves interior reciprocity, and permits its second returned coefficient to be replaced by a positive square-inverse metric with an exponentially small error. No self-adjoint realization of the complementary charge is substituted for its inherited minimal domain.

There is also a new relative parity estimate for the actual squared complementary charge. It bounds the part of the even-even static return passing through the fast-odd normal charge by $O(\sqrt h/s)$, whose square is $O(N^{-3})$. This improves that return but remains above the original mass scale $h^{5/3}\asymp N^{-10/3}$. The actual covariant transport return has no proved bound at that scale. Thus the new domain and parity results do not by themselves improve the complete canonical comparison to mass order.

Use the accepted notation

$$
h=(N^2-1)^{-1},\qquad
s=\sqrt{(N^2-1)/N},\qquad
\lambda=hs,\qquad \varepsilon=h/s,\qquad
m=2k\ell,\qquad k\le K,
\tag{1}
$$

and the normal collar $r_0=C_0s^{-3/2}$. All observation, radius, selected-symbol and Slater-graph buffers, and the peeled rank bound, are fixed. The spinor label is fixed during slow differentiation. The exact density, complete Gauss connection, graph Spin rotation and residual physical space are retained throughout.

Write $D=\mathcal U_vQ_v\mathcal U_v^{-1}$, and let $J$ be the normalized equivariant modified vacuum with a smooth, even, block-invariant cutoff compactly inside the larger collar $|t|<Lr_0$. Set $P=JJ^*$ and $Q=1-P$. The cut vacuum is even for fast fermion parity $\Gamma$. Its cutoff error is $O(e^{-cN})$, as already established in the accepted buffered construction.

The following inputs from that construction are used at their stated scope:

$$
\begin{gathered}
\mathcal V=\mathcal F_Q,\qquad
C=QD|_{\mathcal V},\qquad R=J^*D|_{\mathcal V},\qquad
B=QDJ,\\
\|Cw\|\ge\gamma\|w\|,\qquad
\gamma=c\sqrt\lambda,\qquad
\|Rw\|\le a_N\|Cw\|,\qquad a_N\le Cs^{-1/2}.
\end{gathered}
\tag{2}
$$

Here $\mathcal V$ is the original minimal physical chart domain in the larger collar. It is parity stable. The graph norms of $C$ and the actual charge on $\mathcal V$ are equivalent, and $C$ is closed, densely defined and symmetric. Define

$$
K=C^\dagger,\qquad CK=\Pi,\qquad KC=I\text{ on }\mathcal V,
\qquad \|K\|\le\gamma^{-1},
\tag{3}
$$

where $\Pi$ is the projection onto the closed range of $C$. In particular $K$ is not assumed self-adjoint.

Let $S$ be the global ordinary physical canonical slow charge, $E_\Lambda=1_{[-\Lambda,\Lambda]}(S)$, and let $\chi$ be a smooth invariant slow cutoff with an interior buffer. The actual source is

$$
\mathcal N_\Lambda=B\chi E_\Lambda,\qquad
\beta_N:=\|\mathcal N_\Lambda\|\le C\sqrt h,
\qquad \Lambda<\rho\gamma<\gamma.
\tag{4}
$$

The complete differential column $B$ occurs in (4), including the slow metric. The ordering places the compact multiplier after the nonlocal spectral projection, so the source has interior output support. These are the accepted quadratic estimates, not the stronger canonical floor or special derivative structure of the component-slice branch.

## Interior adjoint domain

For $z\in\mathbb C$ with $|z|<\gamma$, put

$$
\Pi_z=\mathbf1_{\ker(C^*-\bar z)}.
\tag{5}
$$

The triangle inequality and (2) give

$$
\|(C-z)w\|\ge(\gamma-|z|)\|w\|,\qquad
I-\Pi_z=\Pi_{\operatorname{Ran}(C-z)}.
\tag{6}
$$

The range in (6) is closed. To use this coercivity on a localized adjoint solution, local minimal-domain membership must first be proved. That step cannot be inferred just from interior support.

Fix $N$ during the following regularization argument. In a local orthonormal fast-bundle frame, $D$ is the actual symmetric first-order matrix differential operator, and $P(b)$ has the smooth compact-fast kernel of the cut vacuum. All coefficients and their required derivatives are bounded on the compact neighborhood in question, with constants allowed to depend on $N$.

Let $M_\tau=M_{b,\tau}M_{t,\tau}$ be self-adjoint convolution in slow and fast variables at the same scale $\tau\downarrow0$. The elementary first-order kernel commutator gives

$$
\|[D,M_\tau]\|_{L^2\to L^2}\le C_N.
\tag{7}
$$

Indeed a coefficient difference of size $O(|x-y|)$ cancels the differentiated mollifier's inverse length scale. The moving projection does not commute with fast convolution and must be treated separately:

$$
[P,M_\tau]=[P,M_{b,\tau}]M_{t,\tau}
+M_{b,\tau}[P,M_{t,\tau}].
\tag{8}
$$

Smoothness of $b\mapsto P(b)$, also as a map from $L^2_t$ into $H^1_t$, gives

$$
\begin{aligned}
\|[P,M_{b,\tau}]\|&\le C_N\tau,\\
\|\nabla_b[P,M_{b,\tau}]\|&\le C_N,\\
\|\nabla_t[P,M_{b,\tau}]\|&\le C_N\tau.
\end{aligned}
\tag{9}
$$

For example, its kernel in $b,b'$ is
$(P(b)-P(b'))\rho_\tau(b-b')$. A slow derivative of the mollifier costs $\tau^{-1}$, canceled by the difference $P(b)-P(b')=O_N(\tau)$. The smooth fast kernel also gives

$$
\|[P,M_{t,\tau}]\|\le C_N\tau,\qquad
\|[P,M_{t,\tau}]\|_{L^2\to H^1_t}\le C_N.
\tag{10}
$$

Thus the factor $\tau^{-1}$ from differentiating $M_{b,\tau}$ in the second term of (8) is canceled as well. Equations (8)–(10) prove

$$
\|D[P,M_\tau]\|+\|[P,M_\tau]D\|\le C_N.
\tag{11}
$$

The second bound follows by formal adjoints on the compact core. Define there
$D_{\rm diag}=PDP+QDQ$. Expanding the two product commutators gives

$$
\|[D_{\rm diag},M_\tau]\|\le C_N.
\tag{12}
$$

For clarity, the terms in this expansion are the bounded compressions of $[D,M_\tau]$ and terms of the forms $[P,M_\tau]D(2P-I)$ and $(2P-I)D[P,M_\tau]$. Therefore (12) does not suppose that $[D,P]$ is zeroth order.

No global fast frame is required. At fixed $N$, take finitely many local frames on the relevant compact slow region and a slow partition $\sum_i\chi_i(b)^2=1$. Replace $M_\tau$ by $\sum_i\chi_iM_{\tau,i}\chi_i$. The partition functions commute with $P$, and their additional commutators with $D_{\rm diag}$ are bounded zeroth-order operators. Each fast convolution uses the entire local fast ball; no fast partition that fails to commute with $P$ is introduced. Average the resulting regularizer over the compact residual block group. Covariance of $D$ and $P$ preserves (12), while the averaged regularizer preserves physical vectors and converges strongly to the identity on the compact support.

Let $f\in\ker(C^*-\bar z)$ and let $\zeta$ be a real invariant compact cutoff satisfying $[\zeta,P]=0$. Adjoint testing on the original complementary core yields

$$
v:=\zeta f\in\operatorname{Dom}C^*,\qquad
C^*v=\bar z v+Q[D,\zeta]f=:g\in L^2.
\tag{13}
$$

For sufficiently small $\tau$, $v_\tau=QM_\tau Qv$ is smooth, physical, complementary and compactly inside the original chart, so $v_\tau\in\mathcal V$. On complementary tests,

$$
[C,QM_\tau Q]=Q[D_{\rm diag},M_\tau]Q,
\qquad
Cv_\tau=QM_\tau Qg+[C,QM_\tau Q]v.
\tag{14}
$$

The right side is bounded in $L^2$ by (12), whereas $v_\tau\to v$ strongly. Any weakly convergent subsequence of $Cv_\tau$, tested on the original core, has limit $g$. The graph of the closed operator $C$ is weakly closed. Consequently

$$
\boxed{
\zeta f\in\mathcal V,\qquad
(C-\bar z)\zeta f=Q[D,\zeta]f.
}
\tag{15}
$$

The accepted compact kinetic graph bound then also supplies local $H^1$ regularity. All $C_N$ above are used only for domain membership at fixed $N$; none will enter the uniform layer estimate.

## Shifted cokernel layer

Suppose the cut vacuum has fast support $|t|\le r_J<Lr_0$, and let $K_\chi$ contain the slow support of $\chi$. The output of $\mathcal N_\Lambda$ is supported in

$$
U_0=K_\chi\times\{|t|\le r_J\}.
\tag{16}
$$

Differentiation of $J\chi E_\Lambda$ does not enlarge either local multiplier's support. The final projection $Q$ adds only the same cut-vacuum fast support.

Choose $B_0=c_1r_0$ smaller than the fast margin and the fixed slow margin. Take nested product cutoffs $\zeta_j(b,t)=\chi_j(b)\theta_j(|t|)$ equal to one on $U_j$, supported in $U_{j+1}$, with successive thickness $\delta$. Use slow Hilbert–Schmidt distance to $K_\chi$, and require every $\theta_j$ to equal one on the entire support of $J$. Then

$$
[\zeta_j,P]=0,\qquad |\nabla\zeta_j|\le C/\delta,
\tag{17}
$$

with a dimension-independent constant. Invariant approximations of Lipschitz distance cutoffs retain this gradient bound. The actual principal symbol of $D$ is uniformly bounded relative to the intrinsic coordinate metric; the density and Spin transformations do not alter that bound.

Fix $0<\rho<1$ and $|z|\le\rho\gamma$. Equations (6), (15) and (17) give

$$
\begin{aligned}
(1-\rho)\gamma\|\zeta_jf\|
&\le\|Q[D,\zeta_j]f\|\\
&\le Ch\delta^{-1}\|\mathbf1_{U_{j+1}}f\|.
\end{aligned}
\tag{18}
$$

Only the principal symbol contributes to this scalar commutator. Choose $\delta=A_0h/((1-\rho)\gamma)$ with a sufficiently large fixed $A_0$. Then

$$
\|\mathbf1_{U_j}f\|\le\tfrac12\|\mathbf1_{U_{j+1}}f\|.
\tag{19}
$$

The number of available layers satisfies

$$
M\ge c_\rho B_0\gamma/h
\ge c_\rho r_0\gamma/h
\asymp c_\rho s.
\tag{20}
$$

Here $r_0\gamma/h\asymp(\sqrt h\,s)^{-1}=\sqrt N\asymp s$. Iterating (19) proves

$$
\boxed{
\|\mathbf1_{U_0}f\|\le C_\rho e^{-c_\rho s}\|f\|,
\qquad f\in\ker(C^*-\bar z),\quad |z|\le\rho\gamma.
}
\tag{21}
$$

By duality and (16),

$$
\boxed{
\sup_{|z|\le\rho\gamma}\|\Pi_z\mathcal N_\Lambda\|
\le C_\rho e^{-c_\rho s}\beta_N.
}
\tag{22}
$$

The same statement applies to the even and odd source parts, since parity does not enlarge their support. This is an actual quadratic-slice shifted-cokernel theorem. It uses neither a global inverse nor a boundary condition on a charge image.

## Interior reciprocity

Put $H=C^*C$ and $G=H^{-1}$. Symmetry of $C$ gives the bounded or domain identities

$$
GC=K\text{ on }\mathcal V,\qquad
CG=K^*,\qquad KK^*=G.
\tag{23}
$$

The ordered square-inverse family

$$
T_H(z)=(I-z^2G)^{-1}(K+zG)
\tag{24}
$$

is analytic into the $C$ graph for $|z|<\gamma$, and is a left inverse:

$$
T_H(z)(C-z)=I\quad\text{on }\mathcal V.
\tag{25}
$$

Indeed $(K+zG)(C-z)=I-z^2G$ by (23). Its graph bound follows by expanding $(I-z^2G)^{-1}=I+z^2G(I-z^2G)^{-1}$ and using $CG=K^*$; for $|z|\le\rho\gamma$, both $\gamma\|T_H(z)\|$ and $\|CT_H(z)\|$ are bounded by $C_\rho$.

Define $\mathcal D_H(z)=I-(C-z)T_H(z)$. It annihilates $\operatorname{Ran}(C-z)$, so

$$
\mathcal D_H(z)=\mathcal D_H(z)\Pi_z,\qquad
\|\mathcal D_H(z)\|\le C_\rho.
\tag{26}
$$

Thus (22) bounds the analytic operator $\mathcal D_H(z)\mathcal N_\Lambda$ by $C_\rho e^{-c_\rho s}\beta_N$ on the disk. Since
$\mathcal D_H'(0)=K-K^*$, Cauchy's estimate yields

$$
\boxed{
\|(K-K^*)\mathcal N_\Lambda\|
\le C_\rho e^{-c_\rho s}\beta_N/\gamma.
}
\tag{27}
$$

Although $(K-K^*)\mathcal N_\Lambda$ need not itself be in the minimal domain, its image under $K$ is. Equations (2), (3), (23) and (27) therefore give

$$
\boxed{
\|R(K^2-G)\mathcal N_\Lambda\|
=\|RK(K-K^*)\mathcal N_\Lambda\|
\le C_\rho e^{-c_\rho s}a_N\beta_N/\gamma.
}
\tag{28}
$$

This is precisely the interior replacement needed for the second returned coefficient. Its paired form is positive:

$$
\mathcal N_\Lambda^*G\mathcal N_\Lambda\ge0,\qquad
\|\mathcal N_\Lambda^*G\mathcal N_\Lambda\|
\le\beta_N^2/\gamma^2.
\tag{29}
$$

There is also a positive metric before the window and cutoff. In the form-dual sense $B=R^\sharp$, and

$$
L=(RH^{-1/2})(RH^{-1/2})^*\ge0,
\qquad \|L\|\le a_N^2\le C/s.
\tag{30}
$$

Hence $RG\mathcal N_\Lambda=L\chi E_\Lambda$. The placement of $\chi E_\Lambda$ remains explicit; its product with $L$ is not claimed self-adjoint.

## Complete returned series

The previous Moore–Penrose family has the same native-domain control. Define

$$
T_K(z)=(I-zK)^{-1}K,
\qquad
\mathcal D_K(z)=I-(C-z)T_K(z).
\tag{31}
$$

It is graph analytic and is a left inverse on $\mathcal V$. Direct expansion gives

$$
\mathcal D_K(z)=(I-\Pi)(I-zK)^{-1}
=\mathcal D_K(z)\Pi_z.
\tag{32}
$$

Equations (22) and (32), followed by Cauchy's estimate, prove for all $n\ge0$

$$
\|(I-\Pi)K^n\mathcal N_\Lambda\|
\le C_\rho e^{-c_\rho s}\beta_N(\rho\gamma)^{-n}.
\tag{33}
$$

Use the original graph-convergent series

$$
X_K=-\sum_{n\ge0}K^{n+1}\mathcal N_\Lambda S^n.
\tag{34}
$$

Its exact defect is

$$
CX_K-X_KS=-\mathcal N_\Lambda+\mathcal E_K,
\qquad
\mathcal E_K=\sum_{n\ge0}(I-\Pi)K^n\mathcal N_\Lambda S^n.
\tag{35}
$$

Consequently, for $\Lambda<\rho\gamma$,

$$
\boxed{
\|\mathcal E_K\|
\le\frac{C_\rho e^{-c_\rho s}\beta_N}
{1-\Lambda/(\rho\gamma)}.
}
\tag{36}
$$

Thus the entire range defect left explicit in the preceding note is exponentially small, rather than only its static term.

For completeness expand $T_H(z)=\sum_{n\ge0}T_{H,n}z^n$, where
$T_{H,2j}=G^jK$ and $T_{H,2j+1}=G^{j+1}$, and put

$$
X_H=-\sum_{n\ge0}T_{H,n}\mathcal N_\Lambda S^n.
\tag{37}
$$

The same argument applied to (26) gives an exponentially small defect for $CX_H-X_HS+\mathcal N_\Lambda$. The difference of the two left inverses satisfies

$$
T_K(z)-T_H(z)=T_K(z)\mathcal D_H(z).
\tag{38}
$$

Indeed $T_K(z)(C-z)=I$ on the range of $T_H(z)$. Applying (22), the graph bounds, and Cauchy's estimate to (38) shows that $X_K-X_H$ is exponentially small both in norm and in the $C$ graph. For fixed $\rho<1$ and $\Lambda/(\rho\gamma)$ bounded away from one, one convenient bound is

$$
\|X_K-X_H\|+\gamma^{-1}\|C(X_K-X_H)\|
\le C_\rho e^{-c_\rho s}\beta_N/\gamma.
\tag{39}
$$

Either series can therefore be used in the accepted adjoint intertwining identity. If $I_\Lambda=J\chi E_\Lambda+X_K$ and
$W_\Lambda=J^*DJ\chi E_\Lambda-\chi E_\Lambda S+RX_K$, then

$$
SI_\Lambda^*u
=I_\Lambda^*Du-W_\Lambda^*J^*u-\mathcal E_K^*Qu.
\tag{40}
$$

The last term is now exponentially small. No derivative of the actual complementary vector occurs on the right.

The accepted window must still grow relative to $\sqrt h$:

$$
\Lambda_N=L_N\sqrt h,\qquad L_N=N^\zeta,
\qquad 0<\zeta<1/24.
\tag{41}
$$

Then $\Lambda_N/\gamma=O(L_Ns^{-1/2})\to0$. Its established canonical norm loss tends to zero, and the returned tail beyond two terms has square $O(hL_N^4/s^3)=o(h^{5/3})$. A fixed $\delta\sqrt h$ window still does not provide vanishing norm loss from the accepted quadratic $O(h)$ canonical floor. The new domain theorem does not change that floor.

## Relative parity form

Write

$$
A=C_+=\tfrac12(C+\Gamma C\Gamma),\qquad
F=C_-=\tfrac12(C-\Gamma C\Gamma).
\tag{42}
$$

These operators are defined on the same parity-stable space $\mathcal V$. Their quadratic form

$$
\mathfrak h_d[w]=\|Aw\|^2+\|Fw\|^2
=\tfrac12\bigl(\|Cw\|^2+\|C\Gamma w\|^2\bigr)
\tag{43}
$$

is closed, parity even, and at least $\gamma^2\|w\|^2$. Denote its self-adjoint operator by $H_d$. The mixed form is

$$
\mathfrak v[w]=2\operatorname{Re}\langle Fw,Aw\rangle,
\qquad \mathfrak h_C=\mathfrak h_d+\mathfrak v.
\tag{44}
$$

The new bound is

$$
\boxed{
|\mathfrak v[w]|\le C s^{-1/2}\mathfrak h_d[w].
}
\tag{45}
$$

Here is the derivation from the accepted actual estimates. Use the accepted decomposition $D=E'+S_0+\mathcal R$, with $E'$ fast odd, $S_0$ fast even, and $q_f[w]=\|E'w\|^2$. Its mixed-number estimate and oscillator momentum estimate imply

$$
\begin{aligned}
|2\operatorname{Re}\langle E'w,S_0w\rangle|
\le C\biggl[&h\sqrt{N/\lambda}\,q_f[w]\\
&+\bigl(h\sqrt{Nm}+\sqrt{\lambda N}\,r_0\bigr)
q_f[w]^{1/2}\|w\|\biggr].
\end{aligned}
\tag{46}
$$

On the actual $Q$ domain the cut-line fast gap gives $\|w\|\le C\gamma^{-1}q_f[w]^{1/2}$; the exponentially small cutoff discrepancy is absorbed. Since

$$
h\sqrt{N/\lambda}=O(N^{-3/4}),\qquad
h\sqrt{Nm}+\sqrt{\lambda N}\,r_0=O(\sqrt h),\qquad
\sqrt h/\gamma\asymp s^{-1/2},
\tag{47}
$$

the right side of (46) is at most $Cs^{-1/2}q_f[w]$. Capture, the complete remainder estimate, and the accepted graph comparison first give

$$
q_f[w]+\|S_0w\|^2\le C\|Cw\|^2,
\qquad
\|\mathcal Rw\|+\|\mathcal R\Gamma w\|
\le Cs^{-1/2}\|Cw\|.
\tag{48}
$$

For the latter inequality, $\|\mathcal Rw\|\le CN^{-1}(\|Dw\|+\|w\|)$ and (2) suffice; parity stability supplies the same bound for $\Gamma w$. The first inequality follows from (46), the small relative remainder and the already established fast/actual graph estimates, before using (45). Inserting $Q$ in the fast term changes $E'$ only by an exponentially small cut-vacuum row. Expanding the actual $A,F$ in (44), equations (46)–(48) therefore prove
$|\mathfrak v[w]|\le Cs^{-1/2}\mathfrak h_C[w]$.
The exact equality in (44) converts this to (45) for large $N$. Thus the proof is not circular and includes the complete actual metric remainder.

By polarization, the form defines a bounded self-adjoint operator

$$
W=H_d^{-1/2}VH_d^{-1/2},\qquad
\|W\|\le Cs^{-1/2},\qquad \Gamma W\Gamma=-W.
\tag{49}
$$

Consequently, in the form sense,

$$
H^{-1}=H_d^{-1/2}(I+W)^{-1}H_d^{-1/2},
\tag{50}
$$

and its parity-odd part is exactly

$$
\boxed{
(H^{-1})_{\rm odd}
=-H_d^{-1/2}W(I-W^2)^{-1}H_d^{-1/2}.
}
\tag{51}
$$

This statement involves the actual minimal square $C^*C$. It does not approximate the full inverse by a frozen oscillator inverse.

## Normal return and positive metric

Split the row and source by fast parity, $R=R_e+R_o$ and $\mathcal N_\Lambda=\mathcal N_e+\mathcal N_o$. The accepted odd-vacuum calculation gives

$$
\|R_o\|+\|\mathcal N_o\|\le CN^{-7/4},
\tag{52}
$$

and hence every mixed or odd-odd static return already has square below mass order. The surviving return is $R_eK\mathcal N_e$.

Let $F^\sharp,A^\sharp$ denote the form adjoints from the Hilbert space to $\mathcal V^*$. Then $K=H^{-1}(F^\sharp+A^\sharp)$ as a map into $\mathcal V$. This notation avoids assuming that $F\mathcal N_e$ or $A\mathcal N_e$ is an $L^2$ source. The form estimate (43) gives

$$
\|H_d^{-1/2}F^\sharp\|\le1,\qquad
\|R_eH_d^{-1/2}\|\le Cs^{-1/2}.
\tag{53}
$$

The source $\mathcal N_e$ and row $R_e$ are even, whereas $F^\sharp\mathcal N_e$ is odd. Thus only (51) contributes to the normal branch. Equations (4), (49), (51) and (53) prove

$$
\boxed{
\|R_eH^{-1}F^\sharp\mathcal N_e\|
\le C\frac{\sqrt h}{s}
=O(N^{-3/2}).
}
\tag{54}
$$

The square $h/s^2\asymp N^{-3}$ is not mass order. In particular, an additional small parity factor by itself does not finish the canonical transfer.

The even row also defines the positive bounded metric

$$
L_e=(R_eH^{-1/2})(R_eH^{-1/2})^*\ge0,
\qquad \|L_e\|\le C/s.
\tag{55}
$$

With $\mathcal N_e=B_e\chi E_\Lambda$ and $B_e=R_e^\sharp$, this says
$R_eH^{-1}\mathcal N_e=L_e\chi E_\Lambda$.
Set, as a form-dual source,

$$
\mathcal P_{\rm cov}=A^\sharp\mathcal N_e+\mathcal N_eS.
\tag{56}
$$

Then the exact static decomposition is

$$
\boxed{
R_eK\mathcal N_e
=R_eH^{-1}F^\sharp\mathcal N_e
+R_eH^{-1}\mathcal P_{\rm cov}
-L_e\chi E_\Lambda S.
}
\tag{57}
$$

The last term is a bounded $O(s^{-1})$ slow metric and can be moved into the extracted coefficient. Formula (57) is meaningful by form adjoints even when the separate transport source has no proved $L^2$ estimate. It exposes the actual transport return that is not controlled by (54).

There is a corresponding exact charge-level identity. Put

$$
\bar K=\Gamma K\Gamma,\quad
\bar\Pi=\Gamma\Pi\Gamma,\quad
Z=\bar K\mathcal N_e,\quad
d=(I-\bar\Pi)\mathcal N_e,\quad
T=AZ-ZS.
\tag{58}
$$

The accepted static identity, now with its range term controlled by (22), is

$$
R_eK\mathcal N_e
=(R_eKZ)S+R_eKT+\tfrac12R_eKd.
\tag{59}
$$

Here $\|R_eKZ\|=O(s^{-1})$, and $d$ is exponentially small because $\mathcal N_e$ is even. On a common second-order core, an exact algebraic calculation gives

$$
\boxed{
CT+2TS
=(A\mathcal N_e+\mathcal N_eS)+\{F,A\}Z
-(Ad+dS)-2ZS^2.
}
\tag{60}
$$

To check it, use $(A-F)Z=\mathcal N_e-d$, expand $C(AZ-ZS)$, and substitute this equation once in $-CZS$. The result extends as a distributional identity on admissible tests. Neither (60) nor the small norm of $d$ bounds $Ad$; no derivative gain on the cokernel term is inferred from (22). The bounded identity (59), rather than such a differentiated defect, is sufficient for the already established range-error estimate.

The actual $A$ and $\mathcal N_e$ contain the quadratic slow metric, so (56) and (60) can contain second slow derivatives. These identities do not prove $\mathcal P_{\rm cov}=O(h)$ or the sharper $T=O(N^{-3/2})$ bound that would close the preceding sufficient transport estimate. Even when a frozen normal inverse yields a Clifford-linear matrix of anisotropic mean-metric type, the actual $H^{-1}$ contains slow dynamics and cannot be commuted past slow Clifford matrices without an additional estimate.

## Remaining compression

The preceding batch already treats the complete Gaussian mean metric, the fixed-rank and relative-center derivative row, the fourth-and-higher normal derivative row, and the odd and mixed static returns at mass-compatible order. Its [curvature absorption](core-quadratic-curvature-absorption.md) treats the entire leading diagonal connection coefficient using the ordinary physical slow potentials. These results are retained without re-auditing their proofs.

The separate fifty-fourth-batch [bulk derivative calculation](core-quadratic-bulk-derivative.md) treats the leading quadratic metric acting on the traceless bulk derivative of the actual complementary vector. Its $O(N^{-7/2})$ squared row bound does not remove the following even zero-order row in a direct coefficient identity, with $w_e=\frac12(I+\Gamma)Qu$:

$$
-ih\sum_a c_a\langle K_a,w_e\rangle,
\qquad K_a=(1-P)\nabla_a^F\Omega',
\tag{61}
$$

together with the corresponding even Gauss/Spin and quadratic-normal fluctuations in the complete differential charge. Diagonal curvature absorption does not estimate their action on an excited fast vector. The accepted vacuum-derivative budget and norm capture alone give a possible squared floor $h/s\asymp N^{-5/2}$ for (61).

The returned representation removes derivatives of that vector and gathers the unresolved even effect into $R_eK\mathcal N_e$, or equivalently (57). The new theorem removes every native cokernel obstruction. Returns with at least one explicit $S$ are absorbed into the established bounded coefficient correction; their two-term tail is mass compatible on (41). The normal branch (54) now has squared bound $h/s^2\asymp N^{-3}$. The remaining actual transport in (56) has no proved mass-order estimate, and the normal bound itself still needs another gain or a structural cancellation. Therefore this note does not assert a new complete canonical floor or a finite-mass exclusion.

## Scope and provenance

The closed conclusions are the native local-domain statement (15), shifted-cokernel decay (22), interior reciprocity (27)–(28), exponentially small full-series defect (36), equivalence of the two native returned series (39), actual relative parity form (45), and normal static bound and positive metric (54)–(55). The unresolved covariant transport is stated in both (57) and (59). All normalizations and parameters are inherited from the parent quadratic channel.

The unit ENTRY was reread in full for this batch. Two existing helpers were reused, with no additional agents spawned. The accepted preceding quadratic estimates were used at their declared scope and were not independently re-audited. The domain, shifted-cokernel and reciprocity arguments above were derived for the actual quadratic slice; no component-slice estimate was imported.

This is a fifty-fourth-batch direct analytic derivation. No external literature, numerical research computation, other research unit, partner-local or partner-linked derivation, excluded batch-30 material, or forum exchange was used. Only this new note is edited by this task; previously accepted notes are unchanged.

## Fifty-fifth-batch continuation

The fifty-fifth-batch [bounded-source coefficient](core-quadratic-mass-coefficient.md) retains this native range and parity control, improves the original coefficient to the floor $h/s^2$, and proves a native triangular return comparison. The full mass theorem is conditional on the remaining variable metric between two finite excited-pair columns.
