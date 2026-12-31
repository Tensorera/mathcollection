# Theorem 8.36. (tautology verification)

**Label:** Theorem 8.36. (tautology verification)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch08-chapter-8-sentential-logic.tex#L686)

**Status:** Solved

Put $C=\bigwedge_{i\le m}\varphi_i$ and $D=\varphi_{m+1}$. The displayed implication is $[C\to(D\to\psi)]\to[(C\wedge D)\to\psi]$. If it were false, the second implication would be false, forcing $C,D$ true and $\psi$ false. Then $D\to\psi$ would be false and $C$ true, making the first implication false as well. This contradiction proves the tautology. Completeness and detachment give the required induction step.

The sentence on line 686 calling $m=1$ the deduction-theorem base case has an indexing slip. With $m+1$ assumptions the base is $m=0$, when the conjunction is just $\varphi_0$. For a possibly infinite $\Delta$, a finite derivation uses finitely many of its assumptions. If it uses none, choose one member of the stipulated nonempty $\Delta$ and apply weakening. Thus a nonempty finite list can always be used, and the corrected induction proves the full assertion.
