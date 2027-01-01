# Lemma 8.23. (truth-table verification)

**Label:** Lemma 8.23. (truth-table verification)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch08-chapter-8-sentential-logic.tex#L433) · [Axiom schemas](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch08-chapter-8-sentential-logic.tex#L84)

**Status:** Solved

Fix a valuation and let $a,b,c$ be the truth values of $\varphi,\psi,\chi$. An implication is false exactly when its premise is true and its conclusion false.

For A1, if $a=0$ the outer implication is true, while if $a=1$ the inner implication has true conclusion. For A2, falsity would require $a\to(b\to c)$ and $a\to b$ true and $a\to c$ false. The last forces $a=1,c=0$. The second then forces $b=1$, making the first false, a contradiction. For A3, falsity would require $b=1,a=0$ and $\neg a\to\neg b$ true. These values make its premise true and conclusion false, a contradiction.

Let $\Delta$ consist of all sentences true in every model of $\Gamma$. Every member of $\Gamma$ is in $\Delta$ by the definition of model, and the three checks give all logical axioms in $\Delta$. If $\alpha$ and $\alpha\to\beta$ belong to $\Delta$, every model of $\Gamma$ makes both true and hence makes $\beta$ true. Thus $\Delta$ is closed under detachment. Minimality of the theorem set gives $\Gamma\vdash\varphi\Rightarrow\Gamma\models\varphi$, including when there are no models.
