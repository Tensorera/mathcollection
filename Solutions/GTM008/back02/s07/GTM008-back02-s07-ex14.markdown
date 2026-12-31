# 14.

[Problem List, Section 7](../../../../ConvertedLatex%28EN%29/GTM008/chapters/back02-s07-problem-list-section-7.tex#L14) · [Exercise 13](../../../../ConvertedLatex%28EN%29/GTM008/chapters/back02-s07-problem-list-section-7.tex#L5)

**Status:** Solved

Reason in the stronger background theory of the hypothesis. A standard set model of ZF can be collapsed to a transitive one, and its constructible universe gives a transitive set model of ZFC of the form $L_\theta$. Choose the least ordinal $\alpha$ such that $L_\alpha\models\mathrm{ZF}$. This least stage exists since truth for set structures is definable. It satisfies $V=L$ and has a definable global well-order.

Put $W=L_\alpha$ and equip it with the classes definable over $W$ with set parameters. This gives a GB model. Elementary class comprehension follows by substituting the definitions of the class parameters, and class replacement reduces to set replacement in $W$. The definable well-order supplies global choice if included. The structure is standard, so the external induction argument of Exercise 13 verifies each mathematical induction instance, even for formulas quantifying over classes.

Apply the proposed strong theorem inside this model to its universe with membership, using a countable language, padded with dummy predicates if necessary. It would give a set $X\in W$ elementary in $(W,\in)$. Its restricted membership is well-founded and extensional. Its Mostowski collapse in $W$ is a transitive set $N\in W$ satisfying every ZF axiom by elementarity. Since $W$ is transitive and has height $\alpha$, the ordinal height $\beta$ of $N$ is below $\alpha$. The constructible universe of $N$ is $L_\beta$ by absoluteness of the stage recursion, and satisfies ZF. This contradicts the choice of $\alpha$.

Thus the stronger background supplies a model of GB with mathematical induction where the proposed theorem fails. Equivalently, any formal proof from those axioms would give a contradiction in that background, contrary to its assumed consistency.
