# 15.1.4, Remark (11)

**Label:** 15.1.4, Remark (11)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s01-introduction-of-sidon-sets.tex#L264-L269)

Suppose a bounded linear right inverse $V:c_0(E)\to L^1(T)$ exists for infinite $E$. Choose distinct $n_1,\ldots,n_m\in E$ and put $f_j=V1_{\{n_j\}}$. Then $\widehat f_j(n_j)=1$, whence $\|f_j\|_1\geq1$. For every choice of signs $\epsilon_j$, linearity gives $\|\sum\epsilon_jf_j\|_1\leq\|V\|$.

Average over independent symmetric signs. For scalars $a_j$, the second moment of $X=\sum\epsilon_ja_j$ is $S=\sum|a_j|^2$ and its fourth moment is at most $3S^2$ by pairing indices. Hölder gives $S\leq(\mathbb E|X|)^{2/3}(\mathbb E|X|^4)^{1/3}$, so $\mathbb E|X|\geq\sqrt{S/3}$. Apply this pointwise and integrate. Minkowski for the Euclidean norm gives

```math
\|V\|\geq\frac1{\sqrt3}\int\left(\sum|f_j|^2\right)^{1/2}dm\geq\frac1{\sqrt3}\left(\sum\|f_j\|_1^2\right)^{1/2}\geq\sqrt{m/3}.
```

Here $m$ in $dm$ denotes normalized Haar measure and the integer $m$ counts the chosen indices. Arbitrarily large finite selections contradict boundedness.
