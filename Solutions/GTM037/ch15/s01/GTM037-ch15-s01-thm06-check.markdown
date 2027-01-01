# Theorem 15.6 — Ershov's characterization

**Label:** Theorem 15.6

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch15-general-theory-of-undecidability.tex#L81)

**Status:** Solved

Suppose first that $\Gamma$ is consistent and decidable. Effectively list the sentences $\sigma_m$. For each $m$, start the completion procedure of 15.5 with the additional premise $\neg\sigma_m$ if $\sigma_m\notin\Gamma$, and with no additional premise otherwise. The former extension is consistent by completeness of first-order deduction, since $\Gamma\not\models\sigma_m$. The finite-premise tests are uniform in $m$ and the stage number. Thus the resulting complete consistent theories $\Theta_m$ have a uniform decision algorithm. Enumerating the sentences accepted by that algorithm, with a fixed theorem for padding, gives a binary recursive $f$ whose $m$th row enumerates an axiom set for $\Theta_m$.

Every $\Theta_m$ contains $\Gamma$. Conversely a sentence outside $\Gamma$ is excluded by the completion started at its own index. Therefore $\Gamma=\bigcap_m\Theta_m$.

For the converse enumerate the theorems of $\Gamma$ using its recursive axiomatization. On input a sentence $\sigma$, simultaneously enumerate proofs from every row of $f$, dovetailing the row and stage numbers. A row need only use the finite portion of its enumerated axiom list seen at the current stage. If $\sigma$ appears in the first enumeration, accept. If $\neg\sigma$ appears in any row, reject. If $\sigma\notin\Gamma$, some $\Theta_m$ omits it and hence proves its negation by completeness. If $\sigma\in\Gamma$, every consistent row theory contains it and none proves its negation. Exactly one outcome eventually occurs. Invalid sentence codes are rejected immediately. This proves decidability.
