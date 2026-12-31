# Chapter VI, §4 — deducing coherent-sheaf vanishing after projective embedding

**Label:** Chapter VI, §4 — deducing coherent-sheaf vanishing after projective embedding

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch06-s04-kodaira-s-embedding-theorem.tex#L223)

Once $X$ has been embedded by a power $E^a$, its hyperplane bundle is $E^a$. For a coherent analytic sheaf $\mathcal F$ use projective GAGA and the finite-generation theorem for coherent sheaves on projective space. For each residue $0\le r<a$ the direct image of $\mathcal F\otimes E^r$ under the closed embedding $j:X\hookrightarrow\mathbf P^N$ has a finite resolution by finite sums of $\mathcal O_{\mathbf P^N}(-d)$. This follows by sheafifying a finite graded free resolution over the homogeneous polynomial ring. Tensor the resolution by $\mathcal O(k)$.

For $k$ sufficiently large all its terms are acyclic in positive degree. Indeed $\mathcal O(k-d)\otimes K_{\mathbf P^N}^*=\mathcal O(k-d+N+1)$ is positive, so Kodaira vanishing applies. The long exact sequences of the successive kernels, starting at the left end of the resolution, give positive-degree vanishing for the final quotient. The projection formula and exactness of the closed-embedding direct image identify this cohomology with $H^q(X,\mathcal F\otimes E^{ak+r})$. Taking the maximum over finitely many residues proves the asserted large-power vanishing. This deduction uses the projective embedding already established and therefore is not an independent proof of it.
