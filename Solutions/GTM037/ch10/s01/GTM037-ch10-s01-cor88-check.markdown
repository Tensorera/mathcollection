# Corollary 10.88. — Finite discharge of premises

**Label:** Corollary 10.88.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch10-syntactics-of-first-order-languages.tex#L1588)

**Status:** Solved

Suppose $\Gamma\cup\Delta\vdash\varphi$. A finite proof uses only finitely many premises $\psi_0,\ldots,\psi_{m-1}$ from $\Delta$. Discharge these one at a time in reverse order by 10.86, which applies since they are sentences. The resulting nested implication is propositionally equivalent to $(\psi_0\wedge\cdots\wedge\psi_{m-1})\to\varphi$, proving (ii).

Conversely in $\Gamma\cup\Delta$ each listed premise is available, so propositional conjunction introduction gives their conjunction. Detachment from (ii) yields $\varphi$. When no extra premise is used interpret the empty conjunction as truth, represented for instance by a fixed tautological sentence. In that case (ii) simply amounts to $\Gamma\vdash\varphi$.
