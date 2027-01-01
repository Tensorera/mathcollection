# 15.4.2 (failure of forward Hausdorff–Young)

**Label:** 15.4.2 (failure of forward Hausdorff–Young)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s04-counterexamples-concerning-the-parseval-formula-and-hausdorff-young-inequalities.tex#L17)

Let $n_j$ be distinct members of an infinite Sidon set. The sequence $a(n_j)=1/(\sqrt j\log(1+j))$ with all other terms zero satisfies $\sum|a(n)|^2=\sum_{j\geq1}1/[j\log^2(1+j)]<\infty$ by the integral test. Riesz–Fischer supplies an $L^2$ function with these coefficients, and 15.3.1 puts it in every finite $L^p$.

For $2<p<\infty$ set $r=p'<2$. Choose $\eta>0$ with $r/2+\eta<1$. Eventually $\log^r(1+j)\leq j^\eta$, so $|a(n_j)|^r\geq j^{-r/2-\eta}$. The latter series diverges. This single function therefore disproves forward Hausdorff–Young at every finite $p>2$.

At $p=\infty$ the same construction does not establish boundedness. A separate example is the indicator of $[0,\pi)$ on the circle. Its odd nonzero Fourier coefficients have magnitude $1/(\pi|n|)$, hence they are not absolutely summable despite the function being bounded.
