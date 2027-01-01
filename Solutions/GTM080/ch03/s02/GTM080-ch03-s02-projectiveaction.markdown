# The Simplicity of the Projective Special Linear Groups

**Label:** The Simplicity of the Projective Special Linear Groups — projective action

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch03-s04-the-simplicity-of-the-projective-special-linear-groups.tex#L50)

For nonzero vectors, being a nonzero scalar multiple is reflexive by scalar $1$, symmetric by taking reciprocal scalars, and transitive by multiplying scalars. Write $[v]$ for the resulting projective point. Each invertible linear map $T$ induces $[v]\mapsto[T(v)]$, since $T(av)=aT(v)$. It is bijective with inverse induced by $T^{-1}$, and preserves projective lines because it carries two-dimensional subspaces to two-dimensional subspaces. Composition passes to the induced maps, giving a homomorphism.

If $T$ fixes every point, take a basis $e_i$ and write $T(e_i)=a_i e_i$. For distinct $i,j$, fixing $[e_i+e_j]$ forces $a_i=a_j$ by independence. Hence $T$ is a nonzero scalar map, also in dimension one. Every such map does fix all points. The image is therefore isomorphic to $\mathrm{GL}(V)/(F^*I)=\mathrm{PGL}(n+1,F)$.

**Source defect.** Surjectivity in line 50 holds onto the group of projective linear transformations. If “all collineations” means all incidence-preserving bijections, the assertion fails in general. On the complex projective plane coordinatewise complex conjugation is a collineation, since conjugation sends linear subspaces to linear subspaces of the same dimension. It fixes the coordinate points and their pairwise sums, so any linear map inducing it would be scalar by the preceding argument. Yet it moves $[1:i:0]$ to $[1:-i:0]$. Thus it is not projectively linear.
