# 16.3.1. Theorem (Kalužnin). Three-commutator inclusions.

**Label:** 16.3.1. Theorem (Kalužnin). Three-commutator inclusions.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s16-ss03-nilpotent-groups-of-automorphisms.tex#L42)

**Status:** Solved

For $1\le j<r$ and $0\le i\le r-j-1$, the stabilizer condition gives $[\Phi,G_i]\le G_{i+1}$. Applying the defining condition for $\Phi_j$ at index $i+1$ yields

$$[\Phi_j,[\Phi,G_i]]\le[\Phi_j,G_{i+1}]\le G_{i+j+1}.$$

Similarly $[G_i,\Phi_j]\le G_{i+j}$, so $[\Phi,[G_i,\Phi_j]]\le[\Phi,G_{i+j}]\le G_{i+j+1}$.

The modulus $G_{i+j+1}$ is normal in $G\rtimes\Phi$, since it is normal in $G$ and invariant under $\Phi$. In the quotient by that modulus the two displayed triple commutators vanish. The three-subgroup lemma makes the third one vanish as well. Hence $[G_i,[\Phi_j,\Phi]]\le G_{i+j+1}$. This holds at every index required for membership in $\Phi_{j+1}$, proving $[\Phi_j,\Phi]\le\Phi_{j+1}$.
