# Theorem 14.11 — Initial functions (I)–(III)

**Label:** Theorem 14.11 (I)–(III)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch14-implicit-definability-in-number-theories.tex#L179)

**Status:** Solved

For addition use $F(x_0,x_1,y):=(x_0+x_1=y)$. At numeral inputs $a,b$, axiom 14.9(i) proves the instance with output $\overline{a+b}$. Equality symmetry and transitivity prove $\forall y(F(\mathbf a,\mathbf b,y)\to y=\overline{a+b})$.

For successor use $F(x,y):=(sx=y)$. Since $s\mathbf a$ is literally the numeral $\overline{a+1}$, reflexivity proves the correct instance, and symmetry gives the required uniqueness implication.

For $U_i^n$ use $F(x_0,\ldots,x_{n-1},y):=(x_i=y)$. At each numeral tuple the output is the indicated input numeral. Reflexivity proves the positive instance and symmetry gives the universal implication. All these formulas have precisely the allowed free-variable indices. Thus the three families satisfy both clauses of 14.1.
