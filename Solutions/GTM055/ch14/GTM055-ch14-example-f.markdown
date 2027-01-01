# Chapter 14 · Example F.

**Label:** Example F.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex03-problems.tex#L550-L566)

**Status:** Solved

First suppose zero is internal to $C$. Then $0\in C$, and $M_x=\{s>0:x/s\in C\}$ is nonempty by internality and upward closed by convexity with zero. Thus $p(x)=\inf M_x$ is finite and nonnegative. For $t>0$, $M_{tx}=tM_x$ gives positive homogeneity, and $p(0)=0$. If $s>p(x)$ and $t>p(y)$, convexity gives $(x+y)/(s+t)\in C$ by combining $x/s$ and $y/t$ with weights $s/(s+t)$ and $t/(s+t)$. Taking infima gives subadditivity. Upward closure gives $\{p<1\}\subset C\subset\{p\leq1\}$.

For $x_0\notin C$ we have $p(x_0)\geq1$. The functional $f(tx_0)=t$ is dominated by $p$ for positive $t$ by homogeneity and for nonpositive $t$ by nonnegativity. Extend it by Proposition 14.6. The extension is nonzero and satisfies $f(x)\leq1=f(x_0)$ on $C$.

For general internal $z_0$ apply the result to $C-z_0$ and $x_0-z_0$. The resulting inequality $f(x-z_0)\leq f(x_0-z_0)$ simplifies by linearity to the desired separation.
