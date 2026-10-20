# Late triangle frame connection

Date: 2026-10-20. Batch 066. This note constructs the complete off-plane quadratic frame connection at the symmetric late crossing, in a smooth gauge extending the accepted static engine. It retains creation, annihilation, and number-preserving terms on every root. The unit [ENTRY](../ENTRY.md) was reread in full. No earlier coefficient certificate was rerun.

The [new generator module](late-triangle-frame-connection.py) exports `frame_connection(engine, center, polarization)` and `connection_parts(engine, center, polarization)`. The latter returns the separate bosonic and fermionic polynomials. The caller supplies its existing [Hamiltonian engine](late-triangle-bright-column.py); importing the new module does not construct another Hamiltonian. Center indices are \(0,1,2\), and off-plane polarization indices are \(1,\ldots,7\).

## Convention

Keep

$$
c_1=-\tfrac12e,\qquad c_2=\sqrt2u,\qquad c_3=\tfrac12e,
\qquad r_{12}=r_{23}=\tfrac32,\qquad r_{13}=1.
\tag{1}
$$

For an unordered root \(a<b\), write

$$
d=c_{a,e}-c_{b,e}<0,\qquad
v=c_{a,u}-c_{b,u},\qquad
r=\sqrt{d^2+v^2},\qquad
\Delta_j=\delta_{ja}-\delta_{jb}.
\tag{2}
$$

The derivative is \(\partial_{c_{j,w}}\), where \(w=f_i\perp e,u\). Thus \(d'=r'=0\) and the transverse root vector changes by \(\Delta_jw\). The connection is skew-Hermitian,

$$
A_{j,w}=U^\dagger\partial_{c_{j,w}}U,
\qquad p_j\longmapsto p_j-ihA_{j,w}.
\tag{3}
$$

If \(V_{\rm fr}=U^\dagger V_{\rm phys}U\), its derivative is
\(\partial V_{\rm fr}=U^\dagger(\partial V_{\rm phys})U+[V_{\rm fr},A]\).
This fixes the sign when combining the present connection with the [fixed-variable geometric derivative](late-triangle-geometric-derivative.md).

## Bosonic frame

For an arbitrary transverse root vector \(\mathbf v\), the fixed-\(e\) quadratic oscillator has kinetic matrix \(G=I+\mathbf v\mathbf v^t/d^2\), potential matrix \(K=r^2I-\mathbf v\mathbf v^t\), and positive Gaussian precision

$$
\Gamma=rI-\frac{\mathbf v\mathbf v^t}{r},
\qquad \Gamma G\Gamma=K.
\tag{4}
$$

Use the positive-square-root Gaussian frame. In one real copy its action is
\(U_Bf(t)=(\det\Gamma)^{1/4}f(\Gamma^{1/2}t)\); a complex root has two such real copies. At \(\mathbf v=vu\),

$$
\Gamma'=-\frac{v\Delta_j}{r}(uw^t+wu^t),
\qquad
M=\Gamma^{-1/2}\Gamma'\Gamma^{-1/2},
\qquad
M_{uw}=M_{wu}=-\frac{v\Delta_j}{r|d|}.
\tag{5}
$$

Let \(\lambda_i\) denote the diagonal entries of \(\Gamma^{1/2}\). The derivative of its positive square root satisfies
\((\Gamma^{1/2})'_{ij}=\Gamma'_{ij}/(\lambda_i+\lambda_j)\). Consequently the number-preserving coefficient is the skew matrix

$$
N_{ij}=-\frac{M_{ij}}2
\frac{\lambda_i-\lambda_j}{\lambda_i+\lambda_j},
\qquad
N_{uw}=M_{uw}\frac{r-|d|}{2(r+|d|)},
\qquad N_{wu}=-N_{uw}.
\tag{6}
$$

In the engine's oriented bosonic modes, the complete root contribution is

$$
\begin{aligned}
A_B^{ab}
={}&-\frac12\sum_{i,k}M_{ik}
\left(B_{ab,i}^\dagger B_{ba,k}^\dagger
-B_{ab,i}B_{ba,k}\right)\\
&+\sum_{i,k}N_{ik}
\left(B_{ab,i}^\dagger B_{ab,k}
+B_{ba,i}^\dagger B_{ba,k}\right).
\end{aligned}
\tag{7}
$$

Only \((i,k)=(u,w),(w,u)\) occur. At a short root \(N_{uw}=M_{uw}/4\); at the long root both matrices vanish. The Gaussian normalization introduces no scalar term because this off-plane derivative has zero trace.

## Fermionic frame

Write \(\Gamma_e=\gamma(e)\). The smooth radial spin lift extending the accepted planar rotation is

$$
R(d,\mathbf v)=
\frac{(r+|d|)I+\operatorname{sgn}(d)\gamma(\mathbf v)\Gamma_e}
{\sqrt{2r(r+|d|)}}.
\tag{8}
$$

It satisfies
\(R\Gamma_eR^t=\operatorname{sgn}(d)(d\Gamma_e+\gamma(\mathbf v))/r\).
Equation (8) gives exactly the engine's rotations
\(R_{12}=\sqrt{2/3}I+\gamma(u)\Gamma_e/\sqrt3\),
\(R_{23}=\sqrt{2/3}I-\gamma(u)\Gamma_e/\sqrt3\), and \(R_{13}=I\).
Its off-plane connection is

$$
\Omega=R^tR'
=\alpha\,\gamma(w)\Gamma_e
+\beta\,\gamma(u)\gamma(w),
\qquad
\alpha=-\frac{\Delta_j}{2r},
\qquad
\beta=\frac{v\Delta_j}{2r(r+|d|)}.
\tag{9}
$$

The first term exchanges the two eigenspaces of \(\Gamma_e\); the second preserves them and is a genuine number-preserving term in this radial gauge.

Let \(\Theta_{ab}\) be the engine's reference particle-hole spinor: its \(S_-\) entries are \(F_{ab}^\dagger\), and its \(S_+\) entries are \(F_{ba}\). Then

$$
A_F^{ab}=\Theta_{ba}^t\Omega\Theta_{ab},
\qquad [\Theta_{ab},A_F^{ab}]=\Omega\Theta_{ab}.
\tag{10}
$$

This identity fixes the creation and annihilation signs without a vacuum expectation or Cartan compression. In the explicit triality basis \(\gamma(u)\) has identity off-diagonal blocks. If \(g_w=\gamma(w)|_{S_-\to S_+}\), the normal-ordered expression is

$$
\begin{aligned}
A_F^{ab}
={}&\alpha\sum_{\mu,\nu}(g_w^t)_{\mu\nu}
\left(F_{ab,\mu}^\dagger F_{ba,\nu}^\dagger
+F_{ab,\mu}F_{ba,\nu}\right)\\
&+\beta\sum_{\mu,\nu}(g_w)_{\mu\nu}
F_{ab,\mu}^\dagger F_{ab,\nu}
+\beta\sum_{\mu,\nu}(g_w^t)_{\mu\nu}
F_{ba,\mu}^\dagger F_{ba,\nu}.
\end{aligned}
\tag{11}
$$

The plus sign between the pair terms in (11) is required: taking the adjoint reverses the two annihilators and hence contributes a fermionic minus sign. On the long root, the ordered creation coefficient is
\(-\Delta_j\gamma(w)|_{S_+\to S_-}/(2s)\), in agreement with the vector-pair primitive. The Cartan reference frame is fixed and contributes no connection generator.

## Exact coefficient

For \(\Delta_j=1\), the new generator gives

| Root | \(M_{uw}\) | \(N_{uw}\) | \(\alpha\) | \(\beta\) |
| --- | ---: | ---: | ---: | ---: |
| \(12\) | \(4\sqrt2/3\) | \(\sqrt2/3\) | \(-1/3\) | \(-\sqrt2/6\) |
| \(13\) | \(0\) | \(0\) | \(-1/2\) | \(0\) |
| \(23\) | \(-4\sqrt2/3\) | \(-\sqrt2/3\) | \(-1/3\) | \(\sqrt2/6\) |

Multiply each row by its actual \(\Delta_j\). The total connection is
\(A_{j,w}=\sum_{a<b}(A_B^{ab}+A_F^{ab})\).
For every one of the seven off-plane directions, its monomial counts at centers \(1,2,3\) are respectively \((56,80,56)\): the bosonic counts are \((8,16,8)\), and the fermionic counts are \((48,64,48)\). Every term has normal degree two and

$$
\sum_{j=1}^3A_{j,w}=0.
\tag{12}
$$

The number-preserving terms commute with the fast quadratic Hamiltonian, since all polarizations of a given root have the same frequency. They therefore drop from the specific reduced commutator against \(R+V/(2s)\) on its desired cubic gap \(-2s\), but the exported connection retains them. No gauge-dependent omission is built into the module.

## Run scope

The new invocation

```text
uv run --no-project --with numpy --with sympy python research/bfss-higher-rank-excited-states/work/late-triangle-frame-connection.py
```

completed with exit code zero in 9.146 seconds; its [output record](late-triangle-frame-connection.txt) lists all 21 center/polarization extractions and the exact root coefficient table. It also contracts their translation sum and obtains zero. The accepted engine was imported only to supply its mode convention and exact coefficient field; none of its previous main coefficient calculations was invoked. The remaining canonical scalar is a separate new contraction using this generator.
