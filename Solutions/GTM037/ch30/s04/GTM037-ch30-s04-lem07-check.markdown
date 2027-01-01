# Lemma 30.7 — Satisfaction under the first-order translation

**Label:** Lemma 30.7.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s04-theory-of-types.tex#L205)

**Status:** Solved

Use fresh auxiliary variables at every application, writing individual variables for argument type $o$. Equality of two variables is unchanged. For a relation variable and a constant of the same type, the first-order pointwise biconditional tests equality of their extensions. In the associated structure both extensions vanish off the appropriate product, so the unrestricted universal test is equivalent to equality. The same argument treats two constants.

In an application, each auxiliary equality forces its argument variable to have the value of the corresponding term. For a relation constant used as an argument, guard that auxiliary variable by its type predicate. This guard is necessary for the printed translation when the constant is empty, since otherwise an object outside the sort also has an empty membership section. With the guard, extensional equality determines the correct object. The final $S^\tau$ atom then tests precisely membership in the assigned relation, and the corresponding constant atom tests membership in the interpreted relation. Conversely the actual term values supply witnesses.

Boolean connectives preserve the equivalence by induction. For a universal variable of type $\tau$, the guarded first-order quantifier tests precisely the elements of $T^\tau=G^\tau$. The induction hypothesis applies to every updated assignment. This proves the lemma with the indicated typing convention. In the associated structure one can also omit auxiliary guards when the final atom itself enforces their types, as the displayed $S$ and interpreted constants do here.
