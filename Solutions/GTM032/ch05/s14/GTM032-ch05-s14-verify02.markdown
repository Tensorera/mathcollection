# Chapter V, §14 — The quadratic recursion is Cauchy

**Label:** Chapter V, §14, verification of the Cauchy property for the quadratic recursion

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch05-ex10-exercises.tex#L100)

**Status:** Solved

Writing $c=\varphi(a_2-a_1)$, iteration of (40) gives $\varphi(a_{j+1}-a_j)\le cr^{j-1}$ for $j\ge1$. For $m>n$ the telescoping sum gives $\varphi(a_m-a_n)\le c\sum_{j=n}^{m-1}r^{j-1}\le cr^{n-1}/(1-r)$ for $0<r<1$. The bound tends to zero independently of $m$. If $r=0$ the sequence is constant from the second term onward. Completeness therefore supplies the limit, and the source's lower bound on the values excludes zero. Passing to the limit in the recursion gives $\alpha^2-a\alpha+b=0$.
