# Application following Theorem 15.20 — Incompleteness of P

**Label:** Application following Theorem 15.20

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch15-s01-some-generalizations-of-the-concept-of-undecidability-and-their-relationships-to.tex#L396)

**Status:** Solved

Every standard arithmetic operation obeys the recursive equations of $P$. Each induction axiom is true because any subset of $\omega$ containing zero and closed under successor contains every natural number, also when the defining formula has fixed parameters. This proves condition (2). For condition (3), the finitely many noninduction axioms can be checked directly, and a candidate induction instance can be parsed and reconstructed from its induction formula by effective substitution and universal closure. Thus the axiom set $\Delta$ is recursive.

The relation $\operatorname{Proof}_\Delta(p,q)$ checking a finite proof with conclusion code $q$ is recursive, so let $C(p,q)$ syntactically define it in $P$. Apply 15.20 to $\neg\exists p\,C(p,q)$, obtaining a sentence $G$ with $P\vdash G\leftrightarrow\neg\exists p\,C(p,\overline{\ulcorner G\urcorner})$.

If $P\vdash G$, the standard code of a proof gives a provable positive instance of $C$, contradicting the fixed-point theorem and consistency. Hence there is no such proof. If $P\vdash\neg G$, the fixed point yields the existential proof assertion. By condition (2) it is true in standard arithmetic and has a natural-number witness. A false proof instance would have a provable negation by syntactic definability, so the witness must be a genuine proof code. This contradicts the first conclusion. Thus neither sign is provable, establishing incompleteness.
