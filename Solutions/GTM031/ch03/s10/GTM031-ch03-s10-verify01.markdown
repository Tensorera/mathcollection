# Chapter III, §10, verification of the module structure over the difference ring

**Label:** Chapter III, §10, verification of the module structure over the difference ring

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch02-ex03-exercises.tex#L166)

**Status:** Solved

Let $B$ be an ideal annihilating the module $M$ over $R$ and define $(a+B)x=ax$. Replacing $a$ by another representative changes the value by $bx$ for some $b\in B$, hence by zero. Writing $\bar a=a+B$, the original module laws give

```math
\begin{aligned}
 \bar a(x+y)&=ax+ay=\bar ax+\bar ay,\\
 (\bar a+\bar c)x&=(a+c)x=\bar ax+\bar cx,\\
 (\bar a\bar c)x&=(ac)x=a(cx)=\bar a(\bar cx),\\
 \bar1x&=1x=x.
\end{aligned}
```

The additive group is unchanged. These identities prove that $M$ is an $R/B$-module.
