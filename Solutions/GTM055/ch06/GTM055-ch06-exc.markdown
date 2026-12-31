# Chapter 6 · C.

**Label:** C.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L15) · [Proposition 6.3](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L473)

**Status:** Solved

Choose a countable dense $D\subseteq M$ by selecting a point of $M$ in each rational-endpoint open interval. For example, from the rays $[t,\infty)$ with $t\in D$ one obtains $(a,\infty)=\bigcup_{t\in D,\ t>a}[t,\infty)$ for arbitrary real $a$. Their generated sigma-ring contains $\mathbb R$ by a countable union of rays with thresholds tending to $-\infty$, hence contains complements. Also $[a,\infty)=\bigcap_{t\in D,\ t<a}(t,\infty)$. Complementation and these formulas show that any of the four proposed families generates all four kinds of rays. Intersections give open intervals, and every open set is a countable union of rational-endpoint intervals. Conversely the generating rays are Borel, proving equality.

For $\overline{\mathbb R}=[-\infty,+\infty]$, the analogous tests use any one of $\{f>t\}$, $\{f\ge t\}$, $\{f<t\}$ or $\{f\le t\}$ for $t\in M$. These are inverse images of rays in the extended line that include the appropriate infinite endpoint. The same countable union and intersection formulas convert between strict and weak thresholds, and complements in $X$ reverse the inequalities. These tests generate the Borel sigma-algebra because the extended order topology has a countable base of intervals and endpoint neighborhoods with finite rational thresholds. In particular the infinite level sets are measurable by countable intersections.

For measurable extended real functions,

```math
\{\sup_n f_n>t\}=\bigcup_n\{f_n>t\},\qquad \{\inf_n f_n<t\}=\bigcup_n\{f_n<t\}.
```

Thus both extrema are measurable. Applying the same conclusion to successive tails gives measurable $\limsup_n f_n=\inf_N\sup_{n\ge N}f_n$ and $\liminf_n f_n=\sup_N\inf_{n\ge N}f_n$. Boundedness above or below by some real number is detected by countable unions of the corresponding integer-threshold sets.

Finally if $f$ is increasing on an arbitrary $A\subseteq\mathbb R$, each nonempty proper upper level set $E=\{x\in A:f(x)>t\}$ is an upper segment of $A$. Its infimum is a finite real number $a$ because any point of $A\setminus E$ bounds it below. Every member of $A$ greater than $a$ belongs to $E$, so $E$ is either $A\cap(a,\infty)$ or $A\cap[a,\infty)$. Both are relatively Borel. The empty and full cases are immediate. For decreasing functions use lower segments, or apply the result to $-f$.
