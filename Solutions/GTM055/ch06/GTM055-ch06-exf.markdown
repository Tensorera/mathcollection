# Chapter 6 · F.

**Label:** F.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L34-L40)

**Status:** Solved

**(i)** Regard the values of characteristic functions as elements of $\mathbb F_2$. Then $\chi_{A\nabla B}=\chi_A+\chi_B$ because exactly one membership gives value one modulo two. Associativity and commutativity of addition prove the corresponding laws for symmetric difference. Induction shows that a point belongs to the symmetric difference of a finite sequence precisely when it belongs to an odd number of the sets. This criterion is independent of order and bracketing.

**(ii)** Let $\mathcal H$ be all finite symmetric differences of nonempty finite intersections of members of $\mathcal C$. It contains $\mathcal C$ and the empty set, the latter by repeating any term twice. It is closed under symmetric difference by concatenation. Since $\chi_{A\cap B}=\chi_A\chi_B$, intersection distributes over symmetric difference. Expanding the intersection of two expressions in $\mathcal H$ gives a finite symmetric difference of intersections of their terms, again in $\mathcal H$. Now

```math
A\setminus B=A\nabla(A\cap B),\qquad A\cup B=A\nabla B\nabla(A\cap B).
```

Hence $\mathcal H$ is a ring of sets. Every ring containing $\mathcal C$ also contains these intersections and symmetric differences, proving $\mathcal H=\mathbf R(\mathcal C)$. Here finite intersections of generators use at least one factor, since adjoining the empty intersection $X$ could enlarge a nonunital ring.

The same characteristic-function identification realizes the power set as the ring of all $\mathbb F_2$-valued functions with pointwise operations. The displayed identities and the formula $A\nabla B=(A\setminus B)\cup(B\setminus A)$ prove the subring assertion. Each element satisfies $E\nabla E=\varnothing$ and $E\cap E=E$, giving the stated Boolean ring properties.
