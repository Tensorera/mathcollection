# Chapter 5 · F.

**Label:** F.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L99-L111) · [Proposition 5.5](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L574-L584)

**Status:** Solved

First suppose $\alpha$ is smooth. For a tagged partition let $s(t)=f(\alpha(\tau_i))$ on its $i$th open subinterval, with arbitrary endpoint values. The fundamental theorem of real calculus applied to the real and imaginary parts of $\alpha$ gives

```math
S=\sum_i f(\alpha(\tau_i))(\alpha(t_i)-\alpha(t_{i-1}))=\int_a^b s(t)\alpha'(t)\,dt.
```

Uniform continuity of $f\circ\alpha$ makes the difference between $s$ and $f\circ\alpha$ uniformly small away from partition points as the mesh tends to zero. The resulting integral error is bounded by that tolerance times $\int_a^b|\alpha'(t)|\,dt$, which is finite. Partition points do not affect the integral. Passing to the limit proves the formula. Subdivision at the finitely many smooth pieces and additivity give the piecewise smooth case.

If $F'=f$ on $\Delta$, the chain rule on each smooth piece gives $(F\circ\alpha)'=(f\circ\alpha)\alpha'$. Integration and telescoping yield $\int_\alpha f\,d\zeta=F(\lambda_1)-F(\lambda_0)$ on every piecewise smooth arc. For any rectifiable arc in $\Delta$, [Problem D(iii)](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L79-L85) gives polygonal approximations in $\Delta$ with the same endpoints and arbitrarily close integrals. Their integrals all equal this same endpoint difference, hence so does the original integral. For a closed arc the difference is zero, proving Proposition 5.5.
