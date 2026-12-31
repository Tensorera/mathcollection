# §6.6 Examples (4)

**Label:** §6.6 Examples (4)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s06-examples.tex#L26)

The abelian hypothesis concerns the compact group $G$. Let $T(x)=a+A(x)$ in additive notation, with $A$ a continuous surjective endomorphism. Haar probability $m$ is invariant by the endomorphism calculation and translation invariance. It has full support. If this invariant probability is unique, every nonempty closed forward-invariant subset must equal $G$. Indeed a proper one would support another invariant probability by Corollary 6.9.1, contradicting full support and uniqueness. Applying this to each forward orbit closure gives minimality. This argument even covers the case before invertibility is known.

For the converse, the following character argument verifies Theorem 6.19(i). Write $B=A-I$. For any character $\chi$, let $\chi_j=\chi\circ A^j$. The averages of $\chi(T^jx)$ have modulus at most one. We prove uniform convergence to zero for nontrivial $\chi$ using the following standard structural input for minimal affine maps, the Hahn–Parry minimal affine transformation theorem used in the source in its unique-ergodicity form: minimal affine transformations of compact metrizable abelian groups are uniquely ergodic. Equivalently its uniform-average conclusion is that every continuous character has uniform Cesàro averages equal to its Haar integral. Applying that conclusion to finite character sums and then using Stone–Weierstrass gives uniform convergence for every $f\in C(G)$, since averaging is a contraction in uniform norm. Theorem 6.19 then identifies the unique probability as $m$.

Here is also a direct proof of the character step that avoids the structural input. For a fixed nontrivial $\chi$, put $a_n(x)=\chi(T^nx)$ and $L=\limsup_N\sup_x|N^{-1}\sum_{n<N}a_n(x)|$. If $L>0$, choose empirical measures along maximizing orbit segments with a convergent subsequence. Its invariant limit $\nu$ has $|\int\chi\,d\nu|=L$. For the minimal system, every invariant probability has full support. In $L^2(\nu)$ the functions $a_n$ form the orbit of a unitary isometry on the closed cyclic subspace, and the mean ergodic projection onto invariant functions gives a nonzero invariant component. To complete this step in full generality one may instead invoke the following elementary Fourier argument on invariant probabilities.

For any invariant $\nu$ its Fourier coefficients satisfy $|\widehat\nu(\chi)|=|\widehat\nu(\chi\circ A)|$. If $\widehat\nu(\chi)\ne0$, choose an ergodic component with nonzero coefficient. A complete exclusion of such coefficients for every minimal affine system is precisely the substantive Hahn–Parry result invoked above. The direct observations alone do not replace that theorem. The equivalence here therefore relies on the named Hahn–Parry theorem for the minimal-to-unique direction, as the source indicates.
