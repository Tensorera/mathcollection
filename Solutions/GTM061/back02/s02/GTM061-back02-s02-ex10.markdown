# Appendix B, Exercise 10

**Label:** Appendix B, Exercise 10

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/back02-s02-ex01-exercises.tex#L130)

**Status:** Solved

Here is a homology construction for the stated class of complexes. Put $D=\operatorname{Dom}F$, $K=\ker F$, $R=\operatorname{Im}F$ and $J=\operatorname{Ind}F$. Exercise 9 gives the precise square-zero condition
$$R\cap D\subseteq J+K.$$
In particular a composable output can be changed by an indeterminacy to become a cycle. One cannot assume $R\subseteq K$ for a general relation.

**Cycles, boundaries and homology.** Take $Z=K$ and $B=K\cap R$. Define
$$H(C,F)=K/(K\cap R)\cong(K+R)/R.$$
Thus a cycle is an element having zero as an allowed output, and cycles are homologous if their difference occurs as an output. Because $J\subseteq R$, ambiguity among cycle representatives is killed. For the graph of an ordinary square-zero differential this recovers $\ker d/\operatorname{im}d$. The complex is acyclic exactly when $K\subseteq R$.

**An ordinary chain model.** Set $T=F^{-1}(K)$ and $N=J\cap K$. We have $K\subseteq T$. For $x\in T$ choose $y\in K$ with $xFy$ and put $d(x+N)=y+N$ on $T/N$. Two choices of $y$ differ by $N$. Changing $x$ by an element of $N\subseteq K$ permits the same output. Thus $d$ is an additive endomorphism. Its image lies in $K/N$, on which it is zero, so $d^2=0$. If $y\in N$, subtracting $(0,y)$ proves $x\in K$. Hence $\ker d=K/N$, and $\operatorname{im}d=(K\cap R)/N$ directly from the definition of $T$. The ordinary homology of this model is precisely $H(C,F)$. Moreover the square-zero relation condition above implies $T=F^{-1}(D)$: a witness $xFy$ with $y\in D$ has $y=j+k$, and subtracting $(0,j)$ gives $xFk$.

**Functoriality and homotopy.** A homomorphism $u:C\to C'$ preserving the relations, meaning $xFy\Rightarrow u(x)F'u(y)$, carries each of $K,R,J,T,N$ into its primed counterpart. It induces a chain map of the ordinary models and the homology map $[x]\mapsto[u(x)]$. Identity maps and composition are respected. Two such morphisms inducing chain-homotopic model maps act identically on homology, since a difference $d'h+hd$ sends a cycle to a boundary. Direct sums commute with this construction by taking witnesses coordinatewise.

**Grading and exact sequences.** For $F_n:C_n\rightsquigarrow C_{n-1}$ with $F_{n-1}F_n$ null, use $K_n=\ker F_n$, $R_n=\operatorname{Im}F_{n+1}$, $J_n=\operatorname{Ind}F_{n+1}$, $T_n=F_n^{-1}(K_{n-1})$ and $N_n=J_n\cap K_n$. The same proof gives a chain complex $T_n/N_n$ with homology $K_n/(K_n\cap R_n)$. For a short sequence inducing degreewise short exact sequences of these ordinary models the snake lemma gives the long exact homology sequence. Its connecting map lifts a quotient cycle, takes its model differential and pulls the result back to the subcomplex. Changing lifts changes the result by a boundary, proving well-definedness and naturality. The model-exactness qualification matters because exactness of underlying groups alone need not preserve the domains, cycles and indeterminacies of arbitrary relations.
