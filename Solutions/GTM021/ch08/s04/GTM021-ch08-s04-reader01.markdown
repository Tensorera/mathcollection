# 8.4 — Recognition of a semidirect product (unnumbered check)

**Label:** 8.4 (unnumbered check)

[Source](../../../../ConvertedLatex%28EN%29/GTM021/chapters/ch08-s04-semidirect-products.tex#L10)

**Status:** Solved

Suppose $N,G\subseteq G'$ are subgroups and $N$ is normal. In the semidirect product for conjugation the map $m(n,g)=ng$ satisfies

```math
m((n,g)(n',g'))=n(gn'g^{-1})gg'=ngn'g'=m(n,g)m(n',g').
```

Its image is $NG$, and its kernel consists of $(h,h^{-1})$ with $h\in N\cap G$. Thus it is an abstract group isomorphism exactly when $NG=G'$ and $N\cap G=\{e\}$. For algebraic groups these conditions give a bijective morphism when the subgroups are closed. Regularity of its inverse still requires proof, as stressed in the source.
