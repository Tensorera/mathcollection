# Chapter 17 · Null space and almost-everywhere classes

**Label:** If $(X, \mathbf{S}, \mu)$ is a measure space

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L258-L260)

**Status:** Solved

Let $N$ consist of measurable functions vanishing almost everywhere. It is linear because a finite union of null sets is null. For finite $p$, if $\int|f|^p\,d\mu=0$ then each $\{|f|>1/n\}$ is null by the integral lower bound $n^{-p}\mu(\{|f|>1/n\})$. Their union is $\{f\ne0\}$. The converse follows by integration over a null set. At $p=\infty$ the same level sets give the equivalence with essential supremum zero.

Thus the common kernel is $N$, and two functions have the same coset exactly when they agree almost everywhere. The reverse triangle inequality gives identical pseudonorms on each coset, yielding a genuine norm on the quotient. A function defined and measurable on a measurable conull subset can be extended by zero on its complement. Any two such extensions agree almost everywhere on their common conull domain when the original representatives agree there, so the convention is well-defined.
