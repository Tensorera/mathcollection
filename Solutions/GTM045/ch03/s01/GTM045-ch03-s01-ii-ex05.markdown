# II. The method of indicators. 5.

**Label:** II. The method of indicators. 5.

[Source](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch03-s01-ss01-the-method-of-indicators.tex#L87)

**Status:** Solved

Let $D(t)$ denote $-m\Delta(J(k)/k)$ at $R=t$, where $1\le k<m$. Since $J(k)=1-\binom tk/\binom mk$ there, $D(m)=0$ and Pascal's identity gives

```math
D(t-1)-D(t)=\frac{\binom{t-1}{k-1}}{\binom{m-1}{k-1}}-\frac{\binom{t-1}k}{\binom{m-1}k}=\frac{\binom{m-k-1}{t-k}}{\binom{m-1}{t-1}}
```

for $k\le t\le m-1$. The difference vanishes for $t<k$ and $t=m$. Summing from $R+1$ through $m$ proves (a), since $1-I_{(t)}$ indicates $R<t$. This proves (c) and bounding a single term by the full sum proves (b) with $t-k$ in the denominator's lower index. Line 95 has an unbound $r$ in place of $t$.

Write $a_k=S_k/\binom mk$. Expectation shows $(1-a_1)\ge(1-a_2)/2\ge\cdots\ge(1-a_m)/m$, equivalently $(k+1)a_k-ka_{k+1}\le1$.
