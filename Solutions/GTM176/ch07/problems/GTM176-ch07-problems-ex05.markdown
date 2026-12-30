# GTM176 · Problem 7-5

- **Statement:** [ch07-s08-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch07-s08-ex01-problems.tex)
- **Status:** Solved

$\nabla_XE_i=\omega_i^j(X)E_j$. For vector fields $X,Y$

```math
\nabla_X\nabla_YE_i=\nabla_X(\omega_i^k(Y)E_k)=X(\omega_i^j(Y))E_j+\omega_i^k(Y)\omega_k^j(X)E_j .
```

So

```math
R(X,Y)E_i=\Big(X\omega_i^j(Y)-Y\omega_i^j(X)-\omega_i^j([X,Y])+\omega_i^k(Y)\omega_k^j(X)-\omega_i^k(X)\omega_k^j(Y)\Big)E_j=\big(d\omega_i^j-\omega_i^k\wedge\omega_k^j\big)(X,Y)E_j .
```

On the other hand $R(E_k,E_l)E_i=R_{kli}{}^jE_j$, so $R(X,Y)E_i=R_{kli}{}^jX^kY^lE_j$, and by the antisymmetry in $k,l$, $R_{kli}{}^jX^kY^l=\frac12R_{kli}{}^j\varepsilon^k\wedge\varepsilon^l(X,Y)=\Omega_i^j(X,Y)$. So $\Omega_i^j=d\omega_i^j-\omega_i^k\wedge\omega_k^j$. $\blacksquare$
