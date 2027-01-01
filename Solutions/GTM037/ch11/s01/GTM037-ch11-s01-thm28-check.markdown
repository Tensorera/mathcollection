# Theorem 11.28. — Properties of the relational translation

**Label:** Theorem 11.28.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch11-some-basic-results-of-first-order-logic.tex#L551)

**Status:** Solved

**(i)** In a formula without operation symbols all terms are variables. Both kinds of atomic formulas are retained by the translation, which commutes with the formula constructors. Induction gives $\varphi'=\varphi$.

**(ii)** In the relational version of a structure, $T_O$ is the graph of a total single-valued operation, so existence and uniqueness hold for every input tuple, including the empty tuple for a constant. Conversely the two translation conditions in any relational structure define exactly one output for each input. Assigning these functions to the old operation symbols reconstructs a structure whose relational version is the given structure.

For the satisfaction assertion first prove that $(t=v_i)'$ holds at $x$ exactly when $t^{\mathfrak A}(x)=x_i$. The variable and constant cases follow from equality and the unary graph definition. For $t=O(t_0,\ldots,t_{m-1})$, the fresh existentially bound variables must equal the values of the argument terms by induction. Freshness ensures these values are unchanged by the witness assignments. The graph condition then says precisely that the output is $x_i$. Conversely the actual argument values provide witnesses whenever this equality holds. This proof includes unary operations.

For general equality the common fresh witness exists exactly when the two values agree. For a relation atom the fresh witnesses are forced to be the argument values, so the old relation condition is equivalent to the original atom. Negation and both binary connectives preserve the equivalence immediately, and the universal step applies induction to each assignment differing at the quantified coordinate.

Translate back by replacing each graph atom $T_O(u_0,\ldots,u_m)$ with $O(u_0,\ldots,u_{m-1})=u_m$, leaving old atoms fixed and commuting with all constructors. The graph definition verifies the atomic case and formula induction proves the asserted property of $\varphi^*$.

**(iii)** Every model of the translated premises and graph conditions reconstructs an old structure by (ii). Satisfaction transfer then gives the translated conclusion whenever the original consequence holds. Conversely a countermodel of the original consequence has a relational version satisfying the translation conditions and all translated premises while falsifying the translated conclusion at the same assignment.
