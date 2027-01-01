# Chapter 18 · Proposition 18.8 (Kakutani).

**Label:** Proposition 18.8 (Kakutani).

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L617-L621)

**Status:** Solved

From Lemma 18.7 take real polynomials $p_n$ converging uniformly to $\sqrt{1-t}$ on $[0,1]$. Then $q_n(t)=p_n(1-t)$ converge uniformly to $\sqrt t$. Put $r_n(t)=q_n(t)-q_n(0)$. Since $q_n(0)\to0$, these polynomials still converge uniformly to $\sqrt t$ and each has zero constant term.

For nonzero $f\in A$ the function $g=f^2/\|f\|_\infty^2$ lies in $A$ and takes values in $[0,1]$. Every $r_n(g)$ lies in $A$ because only positive powers of $g$ occur. They converge uniformly to $|f|/\|f\|_\infty$. Closedness and scalar multiplication yield $|f|\in A$. This holds for zero as well. Finally

$$f\vee h=\tfrac12(f+h+|f-h|),\qquad f\wedge h=\tfrac12(f+h-|f-h|)$$

belong to $A$ for all $f,h\in A$. Thus it is a sublattice, even when it lacks the constant one.
