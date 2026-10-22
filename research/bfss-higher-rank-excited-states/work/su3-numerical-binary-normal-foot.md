# SU(3) numerical binary normal foot

Date: 2026-10-22. Batch: 078. Status: a numerical true-normal binary chart, including its active fixed-width tube, entrance margin, derivative bound, and uniqueness on overlap. The unit [entry](../ENTRY.md) was read in full. The deduction awaits independent review. This note supplies one geometric block for the auxiliary capture cover; it does not alter an analytic deformation map or assert a completed global cover.

## Convention and result

Use the Hilbert–Schmidt metric on nine traceless Hermitian matrices. For a rank-one orthogonal projector $P$, put

$$
H(P)=\frac{3P-I}{\sqrt6},\qquad
C_i=c_iH(P),\qquad r=|c|=|C|,\qquad
\epsilon=2^{-12}.
\tag{1}
$$

A binary slow tuple is $S=C+B$, where $B_iP=PB_i=0$ and $\operatorname{tr}B_i=0$. An external tuple $Y$ satisfies $PY_iP=(I-P)Y_i(I-P)=0$. Its true normal condition is

$$
\sum_i[S_i,Y_i]=0.
\tag{2}
$$

This retains the complete, possibly noncommuting child in the normal equation. The scalar-center equation with $C_i$ in place of $S_i$ is a different condition.

Addition $(S,Y)\mapsto X=S+Y$ is injective and is a local diffeomorphism on the true normal bundle region

$$
r>2^{20},\qquad |B|<\epsilon r,\qquad |Y|<1.
\tag{3}
$$

Consequently its image is open and has a unique smooth, gauge-equivariant binary foot $X\mapsto(S(X),Y(X))$. No choice of spectral eigenvector remains in this physical map. In ambient matrix norms, the corresponding tuple map obeys

$$
\left\|D_X(C,B,Y)\right\|\le2^{10},\qquad
\left\|D_X^2(C,B,Y)\right\|\le\frac{2^{25}}r.
\tag{4}
$$

Here $r$ is the actual scalar radius at the foot in (3). The derivative norms are operator norms, with the Euclidean sum norm on the output tuple and the bilinear operator norm for the second derivative.

There is also an entrance statement that does not assume (2). Suppose a pinched decomposition has

$$
X=C_0+B_0+Y_0,\qquad
r_0\ge2^{16},\qquad
|B_0|\le\frac\epsilon2r_0,\qquad
s_0:=|Y_0|\le\frac7{32}.
\tag{5}
$$

Then it has a true normal foot $(C',B',Y')$ satisfying

$$
|Y'|\le s_0<\frac13,\qquad
|C'-C_0|\le8s_0,\qquad
|B'-B_0|\le10s_0,\qquad
|B'|<\frac{3\epsilon}4r',\quad r'=|C'|.
\tag{6}
$$

At entrance points the bounds in (4) hold with $r_0$ in the denominator. They hold with $2^{26}/r'$ instead if expressed using the new foot radius. Once the entrance radius is large enough that $r'>2^{20}$, the foot belongs to (3).

## Flag objective

For fixed $X$ and a rank-one projector $P$, the orthogonal block projection and its residual are

$$
S_P=(PX_iP+(I-P)X_i(I-P))_{i=1}^9,\qquad
Y_P=X-S_P.
\tag{7}
$$

The block tuple $S_P$ has a unique decomposition $C_P+B_P$ as in (1). Define

$$
F_X(P)=\sum_i\left(\operatorname{tr}(PX_i^2)-\operatorname{tr}(PX_i)^2\right)
=\frac12|Y_P|^2.
\tag{8}
$$

Varying the flag through unitary conjugation shows that its stationary equation is (2). Indeed the flag tangent of the slow manifold is $([K,S_i])_i$ with $K$ anti-Hermitian and external. Orthogonality of $Y$ to that tangent is precisely (2). Orthogonality to block variations already follows from (7). Thus a stationary flag gives the actual normal to the full binary slow manifold.

Fix a comparison scalar tuple $C_0=c\otimes H(P_0)$ of radius $r_0$. In a unitary frame with $P_0$ the final coordinate line, use the real four-dimensional graph chart

$$
P(z)=\frac{(z,1)(z,1)^*}{1+|z|^2},\qquad
z\in\mathbb C^2,\qquad |z|\le\frac18.
\tag{9}
$$

The sign of the scalar center does not affect its variance. Directly from (8),

$$
F_{C_0}(z)=\frac32r_0^2\frac{|z|^2}{(1+|z|^2)^2}.
\tag{10}
$$

Writing $t=|z|^2$, the smaller eigenvalue of its real Hessian is

$$
3r_0^2\frac{1-8t+3t^2}{(1+t)^4}\ge2r_0^2
\qquad\left(0\le t\le\frac1{64}\right).
\tag{11}
$$

For example, the numerator is at least $7/8$ and $(1+t)^4<9/8$, giving the stated weaker bound.

## Quantitative convexity

All graph derivatives below are real derivatives. Differentiating (9) gives the convenient uniform bounds

$$
\|DP\|\le4,\qquad \|D^2P\|\le8,\qquad \|D^3P\|\le32.
\tag{12}
$$

For completeness, write $P=N/(1+|z|^2)$ with $N=(z,1)(z,1)^*$. On this ball, $\|N\|<2$, $\|DN\|<3$, and $\|D^2N\|\le2$. The first three derivatives of $(1+|z|^2)^{-1}$ are bounded by $1/4$, $17/8$, and $4$. The product rule gives (12).

The quadratic formula (8) and $\|P\|_{\mathrm{HS}}=1$ now imply

$$
\|D_zF_X\|\le12|X|^2,\qquad
\|D_z^2F_X\|\le56|X|^2,\qquad
\|D_z^3F_X\|\le288|X|^2.
\tag{13}
$$

For the second bound the coefficient is $3\|D^2P\|+2\|DP\|^2$; for the third it is $3\|D^3P\|+6\|DP\|\|D^2P\|$. Polarization in $X$ gives the same coefficient for the associated bilinear form.

Consider the open comparison neighborhood

$$
|X-C_0|<2\epsilon r_0.
\tag{14}
$$

By (11)–(13), throughout the flag ball,

$$
D_z^2F_X\ge r_0^2I,
\qquad
\|D_z^2(F_X-F_{C_0})\|
\le56(4\epsilon+4\epsilon^2)r_0^2
<\frac{r_0^2}{16}.
\tag{15}
$$

The first derivative perturbation at zero is at most $12(4\epsilon+4\epsilon^2)r_0^2<r_0^2/16$. Strong convexity therefore makes the gradient point outward at $|z|=1/8$. The objective has a unique interior minimizer, and the implicit function theorem makes this minimizer a smooth function of $X$ in (14).

For a pinched tuple relative to $P_0$, write

$$
X_i=\begin{pmatrix}A_i&y_i\\ y_i^*&a_i\end{pmatrix},\qquad
\sum_i|y_i|^2=\frac{s_0^2}{2}.
\tag{16}
$$

The gradient at zero is the real vector represented by $2\sum_i(A_i-a_i)y_i$. Since the scalar external gap vector has length $\sqrt{3/2}\,r_0$, and a traceless Hermitian $2\times2$ matrix has operator norm equal to its Hilbert–Schmidt norm divided by $\sqrt2$,

$$
|D_zF_X(0)|\le(\sqrt3\,r_0+|B_0|)s_0<2r_0s_0,
\qquad
|z_*(X)|\le\frac{2s_0}{r_0}.
\tag{17}
$$

This applies to (5). It also applies to an already true-normal tuple with $|B_0|<\epsilon r_0$ and $s_0<1$, where stationarity gives exactly $z_*=0$.

## Entrance margin

Minimization and (8) immediately give $|Y'|\le s_0$. Moreover,

$$
\|P(z_*)-P_0\|_{\mathrm{HS}}
=\frac{\sqrt2|z_*|}{\sqrt{1+|z_*|^2}}
\le\frac{2\sqrt2s_0}{r_0}.
\tag{18}
$$

The scalar part at a flag is the orthogonal projection of $X$ onto $H(P)$, separately in each spatial component. Since $|X|<(33/32)r_0$ in (14), and $C_{P_0}(X)=C_0$ in a pinched decomposition,

$$
|C'-C_0|
\le2\sqrt{\frac32}\,\|P(z_*)-P_0\|_{\mathrm{HS}}|X|
<8s_0.
\tag{19}
$$

Also $|S'-C_0-B_0|\le|Y'|+|Y_0|\le2s_0$, which gives $|B'-B_0|\le10s_0$. In particular,

$$
\frac{3\epsilon}4r'-|B'|
\ge\frac\epsilon4r_0-(10+6\epsilon)s_0
>0
\tag{20}
$$

under (5), since the first term is at least $4$ and the subtracted term is less than $77/32$. This proves (6) with a strict child margin.

## Foot derivative

Set $G(X,z)=D_zF_X(z)$. Besides (13), polarization gives

$$
\|G_X\|\le24|X|,\qquad
\|G_{XX}\|\le24,\qquad
\|G_{zX}\|\le112|X|,\qquad
\|G_{zz}\|\le288|X|^2.
\tag{21}
$$

The inverse of $G_z$ has norm at most $r_0^{-2}$. Since $|X|<(33/32)r_0$, differentiation of $G(X,z_*(X))=0$ yields

$$
\|D_Xz_*\|<\frac{25}{r_0},\qquad
\|D_X^2z_*\|
\le\frac{24+2\cdot112\cdot(33/32)\cdot25+288(33/32)^2\cdot25^2}{r_0^2}
<\frac{2^{18}}{r_0^2}.
\tag{22}
$$

Using (12) once more gives the physical projector bounds

$$
\|D_XP_*\|\le\frac{100}{r_0},\qquad
\|D_X^2P_*\|<\frac{2^{21}}{r_0^2}.
\tag{23}
$$

Let $\Pi(P)X=S_P$ and $R=2P-I$. A flag variation obeys

$$
D_P\Pi[\dot P]X=\dot PXR+RX\dot P,\qquad
\|D_P\Pi[\dot P]X\|\le2|X|\|\dot P\|.
\tag{24}
$$

Its second flag derivative is bounded by $4|X|\|\dot P_1\|\|\dot P_2\|$. Therefore

$$
\|D_XS_*\|<2^8,\qquad
\|D_X^2S_*\|
\le\frac{400+2(33/32)2^{21}+4(33/32)10^4}{r_0}
<\frac{2^{23}}{r_0}.
\tag{25}
$$

For $C_*(X)$, use $H(P)=\sqrt{3/2}\,P-I/\sqrt6$ and the rank-one orthogonal projection $X\mapsto\langle H(P),X\rangle H(P)$. The same product rule gives

$$
\|D_XC_*\|<2^8,\qquad \|D_X^2C_*\|<\frac{2^{23}}{r_0}.
\tag{26}
$$

For example, the second-derivative numerator is bounded by $4\sqrt{3/2}\,100+2\sqrt{3/2}(33/32)2^{21}+3(33/32)10^4<2^{23}$. Subtraction gives derivative bounds $2^9$ for $B_*=S_*-C_*$ and $Y_*=X-S_*$. Their second-derivative bounds are $2^{24}/r_0$ and $2^{23}/r_0$. Taking the Euclidean sum proves (4), with $r_0$ for this comparison construction.

At every point of the active normal tube (3), choose its actual scalar part as $C_0$. Then $r_0=r$, (14) holds, and the unique minimizer is the original flag. Thus (4) has exactly the actual foot radius on (3), without a conversion loss. At an entrance point, $r'\le|X|<(33/32)r_0$, giving the stated weaker conversion to $r'$.

## Spectral uniqueness on overlap

The following estimate does not need normal stationarity. Suppose the same $X$ has two binary decompositions with singleton flags $P,Q$:

$$
X=c\otimes H(P)+B+Y=c'\otimes H(Q)+B'+Y',
\quad
|B|\le\delta r,\quad |B'|\le\delta r',\quad
\delta\le\frac1{64},\quad |Y|,|Y'|\le1,\quad r\ge64.
\tag{27}
$$

Orthogonality gives $r'\le|X|\le2r$. Hence $D:=|C-C'|\le3\delta r+2\le5r/64<r/8$. Set $e=c/r$ and $t=c'\cdot e$. Then $\|rH(P)-tH(Q)\|\le D$, so $|t|\ge7r/8$. The identity $\operatorname{tr}(H(P)H(Q))=(3\operatorname{tr}(PQ)-1)/2\ge-1/2$ excludes $t\le0$: that sign would make the squared distance at least $3r^2/4$. Thus $t\ge7r/8$.

For a unit vector $u$ spanning $Q$, set $\lambda=\sqrt{2/3}\,t$. Since $S'_eu=\lambda u$, one has $(S_e-\lambda)u=(Y'_e-Y_e)u$. On the original child block,

$$
\lambda-\lambda_{\max}(S_e|_{P^\perp})
\ge\left(\frac{11}{4\sqrt6}-\frac1{64}\right)r>r.
\tag{28}
$$

An external Hermitian $1+2$ matrix has operator norm equal to its Hilbert–Schmidt norm divided by $\sqrt2$. Projecting the residual equation onto $P^\perp$ consequently gives

$$
\|P-Q\|_{\mathrm{HS}}
=\sqrt2\,\|P^\perp u\|
\le\frac2r,
\qquad
|z(Q;P)|\le\frac2r<\frac18.
\tag{29}
$$

With the stronger bound $|Y|,|Y'|\le\eta\le1$, the projector bound improves to $2\eta/r$. This includes the entrance comparison.

For two true-normal representations in (3), both flags are stationary points of the same objective in the graph ball around the first flag. The comparison neighborhood (14) applies because $|B|+|Y|<\epsilon r+1<2\epsilon r$. Equations (15) and (29) identify the flags, and then (7) identifies their full slow and fast tuples. The same argument compares an entrance foot to any admissible candidate in this neighborhood.

Finally, the slow manifold is smooth here: the external orbit tangent has lower bound $\sqrt{3/2}\,r-|B|/\sqrt2>r$ per unit external flag generator. The local smooth critical-point construction supplies the inverse of addition from its normal bundle. This proves the local diffeomorphism assertion. The overlap argument proves global injectivity on (3), and uniqueness makes the resulting foot equivariant under gauge and spatial rotation.

## Scope

The pinched entrance in (5) can therefore be replaced by literal true-normal coordinates with numerical child and fast margins. The same intrinsic coordinates remain unique and smooth throughout the larger active fast tube $|Y|<1$ in (3). The remaining global work is to combine this chart with the regular true-normal chart, select the auxiliary weights and padding, and establish the physical normalized denominator. None of those remaining steps is inferred from the binary estimate alone.
