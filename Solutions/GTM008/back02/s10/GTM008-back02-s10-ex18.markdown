# 18.

[Problem List, Section 10](../../../../ConvertedLatex%28EN%29/GTM008/chapters/back02-s10-problem-list-section-10.tex#L5) · [Definitions and forcing clauses](../../../../ConvertedLatex%28EN%29/GTM008/chapters/ch10-forcing.tex#L64)

**Status:** Solved

By Definition 10.2 the set $U_\varphi=\{p:p\Vdash\varphi\}$ is exactly the Boolean value of $\varphi$ in the regular open algebra. This applies to both limited and unlimited formulas.

For the recursive viewpoint, the negation clause says $p\Vdash\neg\varphi$ precisely when $[p]\cap U_\varphi=\varnothing$. Applying it twice gives

```math
p\Vdash\neg\neg\varphi\iff(\forall q\le p)(\exists r\le q)\ r\Vdash\varphi\iff p\in\operatorname{int}\overline{U_\varphi}.
```

Consequently regular openness is equivalent to $p\Vdash\varphi\iff p\Vdash\neg\neg\varphi$ for every $p$. Once persistence under stronger conditions is known, the forward implication is automatic and only double-negation elimination needs to be checked.
