# Proposition 28.5 — Changing parameter bounds

**Label:** Proposition 28.5

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch28-saturated-structures.tex#L65)

**Status:** Solved

Use the chapter's intended convention that 0-saturation means realization of finitely satisfiable unary sets without additional parameters. Literally the bound $|X|<0$ in 28.1 would be vacuous, so this separate convention is needed for (iii).

(i) Every parameter set of size below $\mathfrak n\le\mathfrak m$ has size below $\mathfrak m$. The reverse implication takes $\mathfrak n=\mathfrak m$.

(ii) For an infinite limit cardinal $\mathfrak m$ and $|X|<\mathfrak m$, take $\mathfrak n=|X|^+<\mathfrak m$. Then $\mathfrak n$-saturation handles $X$. The converse follows by restriction.

(iii) Parameter-free unary formulas in the expansion naming $X$ are exactly the unary formulas with parameters from $X$ in the original structure, with unchanged interpretations. Quantifying over the indicated $X$ gives the equivalence for positive $\mathfrak m$.

(iv) For infinite $\mathfrak m$, any further parameter set $Y$ of size below $\mathfrak m$ has $|X\cup Y|<\mathfrak m$. Replace repeated names by one name per element and apply saturation of the original structure to this union.

If (iv) is meant for all finite bounds too, it fails. Take two disjoint copies of the integer successor chain with predecessor also named as an operation. Over one parameter all points in its orbit are named by terms, and points outside that orbit have one common type. Every finitely satisfiable unary set is realized there or restricts to a finite subset of the named orbit. Indeed the structure eliminates quantifiers by eliminating a variable equated to a translate of a remaining variable, or avoiding finitely many translates if there is no such equation. Thus it is 2-saturated. After naming one point and adding a parameter in the other orbit, the requirements to differ from every integer translate of both are finitely satisfiable and omitted.
