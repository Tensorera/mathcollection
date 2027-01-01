# 23.2.3. Example.

**Label:** 23.2.3. Example.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/back01-s23-ss23-non-nilpotent-nilalgebras.tex#L123)

**Status:** Solved

The bound for $n=3$ and $r_3\ge0$ imply $d-2\varepsilon\ge0$. Put $b=d-2\varepsilon$ and $c=d-\varepsilon$. Summing the geometric series gives

```math
\sigma=1-dt+\frac{\varepsilon^2t^2}{1-bt}
       =\frac{(1-ct)^2}{1-bt}.
```

For a formal variable $a$ of positive order, multiplying $\sum_{j\ge0}a^j$ by $1-a$ gives one, and squaring that sum gives $\sum_{j\ge0}(j+1)a^j$ by counting pairs of exponents. Hence $\sigma^{-1}=(1-bt)\sum_{j\ge0}(j+1)c^jt^j$. For $n\ge1$ its coefficient is

```math
(n+1)c^n-nbc^{n-1}=c^{n-1}(d+(n-1)\varepsilon)>0.
```

Its constant coefficient is one. The coefficient comparison in Theorem 23.2.2 works over real formal series as well, since the proof uses only formal identities and nonnegativity. Alternatively apply its part (ii) with the real majorant to obtain a nonnegative inverse directly for the integral relation-count series. Thus $F/I$ is infinite-dimensional.
