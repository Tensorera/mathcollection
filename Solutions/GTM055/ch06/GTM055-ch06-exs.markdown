# Chapter 6 · S.

**Label:** S.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L128-L130) · [Proposition 6.6](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L494-L506)

**Status:** Solved

**(i)** For real $t$ define

```math
q_n(t)=\operatorname{sgn}(t)2^{-n}\left\lfloor2^n\min(|t|,n)\right\rfloor,
```

with value zero at zero. This is a Borel function with finite range. If $f$ is measurable, $s_n=q_n\circ f$ is measurable and simple. Its sign agrees with that of $f$ whenever it is nonzero, and $|s_n|\le|f|$. For fixed $a\ge0$ the numbers $2^{-n}\lfloor2^n\min(a,n)\rfloor$ increase with $n$, since the truncation level increases and the finer dyadic grid contains every old grid point. Thus at each point $s_n$ increases from nonnegative values or decreases from nonpositive values as required by (b). If $|f(x)|\le N$ and $n\ge N$, no truncation occurs and the rounding error is below $2^{-n}$. This proves (c), pointwise convergence and uniform convergence on each bounded-value set. Hence (i) implies (iii). The implication (iii) to (ii) is immediate. For (ii) to (i), a pointwise limit equals the measurable function $\inf_N\sup_{n\ge N}s_n$ by [Problem C](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L15).

**(ii)** For measurable complex $f=u+iv$ the real and imaginary parts are measurable by continuity of the coordinate maps. Set $s_n=q_n(u)+iq_n(v)$. This is a measurable simple function with $|s_n|^2\le u^2+v^2=|f|^2$. If $|f|\le N$, both components have magnitude at most $N$, and for $n\ge N$ the error is at most $\sqrt2\,2^{-n}$. This proves pointwise convergence everywhere and uniform convergence wherever $f$ is bounded. The dyadic scale in line 130 appears as $2^{-\mathbf v}$ despite the index $N$ in the hint. The explicit sequence above uses the index $n$ consistently.
