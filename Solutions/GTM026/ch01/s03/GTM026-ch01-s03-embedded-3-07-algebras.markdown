# Chapter 1, Section 3, Examples 3.5, 3.6, and 3.7

[Source, line 51](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch01-s03-algebraic-theories.tex#L51) · [Algebra axioms 4.8–4.11](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch01-s04-the-algebras-of-a-theory.tex#L47)

**Status:** Solved

**3.5.** The algebras are complete join-semilattices, with maps preserving all joins, including the empty join. Indeed $\xi:\mathcal P(X)\to X$ satisfies $\xi(\{x\})=x$ and $\xi(\bigcup\mathcal S)=\xi(\{\xi(S):S\in\mathcal S\})$. Define $x\vee y=\xi(\{x,y\})$. Singleton evaluation, symmetry of sets and the union law give idempotence, commutativity and associativity. Order by $x\le y$ if $x\vee y=y$. For $x\in S$, the union of $S$ and $\{x\}$ shows $x\le\xi(S)$. If $y$ bounds $S$, then for nonempty $S$ apply the union law to the sets $\{x,y\}$ for $x\in S$ to obtain $\xi(S)\vee y=y$. For $S=\varnothing$ apply it to $\{\varnothing,\{y\}\}$. Conversely arbitrary joins satisfy the two laws by their least-upper-bound property. The homomorphism square is precisely preservation of joins.

**3.6.** The algebras are left $R$-modules. For a structure map $\xi:R^{(X)}\to X$ use the notation $[\sum_i r_i x_i]=\xi(\sum_i r_i\delta^{x_i})$, combining equal indices. The laws say $[1x]=x$ and $[\sum_i r_i[\sum_j s_{ij}x_{ij}]]=[\sum_{i,j}r_i s_{ij}x_{ij}]$. Define $0=[0]$, $x+y=[1x+1y]$, $-x=[(-1)x]$ and $rx=[rx]$ on the right in bracket notation. Flattening gives associativity and commutativity of addition, $x+0=x$, $x+(-x)=[0]$, $r(sx)=(rs)x$, $1x=x$, $r(x+y)=rx+ry$ and $(r+s)x=rx+sx$ by collecting coefficients. It also recovers every bracket as its ordinary finite module sum. Conversely module evaluation of finite sums satisfies flattening and the unit law. Its homomorphisms are exactly the linear maps.

**3.7.** The algebras are spaces with continuous right $G$-action. Indeed $\xi:X\times G\to X$ is continuous, and writing $xg=\xi(x,g)$, the two laws are $xe=x$ and $(xg)h=x(gh)$ since multiplication flattens $(x,g,h)$ to $(x,gh)$. Conversely these laws define a structure map, and the homomorphisms are the continuous equivariant maps.
