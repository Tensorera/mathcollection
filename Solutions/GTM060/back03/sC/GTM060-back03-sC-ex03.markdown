# GTM060 · App. 3 C, 3

- **Statement:** [back03-ss03-c-symplectic-structure-on-algebraic-manifolds.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back03-ss03-c-symplectic-structure-on-algebraic-manifolds.tex)
- **Status:** Solved
- **Statement issue:** the formula of the statement, $\Omega=\frac i{2\pi}d'd''\ln\sum_{k=0}^n\lvert w_k\rvert ^2$, is printed before the problem instead of after it

We prove $\Omega=\frac i{2\pi}d'd''\ln N$, $N=\sum_{k=0}^nw_k\bar w_k$, $w_0=1$.

Since $d''N=\sum w_kd\bar w_k$ and $d'N=\sum\bar w_kdw_k$,

```math
d''\ln N=\frac{\sum_kw_kd\bar w_k}N,\qquad d'd''\ln N=\frac{\sum_kdw_k\wedge d\bar w_k}N-\frac{\big(\sum_l\bar w_ldw_l\big)\wedge\big(\sum_kw_kd\bar w_k\big)}{N^2}.
```

(The second term comes from $d'(1/N)=-d'N/N^2$.) Bring to the common denominator $N^2$. The numerator is

```math
\sum_{k,l}\big(w_l\bar w_l\,dw_k\wedge d\bar w_k-\bar w_lw_k\,dw_l\wedge d\bar w_k\big).
```

On the other hand

```math
\sum_{k<l}(w_kdw_l-w_ldw_k)\wedge(\bar w_kd\bar w_l-\bar w_ld\bar w_k)=\sum_{k\neq l}\big(w_l\bar w_l\,dw_k\wedge d\bar w_k-w_k\bar w_l\,dw_l\wedge d\bar w_k\big),
```

and the terms with $k=l$ in the former sum cancel. So the two numerators are equal, and by Problem 2 $\frac i{2\pi}d'd''\ln N=\Omega$. $\blacksquare$
