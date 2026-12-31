# 20.7. Proposition — Embedded exercise

[Assignment](../../../../ConvertedLatex%28EN%29/GTM013/chapters/ch05-s23-some-hom-tensor-relations.tex#L88) · [Statement](../../../../ConvertedLatex%28EN%29/GTM013/chapters/ch05-s23-some-hom-tensor-relations.tex#L68)

**Status:** Solved

For ${}_R M$, $N_S$ and ${}_R U_S$, let $\gamma:M\to\operatorname{Hom}_S(N,U)$ be $R$-linear. Define $\eta(\gamma)(n)(m)=\gamma(m)(n)$. For fixed $n$, additivity and $\gamma(rm)(n)=r\gamma(m)(n)$ make this an $R$-linear map in $m$. For fixed $m$, $\gamma(m)(ns)=\gamma(m)(n)s$, so $n\mapsto\eta(\gamma)(n)$ is right $S$-linear with the pointwise action on $\operatorname{Hom}_R(M,U)$. This gives the asserted additive map of Hom groups.

Conversely, for $\alpha:N\to\operatorname{Hom}_R(M,U)$ define $\theta(\alpha)(m)(n)=\alpha(n)(m)$. Right $S$-linearity in $n$ and left $R$-linearity in $m$ follow from the corresponding properties of $\alpha$ and its values. Evaluating at each pair $(m,n)$ gives $\theta\eta=1$ and $\eta\theta=1$.

For maps $a:M'\to M$, $b:N'\to N$ and a bimodule map $c:U\to U'$, the two routes around the naturality diagram evaluate at $(n',m')$ to $c(\gamma(a(m'))(b(n')))$. This verifies naturality contravariantly in $M,N$ and covariantly in $U$, including each variable separately by taking the other two maps to be identities.
