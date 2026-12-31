# GTM027 · Chapter 5 · R

- **Statement:** [ch05-ex01-problems.tex, R](../../../../ConvertedLatex%28EN%29/GTM027/chapters/ch05-ex01-problems.tex)
- **Status:** Solved

(a) Maximality gives upward closure among closed sets and closure under finite intersections since adjoining these preserves finite intersection. Every excluded closed set misses a member by taking a finite intersection witnessing nonadmissibility. Intersect witnesses for two exclusions to exclude their union.

(b) The singleton $\{x\}$ belongs by $T_1$ and prevents adding any closed set missing $x$. This proves maximality and distinguishes the families.

(c) The exclusion test in (a) for $X\setminus U$ gives exactly membership in $U^*$. Thus the complement formula follows. The two binary identities follow by De Morgan using intersection closure, upward closure and the union exclusion rule.

(d) A family of basic closed complements with finite intersection property corresponds to closed sets in $X$ having that property since every finite list occurs together in some maximal family. Extend them to a maximal family by Zorn (chain unions preserve finite intersection), giving a common point. Hence every basic cover has a finite subcover, sufficient by refinement. Singleton witnesses give $\phi^{-1}(U^*)=U$, hence an embedding. Every nonempty basic open has a nonempty witness and contains the image of each point therein, proving density.

(e) Distinct families contain disjoint members by the exclusion test. Separate those by disjoint opens and apply the star operation using (c).

(f) In a compact interval containing the range intersect $\overline{f[A]}$ over $A\in\alpha$. Finite intersection gives existence. Each surviving $t$ forces $f^{-1}(V)\in\alpha$ for every closed neighborhood $V$ of $t$, since this closed preimage meets every member. Disjoint closed neighborhoods thus give uniqueness. The resulting value agrees at principal families. Given an open neighborhood of the value, choose a smaller open interval with closure inside. The star of its preimage contains $\alpha$ by the closed neighborhood test and all its families have values in that closure by their witnesses. This proves continuity.

(g) Apply 5.P using (d,f) and the assumed Hausdorff property.
