# §27 Congruences and Residue Classes Modulo Ideals and the Group of Residue Classes under Addition and under Multiplication

**Label:** Theorem 82

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM077/chapters/ch05-s27-congruences-and-residue-classes-modulo-ideals-and-the-group-of-residue-classes.tex#L155-L165)

Put $R=\mathcal O_K/\mathfrak p$. Since $\mathfrak p$ is prime, $R$ is an integral domain. Reduction of the displayed monic polynomial gives a nonzero polynomial $f\in R[X]$ of degree $m$. Its roots in $R$ correspond exactly to the incongruent solutions.

Induct on the degree. A nonzero constant has no roots. If $f$ has no root there is nothing further to prove. Otherwise take a root $u$. Division by the monic polynomial $X-u$ gives $f=(X-u)g$ with $\deg g=m-1$, since the remainder is $f(u)=0$. For any other root $v$, the identity $(v-u)g(v)=0$ forces $g(v)=0$ because $v-u\ne0$ and $R$ has no zero divisors. Induction bounds these other roots by $m-1$, proving the claim.

**Source note.** The penultimate term in line 162 repeats the exponent $m-1$ where the usual general polynomial has exponent $1$. The proof applies to either reading because monicity and degree $m$ are preserved.
