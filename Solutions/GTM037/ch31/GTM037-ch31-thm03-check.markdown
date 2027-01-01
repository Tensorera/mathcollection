# Theorem 31.3 — Infinitary model existence

**Label:** Theorem 31.3.

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch31-infinitary-extensions.tex#L110)

**Status:** Solved

Starting with $\Gamma$, build an increasing sequence in $S$. Schedule every applicable rule with its premises and, for universal and conjunction rules, its specified instance. Schedule every primitive-term naming request as well. All possible requests generated from a countable stage are countable, since each formula has countably many subformulas and the language and names are countable. Dovetail these lists so every request is eventually considered after its premises have appeared. Apply (C2)–(C9), (C3') and (C4') to make the indicated extension. Let $H$ be the union. Every finite set of its members occurs at a common stage, so (C1) excludes complementary pairs. The scheduling gives all required instances and the selected witnesses.

Use the equivalence relation on names given by $c\sim d$ iff $c=d\in H$. Naming a constant and applying symmetry and replacement yield reflexivity, and replacement gives transitivity. Interpret a primitive term $t$ by the class of a name $c$ with $c=t\in H$, which exists by (C9). Symmetry and replacement give independence of that name and of the representatives of arguments. For relations take exactly the named tuples whose positive atom belongs to $H$. Replacement makes this well-defined. The same replacement rules reduce any closed atomic formula in $H$, or its negation, to one on names by successively naming innermost applications. Thus positive atoms in $H$ hold and negative ones hold by absence of their complements.

Induct on formulas in negation-normal form, using (C2) for negated composites. Conjunctions have all constituents in $H$, disjunctions have a chosen constituent there, and these facts hold for countable families as well. Existentials have a named witness and universals contain every named instance. Every domain element is named. Thus all members of $H$ hold in the constructed structure, in particular all of $\Gamma$.
