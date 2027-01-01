# 16.3.7 (temperedness and boundedness of the output)

**Label:** 16.3.7 (temperedness and boundedness of the output)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L201)

The series with coefficients $(1+n^2)^{-1}$ converges absolutely and uniformly, defining a continuous $f_0$. By hypothesis its transformed partial sums have supremum norm at most some $B$. For $N\geq|n|$, the $n$th coefficient of that partial sum is $\phi(n)/(1+n^2)$. A Fourier coefficient is bounded by the supremum norm, so $|\phi(n)|\leq B(1+n^2)$. This proves temperedness.

For arbitrary continuous $f$, the product $\phi\widehat f$ has polynomial growth and defines a distribution $g$. Write $M_f=\sup_N\|s_Ng\|_\infty<\infty$. The Fejér averages of the partial sums have norm at most $M_f$ and converge distributionally to $g$. A weak-star cluster point of these averages in the closed $L^\infty$ ball of radius $M_f$ must equal $g$ by testing against characters. Thus $g\in L^\infty$ and $\|g\|_\infty\leq M_f$.
