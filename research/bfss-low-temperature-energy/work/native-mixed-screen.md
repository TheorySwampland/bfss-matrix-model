# Native mixed screen

The mixed harmonic carrier admits an exact scalar Gram and a Casimir-linear kinetic bound for a determinant weight on the full rectangular matrix ball. Consequently the native charged estimate holds for the actual color-factorized normal frame at a scalar corner. The result applies to the original mixed bosonic carrier and its fermionic coupling; it does not replace that carrier by a holomorphic one or by separate positive and negative matrix balls.

The complete [entry](../ENTRY.md) was read. The carrier is the one in [Adaptive partial screen](radial-screen-control.md), and the native weighted derivative problem is the one in [Native screen energy](native-screen-energy.md). The present theorem does not cover arbitrary Hilbert–Schmidt frames or derivatives away from the scalar corner.

The complete equations (1)–(24), short primary proof, exact-norm refinement, boundary argument, and actual scalar-corner specialization passed the [independent review](native-mixed-screen-review.md).

## Carrier and statement

Let \(n\ge r\ge1\). Let \(\alpha,\beta\) be partitions, write \(A=|\alpha|\), \(B=|\beta|\), \(L=A+B\), and assume \(\ell(\alpha)+\ell(\beta)\le r\). Put
\[
\begin{aligned}
\mu&=(\alpha_1,\ldots,\alpha_{\ell(\alpha)},0,\ldots,0,
       -\beta_{\ell(\beta)},\ldots,-\beta_1),\\
c_m(\gamma)&=\sum_i\gamma_i^2+\sum_i(m+1-2i)\gamma_i,\\
\kappa_\gamma&=c_m(\gamma)-m|\gamma|
              =\sum_i\gamma_i(\gamma_i+1-2i).
\end{aligned}
\tag{1}
\]
For a positive partition \(\gamma\), the last expression is independent of \(m\). The signed weight satisfies \(c_n(\mu)=c_n(\alpha)+c_n(\beta)\).

Use the unitary tensor realizations of the Schur spaces. The mixed trace-free Cartan constituent
\[
V_m(\alpha,\beta)\ \subset\
S_\alpha\mathbb C^m\otimes\overline{S_\beta\mathbb C^m}
\tag{2}
\]
is the irreducible \(U(m)\) representation of signed highest weight \((\alpha,-\beta)\). The phrase trace-free means that every contraction of one positive and one negative tensor index vanishes. All spaces below satisfy the length condition needed for this constituent.

Define \(\mathcal H_{\alpha\beta}^{n,r}\) to be the linear span of the coefficient polynomials
\[
P_{v,w}(Y)=
\left\langle v,
\bigl(S_\alpha(Y)\otimes\overline{S_\beta(Y)}\bigr)w
\right\rangle,
\quad
v\in V_n(\alpha,\beta),\quad
w\in V_r(\alpha,\beta),
\quad
Y\in M_{n,r}(\mathbb C).
\tag{3}
\]
The fixed unitary inner products determine this notation. The map inside the coefficient is evaluated in the containing tensor spaces; it need not preserve mixed trace-freeness for a nonunitary rectangular matrix.

Every polynomial in this space is homogeneous of bidegree \((A,B)\) and obeys both contraction identities
\[
\sum_i\partial_{y_{if}}\partial_{\bar y_{ig}}P=0
\quad\text{for every }f,g,
\qquad
\sum_f\partial_{y_{if}}\partial_{\bar y_{jf}}P=0
\quad\text{for every }i,j.
\tag{4}
\]
In particular it is harmonic for the real Euclidean Laplacian. The theorem is stated for this specific coefficient carrier, not for an arbitrary polynomial satisfying only scalar harmonicity.

Let \(p\) be an integer with \(p>r\), let \(a>0\), and put
\[
\begin{aligned}
w_{p,a}(Y)&=\det(1_r-Y^*Y/a^2)^{p/2}
             \mathbf1_{\{\|Y\|_{\rm op}<a\}},\\
D_{p,a}(P)&=
\frac{\int w_{p,a}^2|\nabla P|^2}
     {2\int w_{p,a}^2|P|^2}.
\end{aligned}
\tag{5}
\]
Gradients are real Euclidean gradients. For every nonzero \(P\in\mathcal H_{\alpha\beta}^{n,r}\), including a polynomial with values in a fixed finite fermion space,
\[
\boxed{\quad
D_{p,a}(P)\le
\frac{2c_n(\mu)+(p+r)L}{a^2}.
\quad}
\tag{6}
\]
The corresponding zero-boundary wavefunction satisfies
\[
\boxed{\quad
\frac1{4M}
\frac{\int|\nabla(w_{p,a}P)|^2}
     {\int w_{p,a}^2|P|^2}
\le
\frac{p}{4M(p-r)a^2}
\left[nr(n+p)+(n+p+r)L+2c_n(\mu)\right].
\quad}
\tag{7}
\]
No assumption on the numerical size of a Gram eigenvalue is used. The Gram will be computed exactly.

## Direct carrier proof

The sufficient bounds (6)–(7) have a short proof that does not require the exact mixed norm formula. Choose the color and flavor highest vectors in (3). Their polynomial has the form
\[
P_*(Y)=A(Y_+)\overline{B(Y_-)},
\qquad
Q_*(Y)=A(Y_+)B(Y_-),
\]
where \(A\) and \(B\) are holomorphic Schur polynomials of shapes \(\alpha,\beta\), supported in disjoint positive and negative flavor sets. These sets exist because \(\ell(\alpha)+\ell(\beta)\le r\). Positive color rows are at the beginning, and negative color rows at the end; the latter choice makes the conjugated factor a highest vector of the negative representation. Thus \(P_*\) is the nonzero highest coefficient in the stated mixed Cartan constituent. Pointwise,
\[
|P_*|^2=|Q_*|^2,\qquad
|\nabla P_*|^2=|\nabla Q_*|^2.
\]
The gradient identity uses the disjoint variable sets; it is not asserted for an arbitrary replacement of a mixed polynomial.

Work at \(a=1\), and put \(\rho=1-Y^*Y\), \(f=\det(\rho)^p\). Direct differentiation gives
\[
\sum_a\partial_{\bar y_{ia}}(f\rho_{ab})
=-(p+r)f\,y_{ib}.
\]
Integrate this identity against \(\overline Q\,\partial_{y_{ib}}Q\) and sum over \(i,b\), for any holomorphic homogeneous \(Q\) of degree \(L\). The holomorphic Hessian term with an antiholomorphic derivative is zero. Euler's identity gives
\[
\frac{\int f\sum_{i,f}|\partial_{y_{if}}Q|^2}{\int f|Q|^2}
=(p+r)L+
\frac{\sum_{i,j}\int f|E_{ij}Q|^2}{\int f|Q|^2},
\qquad
E_{ij}=\sum_f y_{if}\partial_{y_{jf}}.
\]
The full matrix-ball measure is color invariant. Therefore on its finite holomorphic representation space one has \(E_{ij}^*=E_{ji}\), and the final term is the expectation of the total color Casimir.

The polynomial \(Q_*\) belongs to the product of the positive Schur factors \(S_\alpha\mathbb C^n\otimes S_\beta\mathbb C^n\), realized on its two disjoint flavor sets. On this tensor representation, the sum of squared generators obeys
\[
C_{\rm total}\le2\bigl(c_n(\alpha)+c_n(\beta)\bigr)1
=2c_n(\mu)1.
\]
This follows from \(\|(T_\alpha+T_\beta)v\|^2\le2\|T_\alpha v\|^2+2\|T_\beta v\|^2\), summed over an orthonormal Hermitian generator basis. It bounds the representation's Casimir spectrum, so it remains valid for the invariant matrix-ball inner product even though that inner product need not be the original tensor-product inner product. The pointwise identities for \(P_*,Q_*\) now prove (6) on this highest vector.

Both the weighted norm and weighted gradient form are invariant under \(U(n)\times U(r)\). The coefficient map from the tensor product of the two irreducible mixed factors is an intertwiner, and the displayed nonzero coefficient shows that its image is their irreducible joint type. Schur's lemma therefore makes both forms scalar multiples of its original invariant inner product. The highest-vector estimate consequently proves (6) on the whole carrier, on a fixed right-multiplicity subspace, and after tensoring with the unchanged finite fermion factor. Homogeneity supplies the general radius.

The [kinetic form argument](#kinetic-form) below derives (7) directly from (6). Thus this short proof and that integration by parts already prove the sufficient native charged theorem. The next three sections give an independent, sharper norm and derivative calculation; that refinement is not needed for (6)–(7).

## Exact norm refinement

Write \(h_\gamma\) for the product of hook lengths of a partition \(\gamma\), with \(h_\varnothing=1\). Equivalently \(h_\gamma=|\gamma|!/\dim[\gamma]\), where \([\gamma]\) is the corresponding symmetric-group representation.

Let \(\|\cdot\|_{\mathrm F}\) denote the formal Fischer norm in the variables \(y_{if}\) and \(\bar y_{if}\), treated as independent variables for coefficient differentiation. On harmonic polynomials this norm equals the \(L^2\) norm for independent proper complex Gaussian entries with \(\mathbb E|Y_{if}|^2=1\). Indeed all Wick contractions internal to one polynomial vanish by harmonicity; the remaining contractions pair its holomorphic and antiholomorphic variables with the corresponding variables of the other polynomial.

If \(\mathcal T(P)\) denotes the squared coefficient-tensor norm under (3), Wick contraction and symmetric-group orthogonality give
\[
\|P\|_{\mathrm F}^2=h_\alpha h_\beta\,\mathcal T(P).
\tag{8}
\]
Here is the normalization in detail. In the holomorphic degree-\(A\) sector, Wick pairs the \(A\) slots by permutations in \(S_A\). Fixing a unit vector in the Specht multiplicity space, the sum of squared matrix coefficients of these permutations is \(A!/\dim[\alpha]=h_\alpha\), by finite-group orthogonality. The negative slots give the independent factor \(h_\beta\). The mixed trace-free conditions remove self-contractions and leave exactly these two sums. Polarization proves the formula for arbitrary coefficient tensors, not only decomposable pairs \(v,w\).

Set \(t=n+r+p\). A top \(n\times r\) block of a Haar unitary in \(U(t)\) has density proportional to \(\det(1_r-Y^*Y)^p\) on the full matrix ball. This density can be derived without a matrix Beta formula. Let \(m=t-n\), and consider the pushforward of Lebesgue measure under \(B\mapsto B^*B\) for \(B\in M_{m,r}(\mathbb C)\). On the positive-definite cone it has density
\[
\rho_m(H)=C_{m,r}(\det H)^{m-r}.
\tag{9}
\]
To verify the exponent, change \(B\) to \(BC\). Complex Lebesgue measure acquires \(|\det C|^{2m}\), while real Lebesgue measure on Hermitian matrices under \(H\mapsto C^*HC\) acquires \(|\det C|^{2r}\). The Gram map is a submersion on full-rank matrices, its fixed positive-definite fibers are compact up to their fixed scale, and congruence acts transitively on the positive cone. These facts give (9), including local finiteness. Applying coarea to the Stiefel constraint \(Q^*Q=1_r\), with \(Q=(Y,B)^{\mathsf T}\), now evaluates this density at \(H=1_r-Y^*Y\). The coarea factor on the Stiefel level is constant by unitary invariance, so its normalized measure is the Haar-Stiefel measure. Since \(m-r=p\), the claimed block density follows.

The mixed trace-free tensors in (3), padded by zero coordinates, lie isometrically in \(V_t(\alpha,\beta)\). Padding does not create a tensor contraction. For a Haar unitary \(U\), the polynomial evaluated on its block is therefore an ordinary matrix coefficient of that single irreducible representation. Schur orthogonality gives
\[
\int |P(Y)|^2\,d\nu_p(Y)
=\frac{\mathcal T(P)}{\dim_t(\alpha,\beta)},
\qquad
d\nu_p=
\frac{\det(1-Y^*Y)^p\,dY}
     {\int_{\|Y\|_{\rm op}<1}\det(1-Y^*Y)^p\,dY}.
\tag{10}
\]
Combining (8) and (10) proves the exact norm identity
\[
\boxed{\quad
\|P\|_{\nu_p}^2=k_{\alpha\beta}(t)\|P\|_{\mathrm F}^2,
\qquad
k_{\alpha\beta}(t)=
\frac1{h_\alpha h_\beta\,\dim_t(\alpha,\beta)}.
\quad}
\tag{11}
\]
This also proves that the coefficient realization is injective. It proves a scalar Gram on the whole joint coefficient carrier and hence on every fixed right-multiplicity subspace of it.

## Weyl comparison

Weyl's dimension product, separated into positive, zero, and negative rows, gives
\[
\begin{aligned}
\dim_t(\alpha,\beta)
&=\dim_t(\alpha)\dim_t(\beta)\,R_{\alpha\beta}(t),\\
R_{\alpha\beta}(t)
&=\prod_{i=1}^{\ell(\alpha)}
  \prod_{j=1}^{\ell(\beta)}
\frac{u_{ij}(u_{ij}+\alpha_i+\beta_j)}
     {(u_{ij}+\alpha_i)(u_{ij}+\beta_j)},
\qquad
u_{ij}=t+1-i-j>0.
\end{aligned}
\tag{12}
\]
For a positive row and a negative row, the actual Weyl factor is \((u+\alpha_i+\beta_j)/u\); the product of the two separate positive-partition dimension formulas gives \((u+\alpha_i)(u+\beta_j)/u^2\). Their ratio is precisely the displayed factor. All other root pairs cancel in this comparison.

Each factor can be written as \(1-\alpha_i\beta_j/[(u+\alpha_i)(u+\beta_j)]\). It decreases when either nonnegative row length increases. Empty rows may be included with value zero and contribute one. If \(\alpha'\) is obtained by removing a corner box of content \(c\), the ordinary hook-content product and (12) therefore give
\[
\frac{k_{\alpha'\beta}(t)}{k_{\alpha\beta}(t)}
=(t+c)\frac{R_{\alpha\beta}(t)}{R_{\alpha'\beta}(t)}
\le t+c.
\tag{13}
\]
The analogous inequality holds when removing a box from \(\beta\). All factors are positive in the stated rank range.

## Derivative branch

A holomorphic derivative of a coefficient polynomial in (3) removes one positive tensor index at the row end and one at the column end. Every contraction among the remaining indices still vanishes. Restricting the positive Specht symmetry from \(S_A\) to \(S_{A-1}\) splits it into the shapes \(\alpha'\) obtained by removing one corner box. The row and column shapes match because the polynomial tensor is invariant under simultaneous permutation of the remaining positive slots. The negative shape stays \(\beta\). Thus
\[
\partial_{y_{if}}\mathcal H_{\alpha\beta}^{n,r}
\ \subset\
\bigoplus_{\alpha'\nearrow\alpha}
\mathcal H_{\alpha'\beta}^{n,r}.
\tag{14}
\]
The summands are orthogonal in the formal Fischer norm and in the matrix-ball norm: they are inequivalent joint unitary types. This argument uses full mixed trace-freeness at both tensor ends, not just the scalar equation \(\Delta P=0\).

For nonzero \(P\), let
\[
W_{\alpha'}=
\frac{\sum_{i,f}
\|\Pi_{\alpha'\beta}\partial_{y_{if}}P\|_{\mathrm F}^2}
{\|P\|_{\mathrm F}^2}.
\tag{15}
\]
The weights are nonnegative and sum to \(A\), by the Fischer adjoint identity \(\partial_{y_{if}}^*=y_{if}\).

The content-weighted sum is equally explicit. Let \(N_h=\sum_{i,f}y_{if}\partial_{y_{if}}\) and let \(C_h\) be the color Casimir acting only on the holomorphic indices. With \(E_{ij}=\sum_f y_{if}\partial_{y_{jf}}\), normal ordering gives
\[
C_h=\sum_{i,j}E_{ij}E_{ji}=nN_h+Q_2,
\qquad
\sum_{i,f}y_{if}C_h\partial_{y_{if}}
=(N_h-2)C_h+nN_h,
\tag{16}
\]
where \(Q_2\) has two coordinate factors and two derivatives. The second identity follows by moving the summed Euler operator past those two derivatives. It is an identity in the full formal polynomial algebra, so no claim about adjoints in a native weighted space is being made.

On the source, \(C_h=c_n(\alpha)\) and \(N_h=A\). On the branch \(\alpha'\), the Casimir is \(c_n(\alpha')\). Taking the Fischer inner product in (16) and using \(c_n(\alpha)-c_n(\alpha')=n+2c(\alpha\setminus\alpha')\) gives
\[
\begin{aligned}
\sum_{\alpha'}W_{\alpha'}&=A,\\
\sum_{\alpha'}c_n(\alpha')W_{\alpha'}
&=(A-2)c_n(\alpha)+nA,\\
\sum_{\alpha'}c(\alpha\setminus\alpha')W_{\alpha'}
&=\kappa_\alpha.
\end{aligned}
\tag{17}
\]
The same derivation applies to negative derivatives, with \(\beta\) and \(B\).

Now apply (11) separately to each derivative branch and use (13):
\[
\begin{aligned}
\frac{\sum_{i,f}\|\partial_{y_{if}}P\|_{\nu_p}^2}
     {\|P\|_{\nu_p}^2}
&=\sum_{\alpha'}W_{\alpha'}
  \frac{k_{\alpha'\beta}(t)}{k_{\alpha\beta}(t)}
\le tA+\kappa_\alpha,\\
\frac{\sum_{i,f}\|\partial_{\bar y_{if}}P\|_{\nu_p}^2}
     {\|P\|_{\nu_p}^2}
&\le tB+\kappa_\beta.
\end{aligned}
\tag{18}
\]
For real Euclidean gradients, \(|\nabla P|^2=2\sum_{i,f}(|\partial_{y_{if}}P|^2+|\partial_{\bar y_{if}}P|^2)\). Summing (18), using \(t=n+r+p\), proves the stronger bound
\[
D_{p,a}(P)\le\frac{c_n(\mu)+(p+r)L}{a^2}.
\]
Homogeneity and coordinate rescaling give the general radius. This sharpens (6) by one color Casimir. The empty-partition cases are included by omitting the corresponding derivative sum.

## Kinetic form

It remains to prove (7). At \(a=1\), write
\[
R=(1-Y^*Y)^{-1},\qquad
S=\operatorname{Tr}R,\qquad
J=\operatorname{Tr}(R^2-R),
\qquad
\mathcal E=
\frac{\int|\nabla(w_{p,1}P)|^2}
     {\int w_{p,1}^2|P|^2}.
\tag{19}
\]
Expectation below is in the normalized density \(w_{p,1}^2|P|^2\). Harmonic integration by parts cancels the polynomial-gradient cross term, and radial homogeneity gives
\[
\mathcal E=p^2\mathbb E J,\qquad
\mathbb E S=r+\frac{nr+L}{p},\qquad
\mathcal E=D_{p,1}(P)
+p\left[(n-r)\mathbb E S+\mathbb E S^2\right].
\tag{20}
\]
These are the full-matrix versions of the harmonic identities in the native energy source. They also follow by direct differentiation of the determinant.

Since \(S^2\le r\operatorname{Tr}R^2=r(J+S)\), equation (20) yields
\[
\mathcal E
\le D_{p,1}(P)+nr(n+p)+nL+\frac rp\mathcal E.
\tag{21}
\]
Absorb the last term using \(p>r\), insert (6), divide by \(4M\), and rescale. This proves (7).

The domain is a bounded convex matrix ball with Lipschitz boundary. For the integer \(p>r\), one has \(p\ge2\); the amplitude and its polynomial multiple have finite \(H^1\) norm and zero trace. The weighted inverse-square expressions above are polynomial numerators multiplied by \(\det(1-Y^*Y)^{p-2}\), which is bounded on the closure. The density and its first derivative vanish at the boundary. Thus the displayed integrations by parts follow by interior approximation, and the zero extensions belong to \(H_0^1\). No assertion about noninteger \(p\) is needed for this theorem.

## Actual factorized frame

At the scalar corner \(A_I=0\), let the fixed spectator tuple have a positive cross gap, so that \(\sum_I B_I^2>0\). Set
\[
\mathcal B=(B_1\ \cdots\ B_9),\qquad
v_B:\mathbb C^{8q}\longrightarrow\ker\mathcal B
\subset\mathbb C^{9q},\qquad v_B^*v_B=1.
\tag{22}
\]
The row map has full rank \(q\), because \(\mathcal B\mathcal B^*=\sum_I B_I^2>0\). The actual cross normal condition is \(\sum_I Z_I B_I=0\). Therefore a color-factorized isometric frame of that actual normal space is
\[
\mathcal V_B(Y)=Yv_B^*,\qquad
\|\mathcal V_B(Y)\|_{\rm op}=\|Y\|_{\rm op},\qquad
\det(1_{9q}-\mathcal V_B(Y)^*\mathcal V_B(Y)/a^2)
=\det(1_{8q}-Y^*Y/a^2).
\tag{23}
\]
The same factorization holds for the cited rowwise construction of the [normal screen frame](normal-screen-frame.md) at this corner. Changing \(v_B\) by a right unitary only changes the input flavor basis.

For the actual clipped carrier, let \(\alpha,\beta\) be the positive and negative bosonic partitions of \(\mu\) in the adaptive screen source. They have at most \(4q\) rows each. A permitted choice of the flavor multiplicity vector places the positive highest vector in the first \(4q\) flavors and the negative highest vector in the last \(4q\); it lies in \(V_{8q}(\alpha,\beta)\). The color Cartan factor is \(V_n(\mu)\). Hence the actual bosonic carrier is a fixed-right-multiplicity subspace of (3). Coupling the unchanged physical fermion carrier to the prescribed total label \(\lambda\) leaves the scalar norm identity and all the operator bounds valid.

Take \(r=8q\), \(p=18q\), \(9q\le n\), and \(M=n+q\). Using \(c_n(\mu)\le C_\lambda\) and \(L\le2C_\lambda/n\), equations (6)–(7) give
\[
\boxed{\quad
D_{18q,a}(P)\le\frac{8C_\lambda}{a^2},
\qquad
T_{\rm cross}\le
\frac1{a^2}\left(11nq+\frac{5C_\lambda}{n}\right).
\quad}
\tag{24}
\]
For the constants, \(p/(p-r)=9/5\), \(nr(n+p)\le24n^2q\), and
\((n+p+r)L+2c_n(\mu)\le(88/9)C_\lambda\). Thus the exact intermediate kinetic bound is \((54/5)nq+(22/5)C_\lambda/n\), divided by \(a^2\), which is smaller than the displayed bound. The derivative bound uses \(2+52q/n\le70/9<8\). The independently proved exact-norm refinement improves these two displayed constants from \(8,5\) to \(7,4\), respectively.

These estimates are uniform on the whole selected finite carrier, including external correlations. The exact scalar Gram normalization from (11), with the common radius and Lebesgue normalization factors restored, makes multiplication by the determinant weight an equivariant isometry on that carrier. Relative \(U(1)\) charge is unchanged because the weight is invariant under a common coordinate phase. Right flavor averaging is unnecessary here, but it preserves the same inequalities if used.

On the hard range \(C_\lambda\le32nq^2\), the first bound in (24) implies the missing weighted derivative estimate in the native energy source, with room to spare. Equivalently, its unnormalized forms satisfy \(\mathsf D\le8C_\lambda a^{-2}\mathsf G\) at this factorized frame, and therefore also satisfy the weaker \(Cn^2q\,a^{-2}\mathsf G\) bound on that range. The exact-norm refinement also permits the constant \(7\).

## Scope

The proof establishes a genuine native charged carrier at the color-factorized actual normal fiber. It uses the mixed coefficient structure, an exact matrix-ball norm, and a proved derivative branching inequality. It does not assert that an arbitrary Hilbert–Schmidt frame has this structure, and it does not extend the scalar Gram identity to such a frame.

The scalar corner is a fixed base point. No open neighborhood estimate, corner derivative, moving-Gram derivative, orbit kinetic cost, full interacting-energy comparison, or variational use of a state supported on a positive-measure corner region is supplied here. In particular this result does not by itself construct the charged physical recovery state required for the prescribed thermal limit.
