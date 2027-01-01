# §13.5. The Maximal Abelian p-Extension Unramified Outside p

**Label:** Section 13.5, details left to the reader

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch13-s05-the-maximal-abelian-p-extension-unramified-outside-p.tex#L4) · [Ideal-class map](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch13-s05-the-maximal-abelian-p-extension-unramified-outside-p.tex#L138)

## Solution

Use the section's assumptions $p$ odd, $F$ totally real, $K_0=F(\zeta_p)$ and $K_\infty/K_0$ cyclotomic. Put $\mathcal X=\operatorname{Gal}(M_\infty/K_\infty)$, $\Gamma=\langle\gamma_0\rangle$ topologically and $\omega_n=\gamma_0^{p^n}-1$.

**Coinvariants and rank.** Maximality makes $M_\infty/K_n$ Galois. The quotient of its Galois group by $\mathcal X$ is the procyclic group $\Gamma^{p^n}$. A lift of its generator and the abelian normal subgroup $\mathcal X$ generate the full group topologically. Their commutators generate the closed subgroup $\omega_n\mathcal X$. The maximal abelian subextension is $M_n$: one inclusion follows by base change of an abelian extension unramified outside $p$, the other because $K_\infty/K_n$ is itself unramified outside $p$. Hence $\operatorname{Gal}(M_n/K_\infty)=\mathcal X/\omega_n\mathcal X$.

Corollary 13.6 and the Leopoldt rank formula give rank $r_2(K_n)+1+\delta_n=r_2(K_0)p^n+1+\delta_n$ for $\operatorname{Gal}(M_n/K_n)$. Removing the cyclotomic quotient subtracts one. In particular $\mathcal X/(p,T)\mathcal X$ is finite, so compact Nakayama gives finite generation over $\Lambda$. Write its structure decomposition up to finite kernel and cokernel as a free part of rank $a$ and elementary torsion terms. At level $n$, the free part contributes $ap^n$ to the $\mathbb Z_p$-rank. The terms killed by powers of $p$ contribute zero and the distinguished polynomial terms contribute bounded rank. Finite errors do not affect ranks. Lemma 13.30 bounds $\delta_n$, so comparison gives $a=r_2(K_0)$.

**Kummer radical.** Every element of $K_\infty^\times\otimes\mathbb Q_p/\mathbb Z_p$ can be represented by one $b\otimes p^{-r}$: collect finitely many denominators by replacing $b\otimes p^{-r}$ with $b^p\otimes p^{-r-1}$ and combine numerators multiplicatively. Since all $p$-power roots of unity belong to $K_\infty$, the Kummer pairing with the radical $V$ of $M_\infty$ is

$$\langle x,b\otimes p^{-r}\rangle=x(\beta)/\beta,\qquad \beta^{p^r}=b.$$

Changing the root multiplies it by an element fixed by $x$. Changing the representative by a $p^r$th power or passing to the next denominator also leaves the ratio unchanged. Finite Kummer duality, followed by the inverse limit on Galois groups and direct limit on radicals, identifies $\mathcal X$ with the dual of $V$ valued in $W_{p^\infty}$. Conjugating the ratio gives $\langle\sigma x,\sigma v\rangle=\sigma\langle x,v\rangle$.

**The map to classes.** For $b\otimes p^{-r}\in V$, at every prime away from $p$ the valuation of $b$ is divisible by $p^r$. Indeed, a local unramified radical extension cannot change the normalized value group, and the cyclotomic tower is unramified there. At the finitely many primes above $p$, ramification indices in the tower grow without bound through powers of $p$. Passing to a sufficiently high finite layer therefore gives $(b)=I^{p^r}$. Send the radical to the class of $I$ in $A_\infty$.

The fractional ideal group at each layer is torsion-free. Thus the root ideal is unique and compatible with extension to higher layers. Multiplying $b$ by $z^{p^r}$ multiplies $I$ by $(z)$. Replacing $(b,r)$ by $(b^p,r+1)$ leaves $I$ unchanged. These operations generate the identifications in the direct limit of the groups $K_\infty^\times/(K_\infty^\times)^{p^r}$, proving well-definedness and additivity. Every class represented by $I$ of order dividing $p^r$ satisfies $I^{p^r}=(b)$ at a finite layer, and Exercise 9.1 shows the associated radical is unramified away from $p$. This proves surjectivity.

If the class dies, $I=(z)$ after passing to a higher layer, so $b/z^{p^r}$ is a unit. Conversely every unit gives a radical unramified outside $p$ and maps to zero. The map from $E_\infty\otimes\mathbb Q_p/\mathbb Z_p$ into the ambient tensor product is injective because a root in $K_\infty$ of a global unit is a unit, as follows from valuations. Hence there is an exact sequence

$$0\to E_\infty\otimes\mathbb Q_p/\mathbb Z_p\to V\to A_\infty\to0.$$

**Reflection.** The construction is equivariant for $\Delta=\operatorname{Gal}(K_0/F)$ and $\Gamma$. Complex conjugation acts trivially on the unit tensor product because the quotient of each CM unit by its conjugate is a root of unity, and torsion tensors with the divisible group $\mathbb Q_p/\mathbb Z_p$ vanish. Thus for odd $i$, $\varepsilon_iV\simeq\varepsilon_iA_\infty$. The pairing on components $j,i$ has character $\omega^{i+j}$, whereas its target has character $\omega$. Orthogonality therefore makes it zero unless $i+j\equiv1\pmod{|\Delta|}$, and perfectness identifies the matching components as duals. Explicitly the dual action is $(\sigma f)(a)=\sigma(f(\sigma^{-1}a))$. Tensoring with the inverse cyclotomic character removes the action on the target and gives the $\Lambda$-module isomorphism

$$\varepsilon_j\mathcal X(-1)\simeq\operatorname{Hom}_{\mathbb Z_p}(\varepsilon_iA_\infty,\mathbb Q_p/\mathbb Z_p).$$

## Source note

The rank displays near the beginning of the section should use $\operatorname{Gal}(M_n/K_n)$ and the additive ranks $r_2p^n+1+\delta_n$ and $r_2p^n+\delta_n$. The TeX places additional terms inside the exponent of $p$. In the construction in Lemma 13.30, the approximating units cancel the indicated dependence by using $\varepsilon_i\prod_{j>\delta_n}\varepsilon_j^{-a'_{ij}}$ with integral approximations $a'_{ij}$.
