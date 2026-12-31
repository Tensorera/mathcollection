# Chapter 14 · L.

**Label:** L.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L132-L164)

**Status:** Solved

(i) For the shift averages $A$ of J, $A(-x)=-Ax$. Negating both formulas for $p_0(-x)$ interchanges infimum and supremum and changes limit superior to limit inferior. Hence $-p_0(-x)=\sup_A\inf_n(Ax)_n=\sup_A\liminf_n(Ax)_n$.

(ii) The identity average gives the outer bounds $\liminf x\leq-p_0(-x)$ and $p_0(x)\leq\limsup x$. Domination applied to $x$ and $-x$ gives the middle inequalities $-p_0(-x)\leq\varphi_0(x)\leq p_0(x)$. For a convergent sequence all quantities coincide.

(iii) If $y$ converges to $a$, subadditivity gives $p_0(x_0+y)\leq p_0(x_0)+a$. Applying it to $x_0=(x_0+y)-y$ and using $p_0(-y)=-a$ gives the reverse inequality. Thus the expression inside the stated infimum is always $p_0(x_0)$, and replacing $x_0$ by $-x_0$ gives the supremum formula as well.

For $x_0\notin c$ and any $r\in[-p_0(-x_0),p_0(x_0)]$, define $g(y+tx_0)=\lim y+tr$ on the real direct sum $c+\mathbb Rx_0$. The preceding translation identity and positive homogeneity show $g(y+tx_0)\leq p_0(y+tx_0)$, using the upper endpoint for $t\geq0$ and the lower endpoint for $t<0$. Proposition 14.6 extends $g$ under the same domination. By J and the corrected converse of K, its complexification is a Banach generalized limit taking value $r$ at $x_0$. Distinct endpoints thus yield two different values. Conversely (ii) forces equality of all values when the endpoints agree, including the convergent case. This proves the criterion for almost convergence.
