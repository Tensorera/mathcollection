# 15.3.2(2)

**Label:** 15.3.2(2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s03-further-inequalities-involving-sidon-sets.tex#L105-L128)

Enumerate $E$ and choose increasing finite sets $D_k$ exhausting it, with $\|\phi1_{E\setminus D_k}\|_2\leq(k+1)^{-2}\|\phi\|_2$. This is possible by square summability, also requiring that $D_k$ contain the first $k$ elements when available. Put $D_0=\varnothing$ and $E_k=D_k\setminus D_{k-1}$. Then $\phi_k=\phi1_{E_k}$ satisfies $\|\phi_k\|_2\leq k^{-2}\|\phi\|_2$, including $k=1$.

By part (1) choose $f_k\in L^\infty$ with restriction $\phi_k$ and norm at most $\sqrt2 Bk^{-2}\|\phi\|_2$. By 15.1.2 take a polynomial $t_k$ with $\|t_k\|_1\leq2$ and $\widehat t_k=1$ on $E_k$. The polynomial $h_k=t_k*f_k$ has $\|h_k\|_\infty\leq2\sqrt2 Bk^{-2}\|\phi\|_2$ and $\widehat h_k|E=\phi_k$, since the coefficients of $f_k$ already vanish on the other bands. The series $h=\sum h_k$ converges uniformly, hence defines a continuous function with $\widehat h|E=\phi$ by termwise integration. Parseval proves the opposite inclusion.
