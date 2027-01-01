# Definition 27.5. — Atoms of the formula algebra

**Label:** Definition 27.5.

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch27-types.tex#L96)

**Status:** Solved

Equivalence over $\Gamma$ respects negation, conjunction and disjunction by truth tables, so these operations descend to the quotient, where the Boolean laws follow from tautologies. Its order satisfies $[\theta]\le[\varphi]$ exactly when $\Gamma\models\theta\to\varphi$. A nonzero element corresponds to a formula realizable in a model of $\Gamma$. Such an element is an atom exactly when every intersection $[\varphi]\land[\psi]$ is zero or $[\varphi]$, equivalently when $\varphi$ decides every $\psi$ over $\Gamma$. Having no atom below a nonzero element is precisely the stated atomless condition.

In the expansion by $m$ fresh names every sentence is a formula of the original language evaluated at those names, after harmless renaming of bound variables. Consequently consistency and completeness of $\Gamma\cup\{\varphi(\bar c)\}$ are equivalent to atomicity of $\varphi$. A complete consistent extension finitely axiomatized **over** $\Gamma$ and containing that assertion has a conjunction of extra axioms $\theta(\bar c)$ giving an atom below $[\varphi]$. Conversely any such atom supplies a one-sentence extension. This proves the atomless characterization with finite axiomatization understood relative to $\Gamma$.
