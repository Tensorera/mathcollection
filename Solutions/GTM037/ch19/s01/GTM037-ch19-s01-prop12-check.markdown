# Proposition 19.12. — Size of a generated substructure

**Label:** Proposition 19.12.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch19-elementary-equivalence.tex#L163)

**Status:** Solved

Put $\kappa=|X|+|\mathrm{Fmla}_{\mathcal L}|$. This is infinite. Start with $X_0=X$ and obtain $X_{n+1}$ by adjoining all values of all basic operations on finite tuples from $X_n$, including constant values. There are at most $\kappa$ operations and at most $\kappa$ finite tuples whenever $|X_n|\le\kappa$. Thus induction gives $|X_n|\le\kappa$ for every $n$.

The union of these stages is closed under every operation because each argument tuple is finite. Every closed set containing $X$ contains each stage, so this union is precisely $B$. Hence $|B|\le\aleph_0\kappa=\kappa$. Restricting the original operations and relations to $B$ gives the unique substructure on that universe.
