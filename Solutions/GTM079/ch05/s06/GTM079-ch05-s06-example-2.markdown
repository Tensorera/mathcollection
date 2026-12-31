# §5.6 Example 2

**Label:** §5.6 Example 2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s06-expansive-homeomorphisms.tex#L120-L130)

Let $D=K\setminus\{a^j,-a^j:j\in\mathbb Z\}$. It is dense and invariant in both directions. Every $z\in D$ has a unique itinerary $\psi(z)$ according to which of the two open semicircles contains $a^nz$. The image $\Lambda$ is shift-invariant and $\psi T=S\psi$.

Use arc distance. For any distinct $x,y\in K$, some rotation sends them into opposite open semicircles. Indeed one can put a boundary point strictly inside a shortest arc between them, with the antipodal boundary outside that arc. The antipodal case also admits opposite open semicircles. The separating rotations form a nonempty open set, so a power of $a$ separates them by density. For fixed $\epsilon>0$, the pairs with $d(x,y)\ge\epsilon$ form a compact set. The open sets of pairs separated by each integer power cover it. A finite subcover yields $N$ such that every such pair is separated at a time $|n|\le N$. Agreement of the two itineraries on this window therefore implies $d(x,y)<\epsilon$.

It follows that $\psi$ is injective and its inverse on $\Lambda$ is uniformly continuous. Completeness of the circle gives a continuous extension $\phi:\overline\Lambda\to K$. The intertwining identity extends by continuity. The compact image is closed and contains the dense set $D$, so $\phi$ is surjective. The bilateral shift is expansive by coordinate separation, and the closed invariant subsystem inherits expansiveness. The rotation is an isometry of an infinite compact space and is not expansive. This supplies the claimed factor example. The exceptional set in line 130 should include both endpoint orbits.
