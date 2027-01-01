# Lemma 14.24 — Satisfaction in a coded fiber (7)

**Label:** Lemma 14.24 (7)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch14-implicit-definability-in-number-theories.tex#L637)

**Status:** Solved

Write $D(a,y)$ for the auxiliary domain relation and $B_y=\{a:D(a,y)\}$. The relation of the fiber structure $\mathfrak B_y$ on a tuple $\bar a\in B_y^q$ is precisely the tagged relation $^0R_r^{q+1}(\bar a,y)$ in the ambient structure. Let $v_l$ be fresh for the original formula. For $x\in B_y^\omega$ replace the $l$th coordinate by $y$ in the ambient assignment.

Induct on $\chi$. Equality is unchanged because its variables are different from the fresh coordinate. A relation atom has the same truth value by the fiber definition and the extra final argument $y$. Boolean connectives preserve the equivalence by their truth clauses. For $\forall v_s\theta$, the translated formula is $\forall v_s(D(v_s,v_l)\to\theta')$. Here $s\ne l$, so modifying $s$ leaves the tag equal to $y$. The guard selects exactly the elements of $B_y$. The induction hypothesis on these assignments gives precisely the fiber's universal truth clause. This proves (7).

The source's atomic translation must append $v_l$, the fixed tag variable, in place of its printed $v_i$. The negation clause must read $(\neg\chi)'=\neg\chi'$.
