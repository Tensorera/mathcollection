# GTM176 · Problem 4-14

- **Statement:** [ch04-s11-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch04-s11-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** the torsion forms $\tau^j$ are defined on $U$ (the domain of the frame)

**(a)** The condition with $X=E_k$ gives $\omega_i^j(E_k)=\Gamma_{ki}^j$. So necessarily $\omega_i^j=\Gamma_{ki}^j\varepsilon^k$, which are smooth 1-forms on $U$. With this definition, for $X=X^kE_k$, $\nabla_XE_i=X^k\Gamma_{ki}^jE_j=\omega_i^j(X)E_j$.

**(b)** Apply $\varepsilon^j$ to $\nabla_XY$ with $Y=\varepsilon^i(Y)E_i$: $\varepsilon^j(\nabla_XY)=X(\varepsilon^j(Y))+\varepsilon^i(Y)\omega_i^j(X)$. Hence

```math
\tau^j(X,Y)=\varepsilon^j(\nabla_XY-\nabla_YX-[X,Y])=\underbrace{X\varepsilon^j(Y)-Y\varepsilon^j(X)-\varepsilon^j([X,Y])}_{d\varepsilon^j(X,Y)}+\varepsilon^i(Y)\omega_i^j(X)-\varepsilon^i(X)\omega_i^j(Y).
```

The last two terms are $-(\varepsilon^i\wedge\omega_i^j)(X,Y)$. So $\tau^j=d\varepsilon^j-\varepsilon^i\wedge\omega_i^j$, i.e. $d\varepsilon^j=\varepsilon^i\wedge\omega_i^j+\tau^j$. $\blacksquare$
