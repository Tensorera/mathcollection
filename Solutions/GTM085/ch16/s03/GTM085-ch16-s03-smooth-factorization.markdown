# 16.3.1(1) (factorization of smooth functions)

**Label:** 16.3.1(1) (factorization of smooth functions)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L42)

Write $c_n=\widehat h(n)$ and define $a_n=|c_n|^{1/2}$ and $b_n=c_n/a_n$ when $c_n\ne0$, with $b_n=0$ otherwise. Then $a_nb_n=c_n$ and $|a_n|=|b_n|=|c_n|^{1/2}$. For every integer $r\geq0$, rapid decrease of $c_n$ gives $\sup_n(1+|n|)^r|a_n|=(\sup_n(1+|n|)^{2r}|c_n|)^{1/2}<\infty$, and the same bound holds for $b_n$. Thus both sequences are Fourier coefficients of smooth functions $u,v$. The product formula and uniqueness give $h=u*v$.

Taking $f=\check u$ and $g=v$ gives $h=\check f*g$, the form needed in the proof. In fact $A_j(h)=(A_j*f)(g)$, so convergence of $A_j*f$ against each test function gives boundedness of $A_j(h)$ for every $h$.
