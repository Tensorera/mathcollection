# 10.1.5. Theorem (Prüfer's First Theorem). Independence of the lifts

**Label:** 10.1.5. Theorem (Prüfer's First Theorem). Independence of the lifts

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch03-s10-periodic-abelian-groups.tex#L56)

**Status:** Solved

Write $pG=\bigoplus_{i\in I}\langle a_i\rangle$ with nonzero generators, choose $px_i=a_i$, and let $|a_i|=p^{r_i}$. Then $|x_i|=p^{r_i+1}$, since $p^{r_i+1}x_i=0$ and $p^{r_i}x_i=p^{r_i-1}a_i\ne0$.

Suppose $\sum_i c_ix_i=0$ is a finite relation. Applying $p$ gives $\sum_i c_i a_i=0$, so $p^{r_i}\mid c_i$ by directness in $pG$. Write $c_i=p^{r_i}d_i$. Substitution into the original relation now gives

```math
0=\sum_i d_i p^{r_i-1}a_i.
```

Again by directness each term vanishes. Since $p^{r_i-1}a_i$ has order $p$, we obtain $p\mid d_i$. Hence $p^{r_i+1}\mid c_i$, so every original summand $c_ix_i$ vanishes individually. This proves $H=\bigoplus_i\langle x_i\rangle$.

The proof's later use of Exercise 10.1.4 for a complement $B$ is justified by $pG=pH\subseteq H$. Thus $pB\subseteq H\cap B=0$, making $B$ a group killed by $p$.
