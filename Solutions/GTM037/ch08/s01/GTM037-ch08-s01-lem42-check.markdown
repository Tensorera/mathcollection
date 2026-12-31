# Lemma 8.42. (1)–(2)

**Label:** Lemma 8.42. (1)–(2)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch08-chapter-8-sentential-logic.tex#L815) · [Binary substitution](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch08-chapter-8-sentential-logic.tex#L817)

**Status:** Solved

The proof at line 813 reuses the double-prime notation for two different languages. Distinguish the one-variable and two-variable languages over $K$ from the ordinary negation-implication language over $P$. The right side of (2) at line 819 should evaluate the formula under the model assigning both substituted truth values.

For $r=1$ or $2$ let $\theta$ be a formula over variables $0,\ldots,r-1$ and connectives $K$, and let $\sigma_0,\ldots,\sigma_{r-1}$ be formulas over $P$ with those connectives. Given $h$ on $P$, put $v(i)=h^+(\sigma_i)$. We prove $h^+(\theta[\sigma_0,\ldots,\sigma_{r-1}])=v^+(\theta)$ by structural induction.

For an atom $i$, its substitution is $\sigma_i$, whose value is $v(i)$. For a connective $k$ of arity $d$ applied to $\theta_0,\ldots,\theta_{d-1}$, substitution preserves the outer connective and substitutes separately in its operands. The induction hypotheses give the same $d$ input truth values on both sides. Applying the same function $g_k$ yields equal results, including the case of a nullary connective if permitted.

The cases $r=1,2$ prove (1) and (2). In particular substituting formulas into the chosen representatives of negation and implication realizes exactly those truth operations. A further induction on ordinary formulas therefore shows that the recursively defined translation preserves every valuation, as required in (3).
