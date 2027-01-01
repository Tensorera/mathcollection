# Theorem 30.6. — A restricted second-order prenex form

**Label:** Theorem 30.6.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s02-second-order-logic.tex#L8)

**Status:** Solved

Rename bound variables apart and put the formula in ordinary prenex form. Move each relation quantifier left past individual quantifiers. Like quantifiers commute. For $\forall x\exists R\theta$ choose one witness relation $R_a$ per $a$ and collect the pairs $(\bar b,a)$ with $\bar b\in R_a$ into a fresh relation $S$ of one higher arity. This gives $\exists S\forall x\theta'$ with $R(\bar t)$ replaced by $S(\bar t,x)$. Taking slices proves the converse. Negation gives the dual interchange for $\exists x\forall R$. Each interchange decreases the number of individual-before-relation inversions.

For the remaining individual prefix introduce an existentially quantified graph relation for each existential variable, with inputs the preceding universal variables and output that existential variable. Place these graph quantifiers after the existing relation prefix. Require totality and uniqueness of each graph. Universally quantify the original universal variables and all proposed outputs and require that whenever all graph atoms hold, the original quantifier-free matrix holds. This is equivalent because witnesses for the original prefix may be selected successively as functions of preceding universal choices, and conversely the unique outputs provide those witnesses. Empty input lists give unary singleton graphs.

Uniqueness and the matrix condition are universal. Totality has the form $\forall\bar x\exists y G(\bar x,y)$. Rename all bound variables of these conjuncts separately and combine their universal blocks first and existential blocks last. This is equivalent since the conjuncts share no bound variables and domains are nonempty. The resulting matrix is quantifier-free and the relation prefix remains outermost. All constructions preserve the original free parameters.
