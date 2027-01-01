# XVI.3, coalgebra on continuous Hom

**Label:** XVI.3, coalgebra on continuous Hom

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM075/chapters/ch16-the-universal-enveloping-algebra.tex#L292-L305)

Let $D=\operatorname{Hom}'(A,C)$. If $f$ kills a cofinite ideal $I$, then the map $(a,b)\mapsto\delta_C f(ab)$ factors through $(A/I)^{\otimes2}$. Thus the tensor isomorphism yields a well-defined $\gamma(f)=\sum f_1\otimes f_2$ characterized by $\sum f_1(a)\otimes f_2(b)=\delta_C f(ab)$.

Evaluate $(\gamma\otimes I)\gamma(f)$ on $(a,b,c)$. The result is $(\delta_C\otimes I)\delta_C f((ab)c)$. The other association gives $(I\otimes\delta_C)\delta_C f(a(bc))$. Associativity and coassociativity make these equal, and the threefold tensor evaluation map is injective. For $e(f)=\varepsilon_C(f(1))$, evaluating $(e\otimes I)\gamma(f)$ at $a$ gives $(\varepsilon_C\otimes I)\delta_C f(1a)=f(a)$. The other counit law follows by evaluating at $(a,1)$. Hence $(D,\gamma,e)$ is a coalgebra.
