# Chapter 14 · Proposition 14.10.

**Label:** Proposition 14.10.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex03-problems.tex#L674-L692)

**Status:** Solved

Since $M$ is closed and $x_0\notin M$, the distance $d=\inf_{y\in M}\|x_0-y\|$ is positive. Every element of $M+\mathbb Cx_0$ has a unique representation $y+\lambda x_0$. Define $g(y+\lambda x_0)=\lambda$. For $\lambda\ne0$ we have $\|y+\lambda x_0\|=|\lambda|\|x_0+y/\lambda\|\geq |\lambda|d$, and the inequality also holds when $\lambda=0$. Thus $\|g\|\leq1/d$.

Choose $y_n\in M$ with $\|x_0-y_n\|\to d$. Since $g(x_0-y_n)=1$, we obtain $\|g\|\geq1/\|x_0-y_n\|$ for every $n$, giving the reverse inequality. Hahn–Banach extends $g$ to $E$ with norm $1/d$, preserving its vanishing on $M$ and its value one at $x_0$.
