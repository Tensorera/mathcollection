# Appendix, §2.1 — construction of the Jordan–Hölder filtration

**Label:** Appendix, §2.1 — construction of the Jordan–Hölder filtration

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/back01-s02-moduli-spaces-of-vector-bundles.tex#L101)

Let $E$ be semistable of slope $\mu$. If it is stable, use the filtration $0\subset E$. Otherwise there is a proper nonzero subbundle of slope $\mu$. Choose one, $F$, of minimal positive rank among all subbundles of that slope. Any nonzero proper subbundle of $F$ has slope at most $\mu$ by semistability of $E$. Equality would contradict the rank choice, so $F$ is stable.

Set $Q=E/F$. Additivity gives $\mu(Q)=\mu$. If a subbundle $B\subset Q$ had slope greater than $\mu$, its inverse image $A\subset E$ would be an extension of $B$ by $F$, giving $\deg A>\mu\operatorname{rk}A$. This contradicts semistability. Thus $Q$ is semistable of slope $\mu$. Induct on its smaller rank and lift the resulting filtration by inverse images. Appending $0\subset F$ produces the requested finite filtration with stable successive quotients of slope $\mu$.
