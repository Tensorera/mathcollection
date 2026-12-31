# Definition 15.7 — Effective finite-model obstruction (†)

**Label:** Definition 15.7 (†)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch15-s01-some-generalizations-of-the-concept-of-undecidability-and-their-relationships-to.tex#L16)

**Status:** Solved

Let $V$ be the codes of logically valid sentences and $M_\Gamma$ the codes of sentences falsified in some finite model of $\Gamma$. Fix a productive function for the effectively inseparable pair $(V,M_\Gamma)$. Given finite axioms for $\Delta$, form uniformly the r.e. sets $U$ of codes of its theorems together with all nonsentence codes, and $W$ of sentence codes having a finite countermodel of $\Delta$. The latter enumeration is the procedure of (*).

We have $V\subseteq U$ and $M_\Gamma\subseteq W$ because every finite model of $\Gamma$ models $\Delta$. Soundness gives $U\cap W=\varnothing$. Apply the productive function to indices of $U,W$. Its output avoids $U$, so it codes a sentence $\theta$ outside $\Delta$. It avoids $W$, so every finite model of $\Delta$ satisfies $\theta$. This is the asserted effective procedure. The use of $W$ rather than an enumeration of $M_\Gamma$ avoids any need for $\Gamma$ itself to have finite axioms.
