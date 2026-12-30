# GTM060 · App. 10 C, 1

- **Statement:** [back10-ss03-c-the-effect-of-symmetries-on-the-multiplicity-of-the-spectrum.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back10-ss03-c-the-effect-of-symmetries-on-the-multiplicity-of-the-spectrum.tex)
- **Status:** Solved

The symmetry group $G$ of the triangle has 6 elements: $e$, the rotations $g,g^2$ by $\pm120^\circ$, and three reflections $s,sg,sg^2$. It acts on the configuration space $\mathbb R^N$ by orthogonal operators (in the metric of the kinetic energy) preserving the potential energy. So each eigenspace of the potential energy is invariant under $G$.

**Decomposition of an invariant subspace $V$.** $V=V_0\oplus V_1$, where $V_0=\lbrace \xi:g\xi=\xi\rbrace$ and $V_1=V_0^\perp=\lbrace \xi:\xi+g\xi+g^2\xi=0\rbrace$. Both are invariant under $s$, since $sgs=g^{-1}$.

*On $V_0$* the operator $s$ satisfies $s^2=1$, so $V_0$ is the sum of vectors with $s\xi=\xi$ and with $s\xi=-\xi$.

*On $V_1$* take an eigenvector $\xi$ of $s$, $s\xi=\pm\xi$. The plane spanned by $\xi$ and $g\xi$ (which contains $g^2\xi=-\xi-g\xi$) is invariant under $g$ and $s$: $sg\xi=g^{-1}s\xi=\pm g^2\xi$. On it $G$ acts as the symmetry group of a regular triangle. In this plane there is both a vector with $s\xi=\xi$ and one with $s\xi=-\xi$ (a reflection of a plane). The orthogonal complement of the plane in $V_1$ is invariant, and we continue.

**Result.** The characteristic oscillations can be chosen of three types:
1. *completely symmetric:* $g\xi=\xi$, $s\xi=\xi$; the frequency is in general simple;
2. *symmetric under rotations and antisymmetric under reflections:* $g\xi=\xi$, $s\xi=-\xi$; in general simple;
3. *pairs:* two-dimensional spaces of oscillations with a common frequency; from an oscillation $\xi$ symmetric about one altitude, rotations give $\xi,g\xi,g^2\xi$ with zero sum, of which two are independent. In the same pair there is an oscillation antisymmetric about this altitude.

So the reflections do not lead to new multiplicities compared with the rotations alone; they separate the simple oscillations into two classes, and in each pair they distinguish the oscillations symmetric and antisymmetric about an altitude.

*Example: three equal masses at the vertices, moving in the plane.* The configuration space is 6-dimensional. $V_0$ is spanned by the radial displacements $\sum\mathbf r_i$ and the tangential ones $\sum\mathbf t_i$, of types 1 and 2. These are different types, so they do not mix, and they are characteristic oscillations for every symmetric potential energy: the uniform dilation and the rotation of the triangle. The remaining 4-dimensional space consists of two pairs of type 3. So there are 4 frequencies: two simple and two double. $\blacksquare$
