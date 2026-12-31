# Chapter 19 · E.

**Label:** E.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex09-problems.tex#L43-L65)

**Status:** Solved

(i) Write $s_D=\sum_{\gamma\in D}x_\gamma$. Failure of the criterion gives $\varepsilon_0>0$ such that outside each finite $F$ there is a finite $D$ with $\|s_D\|\ge\varepsilon_0$. At stage $n$ take $F$ to be the union of the preceding blocks. This constructs the disjoint sequence. Conversely, a fixed finite set meets only finitely many disjoint blocks, so such a sequence violates the criterion. By completeness summability is therefore equivalent to $\|s_{D_n}\|\to0$ for every disjoint sequence, since failure of this limit yields a subsequence bounded away from zero.

(ii) If the criterion holds, choose an exceptional $F$ for tolerance one. Then $\|s_D\|\le1+\sum_{\gamma\in F}\|x_\gamma\|$ for all finite $D$. Conversely suppose $\sup_D\|s_D\|=B<\infty$ in finite dimension. For each coordinate functional $a$, all finite subsums of $a(x_\gamma)$ have modulus at most $B\|a\|$. Separating positive and negative real and imaginary parts on arbitrary finite sets gives $\sum_\gamma|a(x_\gamma)|\le4B\|a\|$. Summing over a basis as in D proves absolute summability. Hence failure is equivalent to unbounded finite sums, from which choosing $\|s_{D_n}\|>n$ gives precisely the required divergence.
