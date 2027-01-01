# Theorem 7.3.

**Label:** Theorem 7.3.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ss07-nilpotent-and-solvable-groups.tex#L35-L49)

Let $G=H\times K$. A pair commutes with every pair precisely when each coordinate commutes with every element of its own factor. Thus $C_1(G)=C_1(H)\times C_1(K)$.

Suppose $C_i(G)=C_i(H)\times C_i(K)$ and abbreviate $A=C_i(H)$, $B=C_i(K)$. The product quotient map is $\pi(h,k)=(hA,kB)$. The isomorphism $\psi:(H/A)\times(K/B)\to(H\times K)/(A\times B)$ sends $(hA,kB)$ to $(h,k)(A\times B)$. Changing representatives changes $(h,k)$ by an element of $A\times B$, so this is well defined, and the coordinate formula gives its inverse. Consequently

$$(\psi\pi)(h,k)=(h,k)(A\times B)=(h,k)C_i(G)=\varphi(h,k),$$

which is the requested factorization of the canonical epimorphism.

Isomorphisms preserve centers. Taking inverse images of centers through this factorization and applying the coordinate description of the center of a product yields $C_{i+1}(G)=C_{i+1}(H)\times C_{i+1}(K)$. Induction establishes this equality at every stage. If $C_r(H)=H$ and $C_s(K)=K$, then at $n=\max(r,s)$ both series have reached their whole groups, so $C_n(G)=G$. Repeating the two-factor argument proves the result for every finite number of nilpotent factors.
