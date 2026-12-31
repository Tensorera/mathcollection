# 9.

[Problem List, Section 2](../../../../ConvertedLatex%28EN%29/GTM008/chapters/back02-s02-problem-list-section-2.tex#L36) · [Definition 2.8](../../../../ConvertedLatex%28EN%29/GTM008/chapters/ch02-generic-sets.tex#L177)

**Status:** Solved

An ultrafilter excludes zero, is upward closed and contains the nonzero meet of any two of its elements. Thus $F\setminus\{0\}=F$ satisfies even strong compatibility in $B^+$.

For a dense $D\subseteq B^+$, completeness gives $\bigvee D=1$, since a positive complement would have a refinement in $D$ below it. If $D\cap F=\varnothing$, each $-d$ belongs to $F$. Provided $D\in A$ implies $\{-d:d\in D\}\in A$, completeness of the filter gives $\bigwedge_{d\in D}(-d)=0\in F$, impossible. This proves the assertion for a transitive model containing the algebra, for example.

The printed arbitrary-class version is false. In $B=\mathcal P(\omega)$ take a free ultrafilter extending the cofinite filter, using the ultrafilter lemma. Let $D$ be all singletons and $A=\{D\}$. Every nonempty subset has a singleton below it, but $F$ contains no singleton. Definition 2.8 makes $F$ $A$-complete vacuously, since the sole member of $A$ is not a subset of $F$. It is not generic over $A$.
