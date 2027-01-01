# 5.14

**Label:** 5.14

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch05-s07-ex01-exercises.tex#L108)

## Solution

Use $v_\pi=(p-1)v_p$. Write $\varepsilon=a(1+y)$ with $y\equiv(b/a)\pi^c\pmod{\pi^{c+1}}$. For $j\ge2$, $v_\pi(y^j/j)\ge jc-(p-1)v_p(j)\ge jc-(j-1)\ge c+1$, using $(p-1)v_p(j)\le j-1$ and $c\ge2$. Hence $\log_p\varepsilon\equiv\log_p a+(b/a)\pi^c\pmod{\pi^{c+1}}$.

All conjugates of $\varepsilon/a$ are congruent to one modulo $\pi^c$. Summing their logarithms gives $-(p-1)\log_p a$, since the norm of the unit is a sign. Thus $v_\pi(\log_p a)\ge c$. As $\log_p a\in\mathbb Q_p$, its finite $\pi$-valuation is a multiple of $p-1$. The hypothesis $(p-1)\nmid c$ therefore raises this lower bound to $c+1$. The stated leading term follows, and its coefficient is a unit, so $v_p(\log_p\varepsilon)=c/(p-1)$.
