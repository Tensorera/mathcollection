# Chapter III, §1, embedded verification of the count of elements of order d

**Label:** Chapter III, §1, embedded verification of the count of elements of order d

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch03-s01-finite-fields.tex#L82)

**Status:** Solved

Suppose $x$ has order $d$. The element $x^j$ satisfies $(x^j)^m=1$ exactly when $d\mid jm$. Dividing by $g=\gcd(d,j)$, this is equivalent to $d/g\mid m$ since $j/g$ and $d/g$ are coprime. Thus $\operatorname{ord}(x^j)=d/\gcd(d,j)$.

The $d$ elements $x^j$ for $1\le j\le d$ are distinct and include precisely $\varphi(d)$ elements of order $d$, one for each $j$ coprime to $d$. In a field these $d$ elements exhaust the roots of $X^d-1$ by the degree bound. Consequently, whenever an element of order $d$ exists in the field, there are exactly $\varphi(d)$ such elements. This includes $d=1$.
