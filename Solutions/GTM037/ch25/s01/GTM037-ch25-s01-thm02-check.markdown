# Theorem 25.2 — Universal classes

**Label:** Theorem 25.2

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch25-s01-universal-sentences.tex#L10)

**Status:** Solved

Universal sentences pass to substructures because quantifier-free truth on their tuples is absolute, and to ultraproducts by Łoś's theorem. Conversely assume both closures and let $T$ contain all universal sentences true in $K$. For $A\models T$, name its elements and take the diagram of all true atomic and negated atomic sentences. Each finite fragment $D$ is realizable in some member $B_D$ of $K$. Otherwise replacing names by variables and universally closing the negation of the conjunction would give a member of $T$ false in $A$. Interpret unused names arbitrarily.

Choose an ultrafilter on the finite fragments containing each cone of fragments extending a given one. These cones have the finite intersection property by union. The ultraproduct of the expanded $B_D$ satisfies the whole diagram, since each literal holds on its cone. The names thus define an embedding of $A$ into the underlying ultraproduct, with inequalities ensuring injectivity and negative literals reflecting relations. Both closures give $A\in K$. This yields $K=\operatorname{Mod}T$, also covering empty $K$ since then $T$ is inconsistent.
