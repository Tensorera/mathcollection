# Section 17.8, Infinite Galois transition verification

**Label:** Section 17.8, Infinite Galois transition verification

**Source:** [Infinite Galois Extensions, lines 4–6](../../../../ConvertedLatex%28EN%29/GTM066/chapters/ch17-s08-infinite-galois-extensions.tex#L4)

**Status:** Solved

Let $S\subseteq T$ be finite Galois subextensions of $L/k$. Write $\Gamma_E=\operatorname{Gal}(E/k)$ for $E=S,T$ and let $r:\Gamma_T\to\Gamma_S$ be restriction. Under the tensor-product isomorphisms of Section 17.7, the map $S\otimes_k S\to T\otimes_k T$ sends a function $f:\Gamma_S\to S$ to $\tau\mapsto\iota(f(r\tau))$, with $\iota:S\hookrightarrow T$. Indeed for $a\otimes b$ its $\tau$-coordinate is $\tau(a)b=\iota((r\tau)(a)b)$. Linearity proves the formula for every tensor. Applying the product-preserving group functor gives the transition $f\mapsto G(\iota)\circ f\circ r$ on functions with values in $G(S)$ and $G(T)$.

Under the union hypothesis at line 4, an element over $L\otimes L$ therefore gives a function $\mathcal G\to G(L)$ whose values lie in some $G(S)$ and which factors through the finite quotient $\Gamma_S$. Conversely, for a continuous function to the discrete set $G(L)$, compactness gives finite image and a finite cover by cosets of open subgroups on which it is constant. Intersecting the corresponding open normal subgroups gives a common finite quotient. Every value comes from some finite extension: apply $G$ to the diagonal multiplication $L\otimes L\to L$ and the section $a\mapsto1\otimes a$, and use the assumed union property. Enlarging to a single finite Galois extension containing all these extensions and the field of the common quotient produces the required finite-stage function. Thus the indicated transition maps give exactly the continuous functions in the limit.

**Source qualification.** The quotients $\mathcal G/\mathcal G_S$ used at line 6 are groups when $S/k$ is Galois. Finite Galois subextensions form a cofinal family, since every finite subextension in a Galois extension is contained in its finite normal closure there. The coefficient map in the function description is $G(S)\to G(T)$.
