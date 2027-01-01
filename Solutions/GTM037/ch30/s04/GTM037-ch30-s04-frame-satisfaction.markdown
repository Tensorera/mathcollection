# Theory of Types — Satisfaction in a frame

**Label:** Theory of Types — satisfaction in a frame

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s04-theory-of-types.tex#L92)

**Status:** Solved

Term induction gives $\llbracket t\rrbracket_x\in G^\sigma$ for every term of type $\sigma$. The base cases use admissibility of the assignment and (19)–(20), including individual constants. In the application case condition (17) maps the tuple of input values to the required result domain. Equality is identity of values and relation application tests tuple membership by (18).

The conjunction at line 130 must test $\varphi$ and $\psi$, since testing $\varphi$ twice makes $\varphi\land\neg\varphi$ true whenever $\varphi$ is true. The missing relation-quantifier clause is

$$(\mathfrak A,F,G)\models\forall P_i^\tau\varphi[x]\quad\Longleftrightarrow\quad\text{for every }R\in G^\tau,\ (\mathfrak A,F,G)\models\varphi[x[P_i^\tau\mapsto R]].$$

For $\forall v_i^\tau$ use every $O\in F^\tau$ and the update $v_i^\tau\mapsto O$, correcting the printed zero in the update. Negation and disjunction retain their ordinary clauses. The full frame recovers the original semantics by induction.
