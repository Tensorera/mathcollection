# Chapter 14 · Theorem 14.3 (Hahn–Banach Theorem).

**Label:** Theorem 14.3 (Hahn–Banach Theorem).

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex03-problems.tex#L327-L352)

**Status:** Solved

On the underlying real space of $M$ put $g=\operatorname{Re}f$. Clearly $\|g\|\leq\|f\|$. For each $x$ choose $|\lambda|=1$ with $\lambda f(x)=|f(x)|$. Then $|f(x)|=g(\lambda x)\leq\|g\|\|x\|$, proving equality. Extend $g$ to a real-linear $g_0$ of the same norm by real Hahn–Banach.

Define $f_0(x)=g_0(x)-i g_0(ix)$. Real linearity of $g_0$ gives additivity and real homogeneity. Also $f_0(ix)=g_0(ix)+ig_0(x)=if_0(x)$, which gives homogeneity for every $a+ib$ by additivity. On $M$ one has $g(ix)=-\operatorname{Im}f(x)$, so $f_0$ extends $f$. Applying the same unit-scalar argument to $f_0$ and its real part gives $\|f_0\|=\|g_0\|=\|f\|$.
