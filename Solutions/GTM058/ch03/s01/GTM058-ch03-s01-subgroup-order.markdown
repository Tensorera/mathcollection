# Chapter III, §1, embedded verification of divisibility of subgroup orders

**Label:** Chapter III, §1, embedded verification of divisibility of subgroup orders

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch03-s01-finite-fields.tex#L70)

**Status:** Solved

If $H$ is a subgroup of a finite group $G$, each left coset $gH$ has $|H|$ elements by the bijection $h\mapsto gh$. If $gH$ and $g'H$ intersect, then $gh=g'h'$ for some $h,h'\in H$, so $g^{-1}g'=h(h')^{-1}\in H$ and the two cosets coincide. Thus the distinct cosets partition $G$ into equal-sized sets, proving $|G|=[G:H]|H|$.

For $G=F^\times$ with $|F|=q$ and $H=\langle x\rangle$, this gives $\operatorname{ord}(x)\mid q-1$ and hence $x^{q-1}=1$. Multiplying by $x$ gives $x^q=x$, also true at zero.
