# Theory of Types — Interpretation of terms and satisfaction

**Label:** Theory of Types — interpretation of terms and satisfaction

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s04-theory-of-types.tex#L56)

**Status:** Solved

Set $A^o=A_o=A$. For an assignment $x$, interpret an individual variable or a relation variable by its assigned value and a constant by its interpretation under $D$. For an operation symbol $O$ of type $(\sigma_0,\ldots,\sigma_m)$ with $m>0$, put

$$\llbracket O t_0\cdots t_{m-1}\rrbracket_x=L(\llbracket t_0\rrbracket_x,\ldots,\llbracket t_{m-1}\rrbracket_x),$$

where $L=x(O)$ for a variable and $L=D(O)$ for a constant. Term induction gives a value in $A_\sigma$ for every term of type $\sigma$.

An equality holds exactly when the two values coincide. An application $R t_0\cdots t_m$ holds exactly when the tuple of values belongs to the assigned or interpreted relation $R$. Negation reverses truth, conjunction requires both constituents and disjunction requires at least one. The formula $\forall\alpha\varphi$ holds at $x$ iff $\varphi$ holds at every assignment $x[\alpha\mapsto b]$, where $b$ ranges over $A_\sigma$ for a relation variable and $A^\sigma$ for an operation variable of type $\sigma$. These recursions are well founded by the finite formation rules and determine satisfaction uniquely.
