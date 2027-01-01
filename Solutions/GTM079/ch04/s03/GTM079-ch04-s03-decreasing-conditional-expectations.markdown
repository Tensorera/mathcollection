# Remarks after Lemma 4.6 (1)

**Label:** Remarks after Lemma 4.6 (1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s04-remarks.tex#L4) · [Lemma 4.6](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s03-conditional-entropy.tex#L226-L230)

Let $\mathcal F_n$ decrease, put $\mathcal F=\bigcap_{n\ge1}\mathcal F_n$, and let $P_n$ denote conditional expectation onto $\mathcal F_n$ in $L^2$. For $j\ge n$, the ranges satisfy $L^2(\mathcal F_j)\subseteq L^2(\mathcal F_n)$, so $P_jP_n=P_j$. Orthogonality gives

```math
\|P_nf-P_jf\|_2^2=\|P_nf\|_2^2-\|P_jf\|_2^2.
```

The squared norms decrease to a nonnegative limit. Hence $P_nf$ is Cauchy and converges in $L^2$ to some $g$. Choose a subsequence converging almost everywhere and take the pointwise limit where it exists, assigning zero elsewhere. For every fixed $n$ its tail consists of $\mathcal F_n$-measurable functions, so this version of $g$ is measurable for every $\mathcal F_n$, and therefore for their intersection.

For any $h\in L^2(\mathcal F)$, $\langle f-P_nf,h\rangle=0$ for every $n$. Passing to the limit proves $g=E(f\mid\mathcal F)$. This is the decreasing counterpart of Lemma 4.6. The malformed upper indices on line 4 are interpreted as the full infinite sequence specified by the limiting assertion.
