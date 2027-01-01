# 15.5.5 (kth powers for p > 2k)

**Label:** 15.5.5 (kth powers for p > 2k)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s05-sets-of-type-p-q-and-of-type-lambda-p.tex#L189-L200)

Let $E=\{j^k:j\geq1\}$ and $p>2k$. Choose $1/p<\alpha\leq1/(2k)$, which is possible by the strict inequality. This gives $0<\alpha<1$. The decreasing cosine coefficients $a_n=n^{-\alpha}$ satisfy $\sum n^{p'-2}a_n^{p'}<\infty$ since $p'(1-\alpha)<1$ is equivalent to $\alpha p>1$. The monotone-coefficient theorem therefore gives $f\in L^{p'}$ with this cosine series. Its coefficient at $j^k$ is $j^{-k\alpha}/2$, so $\sum_{n\in E}|\widehat f(n)|^2=\tfrac14\sum_{j\geq1}j^{-2k\alpha}=\infty$. Criterion 15.5.4(f) rules out $E\in\Lambda(p)$.

One can also see the obstruction directly with $P_M=\sum_{j\leq M}e^{ij^kx}$. On $|x|\leq1/(2M^k)$ its real part is at least $M\cos(1/2)$, whence $\|P_M\|_p\gg M^{1-k/p}$. Parseval gives $\|P_M\|_2=\sqrt M$. The ratio is unbounded for $p>2k$, contradicting type $(2,p)$.
