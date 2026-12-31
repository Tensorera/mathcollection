# Theorem 25.14. — Relative universal Horn preservation

**Label:** Theorem 25.14.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch25-s01-quasivarieties.tex#L77)

**Status:** Solved

Read the corrupted initial equality as product closure of $\operatorname{Mod}\Gamma$. Under (i), 25.10 supplies a universal $\chi$ equivalent to $\varphi$ over $\Gamma$. Distribute its matrix in conjunctive normal form to obtain finitely many universally closed clauses $C\to\bigvee_{j<m}D_j$ with atomic premises and atomic alternatives. Keep clauses with no positive alternative. For every other clause some $C\to D_j$ holds universally in $\operatorname{Mod}(\Gamma\cup\{\varphi\})$. Otherwise take a counterexample tuple for each alternative in a possibly different member. The finite product satisfies $\Gamma$ by hypothesis and $\varphi$ by (i), but its combined tuple satisfies $C$ and fails every alternative. This contradicts $\chi$. The conjunction of the chosen Horn strengthenings and retained negative clauses implies $\chi$ and follows from $\Gamma\cup\{\varphi\}$, proving (ii).

Conversely universal Horn sentences pass to substructures and binary products by restriction and coordinatewise atomic truth. The product satisfies $\Gamma$ by hypothesis, so the relative equivalence gives both assertions of (i).
