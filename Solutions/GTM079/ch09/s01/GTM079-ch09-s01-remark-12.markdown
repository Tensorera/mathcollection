# §9.1 Remarks (12)

**Label:** §9.1 Remarks (12)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch09-s01-topological-pressure.tex#L72-L80)

As printed, $Q_n(T,f,\varepsilon,2)$ has an extra argument under Definition 9.1 and $d$ in $e^{nd}$ denotes no specified scalar. Thus the display is ill-defined. The final line of the proof explicitly gives the equivalent of $P_n(T,f,\varepsilon)\leq e^{n\delta}Q_n(T,f,\varepsilon/2)$. Even this reading fails because the strict distance assumption misses the boundary allowed by the book's closed-ball spanning convention.

For a counterexample take two points at distance $\varepsilon/2$, the identity map, and potential values $0$ and $2\delta$ with $\delta>0$. The function is continuous, and only identical points satisfy the strict distance test. Here $d_n=d$ and $S_nf=nf$. One low-weight point spans at scale $\varepsilon/2$, so $Q_n=1$, while the singleton of high weight gives $P_n=e^{2n\delta}$ at scale $\varepsilon$.

Thus $P_n>e^{n\delta}Q_n$ at the indicated scales for every $n\ge1$. The minimum in the printed proof also needs to range over $E$, the domain of $\phi$, when $E$ is nonempty.

The corrected assumption is that $d(x,y)\leq\varepsilon/2$ implies $|f(x)-f(y)|\leq\delta$. Let $E$ be separated at $\varepsilon$ and $F$ spanning at $\varepsilon/2$. Choose $\phi(x)\in F$ with $d_n(x,\phi(x))\leq\varepsilon/2$. Equality of two images would force the corresponding points to be at distance at most $\varepsilon$, so $\phi$ is injective. Summing the oscillation bounds gives $S_nf(x)\leq S_nf(\phi(x))+n\delta$. Sum the exponential inequalities over $E$, then take the supremum over $E$ and infimum over $F$. Alternatively the original strict hypothesis suffices with any spanning radius strictly smaller than $\varepsilon/2$.
