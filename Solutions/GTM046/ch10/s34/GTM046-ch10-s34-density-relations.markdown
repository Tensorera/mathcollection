# The reader is invited to play around with these r.v.'s and the results of this subsection.

**Label:** The reader is invited to play around with these r.v.'s and the results of this subsection.

[Source](../../../../ConvertedLatex%28EN%29/GTM046/chapters/ch10-s34-34-ergodic-theorems-and-l-r-spaces.tex#L397-L416)

**Status:** Solved

Let $\mathcal I$ be the invariant field, $p_n=d\overline{P^n}/dP$ and $p=d\bar P/dP$. For invariant $A$, all its inverse iterates agree with it modulo null sets by nonsingularity. Consequently $\int_A p_n\,dP=P(A)=\int_Ap\,dP$, the latter by setwise convergence. These identities say $E(p_n\mid\mathcal I)=E(p\mid\mathcal I)=1$.

For $X\in L^1(\bar P)$ put $H=E_P(pX\mid\mathcal I)$. Since $P$ and $\bar P$ agree on $\mathcal I$, $H$ is integrable for both and $\int_AH\,d\bar P=\int_A pX\,dP=\int_AX\,d\bar P$ there. This proves the conditional expectation formula, with the ergodic limit identification under the subsection's ergodic theorem hypotheses. Equality of invariant versions holds also $P$-almost surely since the measures agree on invariant events.

If $p_n\to p$ in probability, $\min(p_n,p)\to p$ in probability and is bounded by the integrable $p$. Subsequence extraction and domination give convergence of its integrals. Since both densities integrate to one, $\|p_n-p\|_1=2-2\int\min(p_n,p)\,dP\to0$. This implies even uniform convergence of event probabilities by integration. Finally $p_n\le c$ implies $\overline{P^n}(A)\le cP(A)$ by integration, and the converse follows by testing $\{p_n>c\}$. The identical argument applies to $p$.
