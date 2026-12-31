# Theorem 18.29. — Truth in an ultraproduct

**Label:** Theorem 18.29.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch18-construction-of-models.tex#L449)

**Status:** Solved

Write $U$ for the ultraproduct, $q$ for the quotient map, and $X_\varphi=\{i:\mathfrak A_i\models\varphi[\mathrm{pr}_i\circ x]\}$. Induction on terms gives $t^U(q\circ x)=q(t^{\prod\mathfrak A_i}(x))$. The variable case is immediate and the operation step is the definition of quotient operations. By 18.14 the representative on the right has the required coordinate values.

For equality of terms the assertion follows from the definition of equality of classes. For atomic relations it follows from their quotient definition. Negation replaces a truth set by its complement, conjunction by intersection and disjunction by union. The ultrafilter alternative, intersection closure and 18.17(ii) give precisely the corresponding Boolean truth conditions.

For $\exists v_j\psi$, a witnessing class $[y]$ in $U$ gives by induction a member of $F$ on which $y(i)$ witnesses the formula in the factors. Thus $X_{\exists v_j\psi}\in F$. Conversely, if this set belongs to $F$, choose a witness at each of its indices and any element elsewhere, producing a product tuple $y$. The truth set for $\psi$ with the changed assignment contains $X_{\exists v_j\psi}$, so induction makes $[y]$ a witness in $U$. Universal quantification follows by negation of an existential negation. This completes the induction.
