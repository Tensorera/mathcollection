# Theorem 22.4 — Beth's definability theorem

**Label:** Theorem 22.4

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch22-the-interpolation-theorem.tex#L145)

**Status:** Solved

Let $L_0=L\setminus\{\pi\}$. Make a renamed copy $\Gamma'$ of $\Gamma$ by replacing $\pi$ with a fresh symbol $\pi'$ of the same kind and arity. Write $G_\pi(\vec x)$ for $\pi(\vec x)$ in the relational case and $G_\pi(\vec x,y)$ for $\pi(\vec x)=y$ in the operation case. Use $\vec c$ for fresh constants filling all argument positions of the graph formula, including the output when applicable.

The uniqueness hypothesis gives $\Gamma\cup\Gamma'\models G_\pi(\vec c)\to G_{\pi'}(\vec c)$. Indeed, the reducts of any common model to the two copies yield models of $\Gamma$ on the same domain agreeing on all other symbols. By compactness take finite conjunctions $\gamma$ from $\Gamma$ and $\gamma'$ from the renamed theory giving the valid implication $\gamma\land G_\pi(\vec c)\to(\gamma'\to G_{\pi'}(\vec c))$.

Interpolation gives a formula in sentence form $\xi(\vec c)$ involving only $L_0$ and these fresh constants between the two sides. The first implication yields $\Gamma\models G_\pi(\vec c)\to\xi(\vec c)$. The second yields $\Gamma'\models\xi(\vec c)\to G_{\pi'}(\vec c)$. Rename $\pi'$ back to $\pi$ and replace the fresh constants by free variables, avoiding bound-variable capture. Universal closure gives $\Gamma\models\forall\vec z(G_\pi(\vec z)\leftrightarrow\xi(\vec z))$.

Let $\Delta$ consist of all $L_0$-consequences of $\Gamma$. For an operation symbol, the existence and uniqueness assertion $\forall\vec x\exists!y\,\xi(\vec x,y)$ follows from the displayed equivalence and totality of the original operation. Since it lies in $L_0$, it belongs to $\Delta$. This includes individual constants. Relations require no existence condition.

Every formula of the full language can now be translated into $L_0$ by replacing relational instances by $\xi$, or introducing variables for operation values and imposing their defining graph conditions. Induction using existence and uniqueness shows equivalence under the defining axiom. For each theorem of $\Gamma$ its translation belongs to $\Delta$. Hence $\Delta$ together with the definition entails all of $\Gamma$, and the reverse entailment was proved above. This is the required definitional expansion.
