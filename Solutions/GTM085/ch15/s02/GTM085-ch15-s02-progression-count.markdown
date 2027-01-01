# 15.2.8 (arithmetic progression bound and examples)

**Label:** 15.2.8 (arithmetic progression bound and examples)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s02-construction-and-examples-of-sidon-sets.tex#L261-L273)

**Source defect.** The constant in (15.2.11) cannot literally be the Sidon constant $B_E$ defined in 15.1.3. For $E=\{1,2,3\}$, Parseval and Cauchy–Schwarz give $B_E\leq\sqrt3$, whereas $\alpha_E(3)=3>\sqrt3\log3$. The correct general estimate is $O(B_E^2\log N)$ with an absolute implied constant.

To prove this let $J\subset\{1,\ldots,N\}$ be the indices of terms in $E$ of a progression $a+bj$ with $b\ne0$, and put $m=|J|$. The map $x\mapsto bx$ is onto the circle, and modulation by $e^{iax}$ preserves magnitude. Hence for every sign choice and $P(x)=\sum_{j\in J}\epsilon_je^{ijx}$ we have $m\leq B_E\|P\|_\infty$. Suppose $m>0$.

For independent symmetric signs and fixed $x$, the exponential estimate $\cosh u\leq e^{u^2/2}$ applied to real and imaginary parts gives $\Pr(|P(x)|>t)\leq4e^{-t^2/(4m)}$. Take an equally spaced grid of $L=\lceil 4\pi N\rceil$ points. Bernstein's polynomial derivative inequality gives $\|P'\|_\infty\leq N\|P\|_\infty$. Every point lies within $\pi/L$ of a grid point, so $\|P\|_\infty\leq2\max_{\mathrm{grid}}|P|$. With $t=2\sqrt{m\log(8L)}$ the union bound gives probability at most $1/2$ that any grid value exceeds $t$. Some signs therefore satisfy $\|P\|_\infty\leq4\sqrt{m\log(8L)}$. Substitution yields $m\leq16B_E^2\log(8L)$, proving the claimed order uniformly in the progression.

For $E=\{2^j:j\geq0\}$ and $N=2^k$, the progression $1,\ldots,N$ contains $k+1>\log N/\log2$ members. The progression $-N,\ldots,N$ gives $|E\cap[-N,N]|=O_E(\log N)$ for every Sidon set. A nonconstant integer-valued polynomial of degree $d$ is eventually strictly monotone on the positive integers and has $|P(j)|\leq Cj^d$ for $j\geq1$. Its range consequently contributes at least a constant times $N^{1/d}$ distinct values in $[-N,N]$ for all large $N$, contradicting the logarithmic bound.
