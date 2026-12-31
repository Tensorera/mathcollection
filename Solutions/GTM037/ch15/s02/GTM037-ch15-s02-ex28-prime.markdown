# Exercise 15.28'.

**Label:** 15.28'.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch15-s02-ex01-exercises.tex#L84) · [Construction after 15.20](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch15-s01-some-generalizations-of-the-concept-of-undecidability-and-their-relationships-to.tex#L408)

**Status:** Solved

Let $M=(\omega,+,\cdot,s,0)$ be standard arithmetic, let $b=\ulcorner\psi\urcorner$, and let $C(p,q)$ syntactically define the recursive relation that $p$ codes a proof from the chosen recursive axioms of $P$ with conclusion code $q$. The construction gives

$$P\vdash\psi\leftrightarrow\neg\exists p\,C(p,\mathbf b).$$

Every axiom of $P$ is true in $M$, including every induction instance, so this biconditional holds in $M$. For every natural number $n$, if $n$ is a proof code of $\psi$, syntactic definability gives $P\vdash C(\mathbf n,\mathbf b)$, hence $M\models C(\mathbf n,\mathbf b)$. If $n$ is not such a code, it gives $P\vdash\neg C(\mathbf n,\mathbf b)$, hence $M\models\neg C(\mathbf n,\mathbf b)$. There are no further elements of $M$ beyond these numeral values.

Since $P\nvdash\psi$, no natural number is the code of a proof of $\psi$. Consequently $M\models\forall p\neg C(p,\mathbf b)$. The fixed-point biconditional now gives $M\models\psi$. The structure in the exercise is understood as standard arithmetic, as specified in the cited construction.
