# 15.5.2 (Hölder interpolation)

**Label:** 15.5.2 (Hölder interpolation)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s05-sets-of-type-p-q-and-of-type-lambda-p.tex#L30-L57)

For $0<p<q<r$ put $a=(r-q)/(r-p)$ and $b=(q-p)/(r-p)$. Both are positive, $a+b=1$ and $q=ap+br$. Hölder with exponents $1/a,1/b$ gives $\int|f|^q\leq(\int|f|^p)^a(\int|f|^r)^b$. Raising to $r-p$ yields

```math
\|f\|_q^{q(r-p)}\leq\|f\|_p^{p(r-q)}\|f\|_r^{r(q-p)}.
```

Assume $\|f\|_r\leq B\|f\|_q$ for all $E$-spectral polynomials. For nonzero $f$ substitute this bound and divide by $\|f\|_q^{r(q-p)}$. Since $q(r-p)-r(q-p)=p(r-q)$, we get $\|f\|_q\leq B^{r(q-p)/(p(r-q))}\|f\|_p$. Substitution gives $\|f\|_r\leq B^{q(r-p)/(p(r-q))}\|f\|_p$. Zero inputs cause no difficulty. Conversely type $(p,r)$ implies type $(q,r)$ since $\|f\|_p\leq\|f\|_q$. The proof uses Hölder only with exponents greater than one, so all positive $p,q,r$ in the stated order are covered.
