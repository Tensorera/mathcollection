# Chapter 1, Section 5, 5.36 Lemma. (natural transformation check)

**Label:** 5.36 Lemma. (natural transformation check)

[Source, lines 385–391](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch01-s05-infinitary-theories.tex#L385) · [Lawvere theory, 5.35](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch01-s05-infinitary-theories.tex#L350)

**Status:** Solved

For the injection $j_i:m_i\to m$ and $\gamma_i\in Tm_i$, define $\alpha_i=Tj_i(\gamma_i)$. The indicated composite at a set $Y$ sends $k:m\to Y$ to $T(kj_i)(\gamma_i)=Tk(\alpha_i)$. For $u:Y\to Z$, applying $Tu$ gives $T(ukj_i)(\gamma_i)$, precisely the result of first replacing $k$ by $uk$. This proves naturality, and evaluation at $1_m$ proves uniqueness of $\alpha_i$.

There is a cardinality issue in line 385. The supremum of the $m_i$ need not be their disjoint-union cardinal, for example two singleton sets have supremum $1$ and disjoint union of size $2$. Use $m=\sum_{i\in n}m_i$ instead. In the bounded case this is below the regular rank by regularity, and in the unbounded case every cardinal is allowed. The coproduct injections now exist as required. With $hj_i=g_i$, the component at $h$ is $Tg_i(\gamma_i)=f_i$, so applying $\widehat\beta$ gives $Tf(\beta)=\overline x$ as claimed.
