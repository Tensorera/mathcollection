# Analytical hierarchy (quantifier collapsing)

**Label:** Analytical hierarchy (quantifier collapsing)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch07-s01-partial-recursive-functionals.tex#L42)

**Status:** Solved

The assertion concerns finite second-order prefixes over $\omega$ with a recursive matrix. We explain why they can be replaced by alternating function quantifiers followed by one numerical quantifier, allowing an increase in the number of function blocks.

First replace numerical quantifiers by function quantifiers of the same kind. A numerical variable $x$ can be replaced throughout by $F(0)$ for a fresh function variable $F$, since evaluation at zero maps $\omega^\omega$ onto $\omega$. Thus both $\exists x$ and $\forall x$ are preserved by the corresponding quantifier over $F$. This works at each original position in the prefix, so the dependence on earlier variables is unchanged. Replacing a numerical argument by an oracle value at a fixed position preserves recursiveness of the matrix.

Next combine adjacent function quantifiers of the same kind. For a block of $r>0$ functions use one function $H$, decoding $F_i(t)=H(rt+i)$ for $i<r$. This is a bijection between a single function and an ordered $r$-tuple of functions, with recursive coordinate access. Consequently both simultaneous universal and simultaneous existential quantification are preserved. The remaining function blocks alternate.

If necessary append a vacuous numerical quantifier, which changes no truth value because $\omega$ is nonempty. A vacuous initial function quantifier can likewise be inserted to obtain a chosen initial polarity. These transformations prove the claimed availability of the prefix form. They do not assert preservation of a previously fixed minimal hierarchy level under arbitrary replacements.
