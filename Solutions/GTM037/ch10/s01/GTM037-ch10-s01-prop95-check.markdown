# Proposition 10.95 — Universal closure

**Label:** Proposition 10.95

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch10-syntactics-of-first-order-languages.tex#L1666)

**Status:** Solved

Write $[[\varphi]]=\forall\alpha_0\cdots\forall\alpha_{r-1}\varphi$ in the prescribed order of the free variables.

(i) Instantiate each successive outer quantifier with its own variable. Each substitution is admissible and leaves its body unchanged. Composing the resulting implications by propositional transitivity gives $\vdash[[\varphi]]\to\varphi$. For $r=0$ use the identity tautology.

(ii) Starting with a proof of $\varphi$ from $\Gamma$, generalize successively on $\alpha_{r-1},\ldots,\alpha_0$. The proof system permits generalization from premises, giving $\Gamma\vdash[[\varphi]]$.

(iii) By (ii) every member of $\Gamma'$ is a consequence of $\Gamma$. By (i) and detachment every member of $\Gamma$ is a consequence of $\Gamma'$. Replacing premise lines by their respective proofs, or using closure of consequence under derivation, gives both inclusions of theorem sets.
