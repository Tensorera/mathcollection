# Chapter 3 · V.

**Label:** V.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex03-problems.tex#L201-L209) · [Normality and Urysohn's lemma](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L281-L291)

**Status:** Solved

Let $L$ be a compact neighborhood of $x$ and let $V$ be any neighborhood of $x$. The compact Hausdorff space $L$ is normal. In $L$, shrink the relative open neighborhood $W=V^\circ\cap L^\circ$ of $x$ to a relatively open $O$ with $x\in O\subseteq\overline O^{\,L}\subseteq W$. Since $O\subseteq L^\circ$, it is open in $X$. Since $L$ is closed in $X$, its relative closure here equals the ambient closure. Thus $\overline O$ is a compact neighborhood contained in $V$.

For compact $K\subseteq U$ with $U$ open, choose such open $O_x$ with compact closures inside $U$ for every $x\in K$. Take a finite subcover of $K$ and let $V$ be its union. Then $K\subseteq V\subseteq\overline V\subseteq U$, with $\overline V$ compact as a finite union of compact closures. In the normal space $\overline V$, the disjoint closed sets $K$ and $\overline V\setminus V$ can be assigned values $1$ and $0$ respectively by a continuous $[0,1]$-valued function by Urysohn's lemma. Extend it by zero on $X\setminus V$. These definitions agree on the overlap of the two closed sets covering $X$, so the pasting lemma gives continuity. This proves $\chi_K\le f\le\chi_U$. For empty $K$ use zero. Taking $K=\{x\}$ and $U$ the interior of a prescribed neighborhood proves complete regularity.

**The deleted Tihonov plank.** The closed ordinal intervals $[0,\Omega]$ and $[0,\omega]$ are compact by [Problem D(i)](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex03-problems.tex#L30), and their order topologies are Hausdorff. Their product is compact Hausdorff. Removing $(\Omega,\omega)$ gives an open subspace, locally compact because normality of the product allows each point's neighborhood to be shrunk to one with compact closure inside this subspace.

In the deleted space the two disjoint sets $A=\{\Omega\}\times[0,\omega)$ and $B=[0,\Omega)\times\{\omega\}$ are relatively closed. If an open set $G$ contains $A$, then for every finite ordinal $n$ there is $\alpha_n<\Omega$ with $(\alpha_n,\Omega]\times\{n\}\subseteq G$. Choose $\beta<\Omega$ greater than all $\alpha_n$ by countability of their supremum. Then $(\beta,n)\in G$ for all finite $n$, and these points converge to $(\beta,\omega)\in B$. Thus every open neighborhood of $B$ meets $G$. The two closed sets cannot be separated, proving nonnormality.
