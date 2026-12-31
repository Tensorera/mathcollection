# Lemma 24.18. — Derived rules for equations

**Label:** Lemma 24.18.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch24-equational-logic.tex#L243)

**Status:** Solved

Write $s\sim t$ for derivability of $s=t$. (i) Substitute $s$ for $v_0$ in the initial reflexive equation. (ii) Apply 24.17(iv) to $t\sim t$ and $s\sim t$ to get $t\sim s$. (iii) From $t\sim r$ obtain $r\sim t$ by (ii), then use $s\sim t$ and $r\sim t$ in 24.17(iv).

(iv) Replace arguments in order, one at a time. At position $i$, apply 24.17(v) to $s_i\sim t_i$ with distinct fresh variables in every other position. Substitute the already changed terms $t_j$ for $j<i$ and the unchanged terms $s_j$ for $j>i$. Freshness ensures that these substitutions do not interfere. Transitivity joins the resulting equations. A nullary operation needs only (i).
