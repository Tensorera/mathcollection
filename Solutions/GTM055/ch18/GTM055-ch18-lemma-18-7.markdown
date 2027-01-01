# Chapter 18 · Lemma 18.7.

**Label:** Lemma 18.7.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L553-L615)

**Status:** Solved

Set $p_0(t)=0$ and recursively define real polynomials

$$p_{n+1}(t)=p_n(t)+\tfrac12(1-t-p_n(t)^2).$$

Fix $t\in[0,1]$ and write $s=\sqrt{1-t}$. Whenever $0\le p_n(t)\le s$, the increment $(s^2-p_n(t)^2)/2$ is nonnegative and

$$s-p_{n+1}(t)=(s-p_n(t))\left(1-\frac{s+p_n(t)}2\right)\ge0.$$

Induction gives $0\le p_n(t)\le p_{n+1}(t)\le s$. The pointwise limit must satisfy $s^2-p(t)^2=0$ by the recurrence, hence equals $s$ by nonnegativity. To see uniformity directly, given $\varepsilon>0$ the open subsets of $[0,1]$ where $\sqrt{1-t}-p_n(t)<\varepsilon$ form an increasing cover. Compactness gives a finite subcover and hence a single index whose set is the entire interval. All subsequent errors are uniformly below $\varepsilon$. This constructs the required sequence without using Stone–Weierstrass.
