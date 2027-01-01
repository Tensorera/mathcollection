# 24.2. Prenex and quasi-universal forms.

**Label:** 24.2. Prenex and quasi-universal forms.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/back01-s24-ss24-the-language-of-the-predicate-calculus.tex#L69)

**Status:** Solved

Eliminate implications by $U\to V\equiv\neg U\lor V$, push negations inward by De Morgan's laws and quantifier duality, and rename bound variables to avoid capture. When $v$ is absent from the free variables of $B$, a quantifier on $v$ can be moved across a conjunction or disjunction with $B$, using the ordinary nonempty-domain semantics. Induction on the expression then gives an equivalent prenex formula. These manipulations apply to predicate variables as well as object variables.

Conditions (1)–(10) have only universal quantifiers. Formula (11) begins with an existential predicate quantifier but all object quantifiers are universal. In (12) move the universal object quantifiers defining the full order and extension into a single prefix immediately after $\exists Q$, using distinct bound names. The resulting consequent is object-universal with no free object variables. The antecedent has the same property. Their implication is a Boolean combination of the permitted statements and the outer $\forall P$ binds the remaining predicate variable. Thus (12) is quasi-universal.
