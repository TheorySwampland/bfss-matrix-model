# Positive threshold tail truncation

Date: 2026-10-16. Batch: 045. Status: a uniform compact-source response estimate for truncating the actual normalized exterior Schur interaction at a distant radius. The proof combines the finite-derivative form of the batch-044 remainder with a smooth free energy filter and the established global weighted inverse. It includes a positive child threshold and every retained lower open channel. It does not establish a threshold asymptotic expansion or continuation. The unit [ENTRY](../ENTRY.md) was read in full; no independent review is claimed.

## Result

Use the fixed complete child window and ordinary sector of [positive threshold radial normal form](positive-threshold-radial-normal-form.md). In the radial half-density space let

$$
K_0=A-\frac12\partial_r^2+\frac{D}{2r^2},\qquad
F_z=K_0-z+W_z,\qquad G_z=F_z^{-1}.
\tag{1}
$$

Thus $W_z$ here is the actual normalized interaction, with the complete complementary inverse retained. The fixed physical exterior has one inner Dirichlet boundary. Fix a compact real interval $I$ around an admitted positive child threshold $\tau$, below the complementary gap, and a sufficiently thin bounded physical complex strip above and below $I$.

Choose a real smooth cutoff $\chi_L(r)=\chi(r/L)$ with $\chi=1$ on $r\le1$ and $\chi=0$ on $r\ge2$. For sufficiently large $L$ define the exact truncated interaction and inverse

$$
W_{z,L}=\chi_LW_z\chi_L,\qquad
F_{z,L}=K_0-z+W_{z,L},\qquad
G_{z,L}=F_{z,L}^{-1}.
\tag{2}
$$

The transition terms implied by multiplication of the form are included in (2). In particular this is not a replacement of $W_z$ by a multiplication potential.

Let $S:\mathbb C^m\to Y_s$ be a finite collection of retained form-dual source columns supported in a fixed compact collar. For every

$$
1<s<\frac54,
$$

the outer radius defining the physical exterior can be chosen once so that both inverses exist on the strip and have their established incoming and outgoing limits. Uniformly in $L$ and in that physical energy set,

$$
\boxed{
\left\|S^*G_zS-S^*G_{z,L}S\right\|_{\mathbb C^m\to\mathbb C^m}
\le C_{s,S}L^{2s-4}.
}
\tag{3}
$$

The same assertion holds for source columns $S(z)$ which are uniformly bounded in every required $Y_q$, with response $S(\bar z)^*G_zS(z)$. This includes the transformed effective source produced from a compact physical source by the full complementary elimination. The correct source factors are retained below.

Since $s$ can be chosen arbitrarily close to one, (3) gives every rate $L^{-2+\epsilon}$ with $0<\epsilon<1/2$, with a constant depending on $\epsilon$. No endpoint $L^{-2}$ estimate is asserted. The direct use of only the old $5/2$-weight gain would instead give $L^{2s-5/2}$.

## Free energy filter and local input

Write $X_q=H^1_q$ for the retained weighted form space and $Y_q=H^{-1}_q$ for its form-dual counterpart, with the $L^2$ pivot and the weight convention of the exterior construction. The weighted $H^N_q$ norm below uses physical radial derivatives, not derivatives in a dilated annular variable.

Choose real $\varphi\in C_c^\infty(\mathbb R)$ equal to one on an open neighborhood of $I$, large enough for the selected complex strip, and set

$$
P=\varphi(K_0),\qquad Q=I-P,\qquad
E_z=\frac{1-\varphi(K_0)}{K_0-z}.
\tag{4}
$$

The quotient in (4) is zero on the spectral neighborhood where $\varphi=1$. Thus $E_z$ is uniformly defined through the thresholds. The cutoff is a smooth function, not a spectral projection: only $P+Q=I$ is used.

The free filter bounds used here, also developed in [positive threshold filtered tail](positive-threshold-filtered-tail.md), are

$$
\begin{aligned}
P &:X_q\longrightarrow H^N_q\quad\text{for every fixed }N,\\
E_z &:Y_q\longrightarrow X_q,
\end{aligned}
\tag{5}
$$

uniformly on each fixed finite weight interval and the energy strip. A direct proof works on the actual Dirichlet half-line. Choose $\kappa$ large enough for the fixed weight and put $H=K_0+\kappa\ge1$. The even function

$$
b_z(t)=t^2\frac{1-\varphi(t^2-\kappa)}{t^2-\kappa-z}-1
$$

is a uniform symbol of order $-2$. Its Fourier transform has every polynomial integrable moment, and

$$
H E_z=I+b_z(\sqrt H).
$$

The Dirichlet wave group has finite propagation and conserved unweighted energy. A spatial partition and its finite propagation region give polynomial bounds in wave time on every fixed weighted form space and its dual. Fourier integration therefore bounds $HE_z$ on $Y_q$. Conjugating the positive form of $H$ by $w=\langle r\rangle^q$ changes its real part by $-\tfrac12|w'/w|^2$; choosing $\kappa$ sufficiently large absorbs this term and gives $H^{-1}:Y_q\to X_q$. This proves the second line of (5). Applying the same wave argument to arbitrarily many powers of $H$ times $\varphi(K_0)$, followed by local elliptic regularity, proves the first. The finite-propagation proof also gives rapid separated-support bounds. It contains no division by a channel momentum.

The actual remainder construction supplies a finite physical-derivative estimate: for some fixed finite $N$, on a sufficiently large annulus $r\asymp R$,

$$
\boxed{
|W_z[g,f]|\le C R^{-4}\|g\|_{H^N}\|f\|_{H^N}
}
\tag{6}
$$

when both inputs are supported in a common slightly larger annulus. This is the finite-derivative version of [positive threshold radial remainder](positive-threshold-radial-remainder.md): the same finite source words and residual are controlled by the finitely many physical derivatives in $H^N$. Its completed-square error is still $O(R^{-4})$ times those norms. The finite normal-form transformations preserve these local derivative bounds. Equation (6) does not bound $W_z$ on arbitrary $H^1$ inputs with four weights.

The separate established global input is

$$
W_z:X_q\longrightarrow Y_{q+5/2},
\tag{7}
$$

with exponentially small well-separated radial pieces. Equations (5)–(7), rather than an assertion that the physical field is momentum band-limited, are the inputs to the response estimate.

## Uniform inverse for the truncated interaction

Multiplication by $\chi_L$ is uniformly bounded on every fixed $X_q$ and $Y_q$; its derivatives are $O(L^{-j})$ in its transition region. Therefore (7) holds for $W_{z,L}$ with a constant independent of $L$.

The threshold-uniform free bound and the interaction bound have the same small-product factor as the original exterior construction:

$$
\|G_0(z)\|_{Y_s\to X_{-s}}\le C R_0^{2-2s},\qquad
\|W_{z,L}\|_{X_{-s}\to Y_s}\le C R_0^{2s-5/2}.
$$

Choose the inner exterior radius $R_0$ once so that their product is less than $1/2$, allowing the uniform cutoff multiplier constants. The same Neumann construction then gives

$$
\boxed{
\|G_z\|_{Y_s\to X_{-s}}+
\|G_{z,L}\|_{Y_s\to X_{-s}}\le C_s
}
\tag{8}
$$

uniformly in $L$. Its incoming and outgoing limits and threshold continuity use the same free reference as the untruncated problem. Lower open channels have not been eliminated, and a channel whose momentum approaches zero causes no change in this construction.

## Improved high component of a physical solution

Let $u=G_z f$ or $u=G_{z,L}f$, where $f$ is a source column as in the result. In the second case write $\mathcal W_z=W_{z,L}$, and in the first write $\mathcal W_z=W_z$. The actual equation gives the exact identity

$$
\boxed{Qu=E_z f-E_z\mathcal W_z u.}
\tag{9}
$$

It follows initially on the physical resolvent set and then in the weighted form spaces and their boundary limits. By (7)–(8), $\mathcal W_z u\in Y_{5/2-s}$. By (5),

$$
\boxed{
\|Pu\|_{H^N_{-s}}\le C_f,\qquad
\|Qu\|_{X_{5/2-s}}\le C_f,
}
\tag{10}
$$

uniformly in the truncation radius and energy. The term $E_zf$ belongs to every required $X_q$, because a compact source belongs to every $Y_q$ and (5) holds at those weights. The same argument works for a rapidly decaying source. Thus the gain in the second estimate is a property of the physical solution of its full equation, not an estimate inferred from the double momentum cutoff alone.

## Tail pairing

Put

$$
\Delta W_{z,L}=W_z-W_{z,L}
=(1-\chi_L)W_z+\chi_LW_z(1-\chi_L).
\tag{11}
$$

At least one argument in each term is outside $r=L$. Use a radial dyadic partition, with fixed overlaps and slightly enlarged supports. For comparable annuli of radius $R$, (6) bounds the pairing by $CR^{-4}$ times the two physical $H^N$ norms. Smooth multiplication by $\chi_L$ or $1-\chi_L$ preserves these norms uniformly; on the transition annuli its derivatives have the required inverse-radius bounds. Noncomparable annuli contribute arbitrary smaller powers by the separated-support estimate. Consequently

$$
|\Delta W_{z,L}[Pu,Pv]|
\le C L^{2s-4}
\|Pu\|_{H^N_{-s}}\|Pv\|_{H^N_{-s}}.
\tag{12}
$$

For example, the comparable-annulus summand is bounded by

$$
C R^{2s-4}
\bigl(R^{-s}\|Pu\|_{H^N(r\asymp R)}\bigr)
\bigl(R^{-s}\|Pv\|_{H^N(r\asymp R)}\bigr).
$$

Cauchy–Schwarz over the annuli and $2s-4<0$ give (12). No commutation of $P$ through the spatial cutoff is used.

For a term with at least one high component, use the old local $H^1$ estimate from (7) instead. With $u_{m h}=Qu$ and $v$ arbitrary in $X_{-s}$, its comparable-annulus bound is

$$
C R^{-5/2}\|u_{\rm h}\|_{H^1(r\asymp R)}
\|v\|_{H^1(r\asymp R)}.
$$

The two weights in (10) convert this to a factor $R^{2s-5}$. The same dyadic argument, including separated annuli, proves

$$
\boxed{
|\Delta W_{z,L}[Qu,v]|
\le C L^{2s-5}\|Qu\|_{X_{5/2-s}}\|v\|_{X_{-s}}.
}
\tag{13}
$$

The analogous bound holds with the high component in the second argument, either by the same proof or the reality relation $W_z^*=W_{\bar z}$. Thus the high contributions contain two uses of the original $5/2$ gain: once in the field equation (9), and once in the pairing (13). This is the five-power estimate; the high-high term is no worse.

Combining (10)–(13) gives

$$
|\Delta W_{z,L}[u,v]|
\le C_f\bigl(L^{2s-4}+L^{2s-5}\bigr)
\tag{14}
$$

for an actual full solution and an actual truncated solution, with either physical choice of the conjugate energy on the first factor.

## Resolvent identity and complex bra

The inverse identity at the same energy is exact even though $W_z$ depends on $z$:

$$
G_z-G_{z,L}=-G_z\Delta W_{z,L}G_{z,L}.
\tag{15}
$$

The physical symmetry is $W_z^*=W_{\bar z}$, and the real cutoff preserves it. Therefore $G_z^*=G_{\bar z}$ and similarly for $G_{z,L}$, interpreted through the corresponding weighted duality. For vectors $a,b\in\mathbb C^m$ and fixed $S$, equation (15) becomes

$$
\boxed{
a^*S^*(G_z-G_{z,L})Sb
=-\Delta W_{z,L}
[G_{\bar z}Sa,\,G_{z,L}Sb].
}
\tag{16}
$$

Inner products are antilinear in the first entry. In an outgoing real boundary value, the first field in (16) is incoming. Replacing it by an outgoing field at the same energy would not be the analytic inverse identity. Both fields satisfy the uniform estimates used in (14). Taking the supremum over unit $a,b$ proves (3).

For a source depending analytically on energy, the response and its exact difference are instead

$$
\begin{aligned}
\mathscr B(z)&=S(\bar z)^*G_zS(z),\\
a^*(\mathscr B(z)-\mathscr B_L(z))b
&=-\Delta W_{z,L}
[G_{\bar z}S(\bar z)a,\,G_{z,L}S(z)b].
\end{aligned}
\tag{17}
$$

Uniform rapid weighted bounds for $S(z)$ are enough for the same proof.

## Physical source and scope

For a compact physical source, the complementary block produces

$$
S_{\rm eff}(z)=S_P-b^*R_Q(z)S_Q.
$$

This need not be compactly supported. Its separated-support complementary bound supplies the required rapid weighted norms. Under the normal-form congruence the retained source is $B^*S_{\rm eff}(z)$, as in [radial threshold coordinate](radial-threshold-coordinate.md#compact-response-and-conormal-data). Use this column in (17), retaining its $z$ dependence and its tail. The unchanged complementary response $S_Q^*R_Q(z)S_Q$ is then added back. Thus (3) also bounds the induced approximation of the complete physical response when only the normalized retained interaction is truncated as in (2). It makes no claim about simultaneously truncating the complementary inverse or dropping its source tail.

The finite matching and conormal factors are on the fixed compact collar, where the normalizing coordinate change is the identity. They can be included in the finite columns without changing the radius exponent. Every retained child multiplicity, angular channel, and lower open channel stays present throughout (1)–(17).

The conclusion is a tail-radius approximation rate on the physical energy set, uniform through the threshold. Compactly truncating the interaction does not by itself turn its remaining energy dependence into a justified continued resolvent. Moreover an estimate at one finite radius order cannot determine all threshold powers or logarithms. No meromorphic germ, nonzero radiation coefficient, or positive-eigenvalue exclusion follows from (3).
