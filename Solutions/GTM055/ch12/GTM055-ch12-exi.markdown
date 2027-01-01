# Chapter 12 · I.

**Label:** I.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex02-problems.tex#L136)

**Status:** Solved

The printed assertion of uniform continuity on $E$ must initially refer to the domain $L$. By continuity at zero, for each $\varepsilon>0$ there is $r>0$ such that $q_E(z)<r$ for $z\in L$ implies $q_F(Tz)<\varepsilon$. Applying this to $z=x-y$ gives uniform continuity on $L$ by invariance of the metrics.

For $x\in\overline L$ choose $x_n\in L$ with $x_n\to x$. The sequence $Tx_n$ is Cauchy, so define $\widetilde T x=\lim_nTx_n$ in the complete target. Interlacing two choices proves independence. Continuity of the linear operations permits passage to the limit on $ax_n+by_n$, giving linearity. Using the uniform continuity estimate with tolerance $\varepsilon/2$ and approximating each of two points of distance below $r/2$ by points of $L$ proves the extension uniformly continuous. Density and uniqueness of limits give uniqueness.

For maps between arbitrary quasinormed spaces embed the domain and target isometrically in their completions. Apply the result to the dense domain copy with target the completed $F$-space to get the claimed unique extension. In the normed case $\|\widetilde Tx\|=\lim_n\|Tx_n\|\le\|T\|\lim_n\|x_n\|=\|T\|\|x\|$. Restricting back to $L$ gives the reverse operator norm inequality.
