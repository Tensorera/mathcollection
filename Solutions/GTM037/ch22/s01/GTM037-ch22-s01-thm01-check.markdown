# Theorem 22.1 — Craig interpolation and the consistency-family checks

**Label:** Theorem 22.1

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch22-the-interpolation-theorem.tex#L7)

**Status:** Solved

Restrict attention to the finite union of the vocabularies of $\varphi$ and $\psi$ and add countably many fresh constants $C$. Write $L_0,L_1$ for the two vocabularies enlarged by all those constants and $L_c$ for their intersection. Call a pair of finite sentence sets $D_i\subseteq\mathrm{Sent}_{L_i}$ compatible if no $L_c$-sentence $\theta$ satisfies $D_0\models\theta$ and $D_1\models\neg\theta$. This is equivalent to the common-consequence condition in the text. Use the unions of compatible pairs for the consistency family, taking sentences in the expanded language as required by the use of $C$.

For (C1) an internal contradiction separates the two sides by a logical contradiction or tautology. A contradictory pair split between the sides is itself in the common language and also separates them. For (C2), (C3), (C5) and (C7) add the indicated logical consequence on the side containing its premise. Its addition changes no consequence of that side.

For (C4), suppose $\alpha\lor\beta\in D_0$ and both prospective extensions were separated by common sentences $\theta_\alpha,\theta_\beta$. Then $D_0\models\theta_\alpha\lor\theta_\beta$ and $D_1\models\neg(\theta_\alpha\lor\theta_\beta)$, a contradiction. If the disjunction lies on side one, interchange the sides.

For (C6) take $\exists x\,\rho(x)\in D_0$ and a constant $c$ unused on either side. If adding $\rho(c)$ separated the pair by $\theta(c)$, then $D_0\models\exists x\,\theta(x)$ while $D_1\models\forall x\neg\theta(x)$, using freshness and replacing occurrences of $c$ by a fresh variable. This contradicts compatibility. The argument also works when the separator does not mention $c$. For (C9), choose a fresh $c$ and add $c=t$ on a side whose vocabulary contains the primitive term $t$. The same argument applies since $\exists x(x=t)$ is valid.

For (C8), when the equality and the formula instance lie on one side, add the substituted instance there by equality substitution. If they lie on opposite sides, the term is common whenever the substituted variable actually occurs freely. The equality is then a common sentence entailed by one side. Adding it to the other side preserves compatibility. Indeed, if $D_0\models e$ and $D_1\cup\{e\}\models\neg\theta$ while $D_0\models\theta$, then $e\land\theta$ separates the original pair. The reversed orientation is symmetric. Now perform substitution on that side. If the substituted variable is absent, nothing changes.

These are (C1)–(C9), so 18.12 gives a model for every such union. Since $\{\varphi,\neg\psi\}$ has no model, the pair of singleton sets is incompatible. There is a common sentence $\theta$ with $\varphi\models\theta$ and $\neg\psi\models\neg\theta$. Replace its finitely many fresh constants by variables and universally close them. Freshness gives $\varphi\models\forall\vec x\,\theta(\vec x)$, while universal instantiation and the original second implication give $\forall\vec x\,\theta(\vec x)\models\psi$. This supplies an interpolant with only the required common symbols.
