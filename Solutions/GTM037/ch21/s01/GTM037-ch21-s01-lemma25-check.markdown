# Lemma 21.25. — Adjoining constants preserves model completeness

**Label:** Lemma 21.25.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch21-complete-theories.tex#L256)

**Status:** Solved

A model of $\Gamma$ expands by arbitrary choices of values for the new constants, so consistency is preserved. Let $\mathfrak A'\subseteq\mathfrak B'$ be expanded models. Their reducts satisfy $\mathfrak A\subseteq\mathfrak B$, hence $\mathfrak A\preccurlyeq\mathfrak B$ by model completeness.

Given an expanded formula, replace its finitely many new constants by fresh variables after renaming bound variables to avoid capture. The resulting original-language formula is evaluated with the interpretations of the replaced constants as additional parameters. These interpretations agree in both structures and belong to $A$. Elementarity of the reducts gives agreement on the resulting formula, and therefore on the original expanded formula. Thus $\mathfrak A'\preccurlyeq\mathfrak B'$. The reverse implication from elementary substructure to substructure is 19.15.
