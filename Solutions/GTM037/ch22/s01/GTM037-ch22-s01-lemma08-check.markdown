# Lemma 22.8. — Independent axioms from a symbol condition

**Label:** Lemma 22.8.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch22-the-interpolation-theorem.tex#L282)

**Status:** Solved

Write $C(\rho)$ for the finite set of nonlogical symbols of $\rho$ and let $C=\bigcup_{\rho\in\Gamma}C(\rho)$. We may work in the reduct to $C$, since every structure for it expands arbitrarily to the full language. Thus equivalence of axiom sets and countermodels witnessing independence persist in the full language. If $C$ is countable, use 22.6. Otherwise let $\kappa=|C|$ and well-order $C$ in type $\kappa$.

Recursively for $\beta<\kappa$ choose $\varphi_\beta\in\Gamma$ containing the least symbol not yet covered by earlier choices. Fewer than $\kappa$ earlier finite symbol sets cannot exhaust $C$. Let $T_\beta=C(\varphi_\beta)\setminus\bigcup_{\alpha<\beta}C(\varphi_\alpha)$. These sets are nonempty and pairwise disjoint. They cover $C$, since at stage $\beta$ every symbol of index at most $\beta$ is covered, by induction. In particular each sentence meets only finitely many $T_\alpha$.

Define $p_\beta=(\bigwedge_{\alpha<\beta,\ C(\varphi_\beta)\cap T_\alpha\ne\varnothing}\varphi_\alpha)\to\varphi_\beta$. For each remaining $\chi\in\Gamma$ define $q_\chi=(\bigwedge_{\alpha<\kappa,\ C(\chi)\cap T_\alpha\ne\varnothing}\varphi_\alpha)\to\chi$. Empty antecedents are tautologies. Let $P$ and $Q$ be the respective sets of implications. The original theory entails all these implications. Conversely, transfinite induction on $\beta$ derives every $\varphi_\beta$ from $P$, since its antecedent involves only earlier chosen sentences. The implications in $Q$ then give every remaining member of $\Gamma$.

Fix $\beta$. Let $D_\beta$ be all sentences of $\Gamma$ whose symbols avoid $T_\beta$. Then $D_\beta\not\models\varphi_\beta$. Otherwise compactness gives a finite entailment violating (i), since $\varphi_\beta$ contains a symbol of $T_\beta$. If the finite premise set is empty, validity of $\varphi_\beta$ would also violate (i) by taking as premise any later chosen sentence avoiding a selected symbol of $T_\beta$ when available. More directly, one may first delete all valid members of $\Gamma$, which preserves its consequences and condition (i). Perform the construction on this reduced set, using its actual symbol set as $C$.

Choose a model of $D_\beta\cup\{\neg\varphi_\beta\}$. The antecedent of $p_\beta$ holds because all its earlier chosen sentences avoid $T_\beta$. Thus $p_\beta$ fails. Every other implication whose consequent avoids $T_\beta$ is true by its consequent. Every remaining implication has $\varphi_\beta$ among its antecedent conjuncts, since an earlier chosen sentence cannot meet $T_\beta$. It is therefore true as well. This proves that each $p_\beta$ is indispensable relative to all the other implications.

The distinct chosen consequents give $|P|=\kappa$, and $|Q|\le\kappa$ because the language has only $\kappa$ sentences. The two families are disjoint by their distinct consequents, using fixed syntactic parenthesization. Apply 22.7 with $Q$ as the first family and $P$ as the second. The resulting independent set axiomatizes the consequences of $\Gamma$.
