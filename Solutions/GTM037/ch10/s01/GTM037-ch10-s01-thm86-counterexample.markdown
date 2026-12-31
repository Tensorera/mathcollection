# Theorem 10.86 — Counterexample for an open premise

**Label:** Theorem 10.86 (counterexample)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch10-syntactics-of-first-order-languages.tex#L1572)

**Status:** Solved

From the premise $v_0=v_1$ infer $\forall v_1(v_0=v_1)$ by generalization. The universal instantiation axiom with term $v_2$ gives $v_0=v_2$ by detachment. Thus $\{v_0=v_1\}\vdash v_0=v_2$.

In a two-element structure assign $v_0,v_1$ the same element and $v_2$ the other. The implication $(v_0=v_1)\to(v_0=v_2)$ is false at this assignment, so by soundness it is not a theorem. The source's stray universal quantifier before the displayed implication appears to be a corrupted nonprovability sign $\nvdash$. The premise was used with unrestricted generalization, which explains why the ordinary deduction conclusion fails.
