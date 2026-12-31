# Theorem 10.86 — Closure under detachment

**Label:** Theorem 10.86

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch10-syntactics-of-first-order-languages.tex#L1560)

**Status:** Solved

The set in the proof must be $\Delta=\{\chi:\Gamma\vdash\varphi\to\chi\}$, correcting the fixed $\psi$ printed in its definition. If $\chi$ and $\chi\to\theta$ belong to $\Delta$, then $\Gamma$ proves $\varphi\to\chi$ and $\varphi\to(\chi\to\theta)$. Apply detachment twice to the tautology

$$[\varphi\to(\chi\to\theta)]\to[(\varphi\to\chi)\to(\varphi\to\theta)].$$

This yields $\Gamma\vdash\varphi\to\theta$, as required. Also $\varphi\to\varphi$ is tautological, so $\varphi\in\Delta$. For an axiom or premise $\chi$ use $\chi\to(\varphi\to\chi)$. Finally generalizing $\varphi\to\chi$ and moving the universal quantifier past the antecedent is legitimate because the sentence $\varphi$ has no free variable. These closure properties finish the deduction argument.
