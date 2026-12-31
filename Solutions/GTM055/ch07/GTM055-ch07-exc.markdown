# Chapter 7 · C.

**Label:** C.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L21) · [Axioms](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L155-L171) · [Example G](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L278)

**Status:** Solved

Let $L$ be a real Lebesgue integral on $\mathcal L$. On $\mathcal L^+=\{u+iv:u,v\in\mathcal L\}$ define $L^+(u+iv)=L(u)+iL(v)$. This is complex linear by the scalar multiplication rule. For $f=u+iv\in\mathcal L^+$, the measurable real function $|f|$ belongs to $\mathcal L$ because $|f|\le|u|+|v|$. If measurable $g$ satisfies $|g|\le|f|$, its two real components are dominated by $|f|$, hence belong to $\mathcal L$. Choose $a$ of modulus one with $aL^+(g)=|L^+(g)|$. Positivity and monotonicity of the real integral give

```math
|L^+(g)|=L(\operatorname{Re}(ag))\le L(|g|)\le L(|f|)=L^+(|f|).
```

Thus (L1) holds. If $f_n=u_n+iv_n$ is Cauchy in the mean for $L^+$, each real component is Cauchy in the mean for $L$ by $|u_n-u_m|,|v_n-v_m|\le|f_n-f_m|$. Pointwise convergence of $f_n$ gives convergence of the components. Applying real (L2) separately proves both components of the limit belong to $\mathcal L$ and their integrals converge. This is complex (L2).

Conversely a complex Lebesgue integral restricts to a real one since its values on real functions are real by positivity and decomposition into positive and negative parts, and both axioms restrict. Its domain is closed under real and imaginary parts by (L1). Every function is therefore the sum of a real member and $i$ times a real member, and complex linearity recovers the original integral from its restriction. This proves both assertions.
