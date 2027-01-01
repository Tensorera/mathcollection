# §4.3 — conditional expectation formula

**Label:** §4.3 — conditional expectation formula

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s03-conditional-entropy.tex#L194-L204)

For a finite conditioning algebra $\mathcal C$ with atoms $C_j$, define

```math
Qf=\sum_{j:m(C_j)>0}\chi_{C_j}\frac{1}{m(C_j)}\int_{C_j}f\,dm.
```

This function is $\mathcal C$-measurable. Its integral over each positive-mass atom equals the integral of $f$ there. The same equality holds trivially on null atoms and by finite additivity on every union of atoms. Hence $Qf=E(f\mid\mathcal C)$ almost everywhere.

For $q_i=E(\chi_{A_i}\mid\mathcal C)$ its value on $C_j$ is $m(A_i\cap C_j)/m(C_j)$. Integrating $-\sum_iq_i\log q_i$ over each $C_j$ and summing gives exactly $H(\mathcal A\mid\mathcal C)$ in Definition 4.7. Equivalently this is $-\sum_i\int_{A_i}\log q_i\,dm$ with values assigned arbitrarily on the null portions $A_i\cap\{q_i=0\}$. The latter sets are null because $\int_{\{q_i=0\}}\chi_{A_i}\,dm=\int_{\{q_i=0\}}q_i\,dm=0$.

The variable in the indicator at line 194 must be the evaluation point $x$. The display at line 201 omits a summation index and has malformed integration sets and denominators. The atom calculation above supplies the equality directly from the definitions.
