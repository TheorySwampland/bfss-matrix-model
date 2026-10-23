# BFSS axial valley return

Date: 2026-10-23. Batch: 086. The [entry](../ENTRY.md) was read in full. The exact positive-kinetic [axial factor](bfss-axial-cubic-factor.md) and its [valley coordinate](bfss-axial-port-flight.md#exact-valley-coordinate) are accepted inputs. This note extends the corrected-action method of the earlier [two-coordinate turnaround theorem](nonlinear-valley-turnaround.md) to both transverse modes and the actual cubic valley term of this different three-coordinate factor. No trajectory or previous coefficient calculation is rerun.

Every nonfree outward excursion sufficiently far into any of this factor's three commuting valleys turns and returns in finite time. The conclusion includes arbitrarily small limiting outward speed. The only solutions whose matrix radius tends to infinity in forward time are the exact free trajectories on a commuting line. Unbounded successive excursions remain possible; the theorem does not give a uniform bound on all excursion heights or a quantum spectral conclusion. The new deduction awaits independent review.

## Exact energy and valley

Use the original energy-one convention with arbitrary conserved energy $E>0$ restored:

$$
H=2\dot a^2+\frac12\dot b^2+\dot c^2
+\left(a^2-\frac{b^2}{2}\right)^2+2c^2(a^2+b^2)=E,
\qquad \mathcal R^2=4a^2+b^2+2c^2.
\tag{1}
$$

The exact equations and positive kinetic energy give complete trajectories. The zero-potential set consists of precisely three lines:

$$
L_\pm=\{c=0,\ b=\pm\sqrt2a\},
\qquad L_c=\{a=b=0\}.
\tag{2}
$$

For $L_\sigma$, $\sigma\in\{+1,-1\}$, use the orthonormal mass coordinate

$$
u=\frac{4a+\sigma\sqrt2b}{\sqrt6},\qquad
v=\frac{-2a+\sigma\sqrt2b}{\sqrt3},\qquad
w=\sqrt2c.
\tag{3}
$$

Fix either ray of that line, write $u=\epsilon r$ with $r>0$ and $\epsilon=\pm1$, and set $z=(v,w)$. The Hamiltonian is

$$
H=\frac12s^2+e,\qquad s=\dot r,\qquad
e=\frac12|\dot z|^2+V_2+V_3+V_4,
\tag{4}
$$

where

$$
\begin{aligned}
V_2&=\frac12r^2(v^2+w^2),\\
V_3&=\frac{\epsilon r}{2\sqrt2}v(v^2+2w^2),\\
V_4&=\frac{v^4}{16}+\frac34v^2w^2\ge0.
\end{aligned}
\tag{5}
$$

For the two rays of $L_c$, set $r=\epsilon\sqrt2c>0$ and $z=(2a,b)$. The same kinetic energy and (4) hold, now with

$$
V_2=r^2\left(\frac{z_1^2}{4}+z_2^2\right),
\qquad V_3=0,
\qquad V_4=\left(\frac{z_1^2}{4}-\frac{z_2^2}{2}\right)^2\ge0.
\tag{6}
$$

In all cases, $V_j$ has transverse degree $j$, longitudinal degree $4-j$, and $\mathcal R^2=r^2+|z|^2$. No harmonic approximation is made in (4)–(6).

## Invariant outer corridor

Work in

$$
r\ge R,\qquad |z|<r/4,\qquad R\ge4E^{1/4}.
\tag{7}
$$

For (5), $|V_3|\le r|z|^3/\sqrt2$ and $0\le V_4\le|z|^4$. Equation (6) satisfies the same bounds, with $V_3=0$. Hence throughout the closed corridor,

$$
e\ge\frac12|\dot z|^2+\frac14r^2|z|^2,
\qquad
\partial_r V\ge\frac12r|z|^2,
\qquad
\ddot r=-\partial_rV\le-\frac12r|z|^2.
\tag{8}
$$

For the off-axis ray, the lower potential coefficient follows from $1/2-1/(4\sqrt2)>1/4$, and the longitudinal coefficient from $1-1/(4\sqrt2)>1/2$. For the $c$ ray they follow directly from (6).

At $|z|=r/4$, (8) gives $V\ge r^4/64\ge4E$. Thus a trajectory of energy $E$ already inside this corridor cannot leave through its angular boundary while $r\ge R$. It can leave only through the section $r=R$. Its longitudinal velocity is nonincreasing for as long as it remains in the corridor. On an outward leg, $s\ge0$ and

$$
e'=s\partial_rV\ge0.
\tag{9}
$$

If $e=0$ at a finite time, (8) implies $z=\dot z=0$. Uniqueness then puts the entire trajectory on the corresponding commuting line with free longitudinal motion. Every other solution has $e>0$ at every time in the corridor.

## Two-mode corrected action

Define

$$
I=\frac er,\qquad D=z\cdot\dot z,
\qquad
\mathcal J=I+\frac{s}{2r^2}D.
\tag{10}
$$

The two transverse frequencies in (6) need not agree. The proof uses their full energy and the transverse virial, not an individual oscillator action or a nonresonance condition.

Transverse homogeneity gives

$$
D'=|\dot z|^2-2V_2-3V_3-4V_4,
\qquad
e'=\frac{s}{r}(2V_2+V_3).
\tag{11}
$$

Combining these identities yields the exact cancellation

$$
\boxed{
\mathcal J'
=\left(\frac{s'}{2r^2}-\frac{s^2}{r^3}\right)D
-\frac{3s}{2r^2}V_3-\frac{3s}{r^2}V_4.
}
\tag{12}
$$

In particular, the cubic valley term remains in the derivative. It is not removed by a parity average or replaced by a separately conserved transverse action.

The energy bounds in (8) imply

$$
|D|\le2I,\qquad
|z|\le\frac{2\sqrt E}{r},\qquad
|V_3|\le\frac{6\sqrt E}{r}I,
\qquad
V_4\le\frac{16E}{r^3}I.
\tag{13}
$$

For example, $e\ge r|D|/\sqrt2$ gives the first inequality. For the cubic term, combine $|V_3|\le r|z|^3/\sqrt2$, $|z|\le2\sqrt E/r$, and $|z|^2\le4e/r^2$. The quartic estimate follows from the last two bounds and $V_4\le|z|^4$.

Suppose an outward leg enters $r=R$ at $t_0$, with $s_0>0$ and $e_0>0$. Set

$$
\eta=\frac{s_0}{R^2}\le\frac{\sqrt2}{16}<\frac12.
\tag{14}
$$

Concavity gives $0\le s\le s_0$ during the outward leg. Equations (10), (13) and (14) give

$$
(1-\eta)I\le\mathcal J\le(1+\eta)I,
\qquad \mathcal J>0.
\tag{15}
$$

By (12)–(13) and $I\le2\mathcal J$,

$$
\left|\frac{d}{dt}\log\mathcal J\right|
\le\frac{2(-s')}{r^2}
+\frac{4s^2}{r^3}
+\frac{18\sqrt E\,s}{r^3}
+\frac{96E\,s}{r^5}.
\tag{16}
$$

Each right-hand term has a bounded integral over the whole outward leg, even if its proposed duration is infinite. Use $-s'\ge0$, $s\le s_0$, and $dr=s\,dt$ to obtain

$$
\boxed{
\mathcal J(t_0)e^{-\Lambda}
\le\mathcal J(t)\le\mathcal J(t_0)e^\Lambda,
\qquad
\Lambda=\frac{4s_0+9\sqrt E}{R^2}+\frac{24E}{R^4}.
}
\tag{17}
$$

The four integrated contributions are at most $2s_0/R^2$, $2s_0/R^2$, $9\sqrt E/R^2$ and $24E/R^4$, respectively. The use of $dr=s\,dt$ does not require a lower bound on $s$; it holds by the elementary change-of-variable identity for an absolutely continuous nondecreasing $r$.

Since $e\le E$, (15)–(17) imply the explicit excursion-height bound

$$
\boxed{
r(t)\le L:=\frac{(1+\eta)E}{\mathcal J(t_0)}e^\Lambda.
}
\tag{18}
$$

Thus no nonfree outward leg can reach infinite height. The estimate is valid even for a hypothetical zero-speed asymptotic escape. Its denominator depends on the actual positive transverse energy at entry and is not bounded uniformly over later returns through the core.

## Finite turn and inward return

Suppose the outward leg never turns. Equation (18) then gives $R\le r\le L$, while (8) implies

$$
\int_{t_0}^t|z|^2\,du\le\frac{2s_0}{R}.
\tag{19}
$$

Equations (4) and (11) also give

$$
e=\frac12D'+2V_2+\frac52V_3+3V_4
\le\frac12D'+3L^2|z|^2.
\tag{20}
$$

The last constant covers both (5) and (6) on $|z|\le r/4$. Since $e\ge e_0$ along an outward leg and $|D|\le2E/R$, integration gives

$$
\boxed{
e_0(t-t_0)\le\frac{2E}{R}+\frac{6L^2s_0}{R}.
}
\tag{21}
$$

An infinite outward duration contradicts (21). Therefore $s$ reaches zero in finite time. A nonfree solution cannot have $z=0$ on an interval, so (8) then makes $s$ strictly negative. While $r\ge R$, concavity keeps it negative and nonincreasing; hence the solution crosses $r=R$ inward in finite time. The angular energy barrier continues to prevent a different exit.

An initially inward solution already has this return conclusion. At an initial $s=0$, a nonfree solution becomes inward by the same argument. Thus every nonfree trajectory entering the outer corridor eventually returns through its finite-radius section. Equations (18) and (21) quantify the outward height and duration without a numerical trajectory enclosure.

## Classification of permanent escape

The three zero-potential lines in (2) are distinct. Their six ray corridors $|z|<r/4$ have disjoint angular closures: the smallest angle between different unoriented axes is $\arccos(1/3)>2\arctan(1/4)$. On the complement of these open corridors in the mass-unit sphere, the exact nonnegative homogeneous potential has a strictly positive minimum. Consequently, for each fixed $E$, every configuration of energy at most $E$ outside a sufficiently large ball belongs to one of these six disjoint corridors.

Suppose $\mathcal R(t)\to\infty$ as $t\to\infty$. Continuity then places the trajectory in one fixed ray corridor for all sufficiently late times, with $r\to\infty$ and $r\ge4E^{1/4}$. There $s$ is nonincreasing. If it becomes negative it must return to a finite section, contradicting permanent escape. A nonfree trajectory with nonnegative $s$ is ruled out by (18)–(21). The only remaining case is $e=0$, which by uniqueness is an exact free trajectory on the commuting line.

Conversely every such free trajectory with nonzero velocity has $\mathcal R(t)\to\infty$. Therefore

$$
\boxed{
\mathcal R(t)\longrightarrow\infty\text{ as }t\to\infty
\quad\Longleftrightarrow\quad
\text{the trajectory is a nonstationary free orbit on one of (2).}
}
\tag{22}
$$

Time reversal gives the corresponding past statement. This does not classify trajectories with only $\limsup\mathcal R=\infty$: repeated returns can change the transverse entry action and allow increasingly high future excursions. No central-passage action bound has been added.

## Relation to the source port

The preceding finite run gives one illustration of the inward transverse mechanism; the theorem uses none of its floating-point states. Any nonfree exact launch that lies in this three-amplitude factor obeys the same no-permanent-escape statement, irrespective of its uncomputed higher canonical jet. If it enters an outer corridor, it returns. This does not prove that a particular corrected port enters that corridor, shares the recorded crossing times, or has the recorded maximum radius.

The factor's complete bosonic Gauss and spatial charges vanish, but it is not a quantum reducing subspace. A physical Poisson field also has transverse degrees of freedom, Clifford transport and independent source outputs. Equation (22) therefore neither supplies the complete reflected amplitude nor rules out escape outside this scalar factor. It does not settle the original unbounded positive-point-spectrum assertion.
