# Lemma 6.13

**Label:** Lemma 6.13

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s03-interpretation-of-ergodicity-and-mixing.tex#L104-L128)

Choose a countable dense sequence $(f_k)$ in $C(X)$ with the uniform norm. For each $k$, Birkhoff's ergodic theorem gives a conull set $Y_k$ on which $A_nf_k(x)=n^{-1}\sum_{i=0}^{n-1}f_k(T^ix)$ tends to $\int f_k\,d\mu$. This set can be chosen Borel because the convergence condition to a specified constant is a countable combination of inequalities for the continuous functions $A_nf_k$. Put $Y=\bigcap_kY_k$, which is Borel and has measure one.

For any $x\in Y$, $f\in C(X)$ and $k$,

$|A_nf(x)-\int f\,d\mu|\le2\|f-f_k\|_\infty+|A_nf_k(x)-\int f_k\,d\mu|$.

Take the limit superior in $n$, then approximate $f$ arbitrarily closely by the dense family. The result is zero. Thus the same $Y$ works for all continuous functions, even though their collection need not be countable.
