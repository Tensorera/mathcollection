# Proposition 12.28 — Descent to the formula algebra

**Label:** Proposition 12.28 (homomorphism verification)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch12-chapter-12-cylindric-algebras.tex#L519)

**Status:** Solved

The set of formulas with $h$-value $1$ is closed under detachment because $a=1$ and $-a+b=1$ imply $b=1$. It is closed under generalization because $-c_i(-1)=-c_i0=1$. Once the axiom checks are complete, induction on proofs therefore gives $h\theta=1$ for every logical theorem $\theta$.

If $\models\varphi\leftrightarrow\psi$, completeness yields a proof of the biconditional. Its Boolean value is $1$, so $h\varphi\le h\psi$ and $h\psi\le h\varphi$. Thus $g([\varphi])=h\varphi$ is well-defined. The recursive clauses for $h$ preserve the Boolean operations and diagonals. The existential clause follows by duality, giving $h(\exists v_i\varphi)=c_i h\varphi$. Truth and falsity follow from $d_{00}=1$ and its complement.

For the standard atom $Rv_0\cdots v_{m-1}$, choose fresh $k_0,\ldots,k_{m-1}$. The two substitution blocks move each original coordinate to a fresh coordinate and back. For each $i<m$, 12.6(xii) gives $s_i^{k_i}s_{k_i}^i b=s_i^i b=b$ whenever $c_{k_i}b=b$. Commute substitutions with unrelated indices by 12.6(x) and cancel the pairs successively. The support bound ensures the needed fixedness at every cancellation. Hence $g([Rv_0\cdots v_{m-1}])=f_R$ as required.
