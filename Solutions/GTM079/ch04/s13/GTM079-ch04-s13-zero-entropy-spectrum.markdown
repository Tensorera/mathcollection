# §4.13 — If h(T) = 0 what kind of spectrum can U_T have?

**Label:** §4.13 — If h(T) = 0 what kind of spectrum can U_T have?

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s13-comments.tex#L6-L8)

The text explicitly poses a classification problem. Some possibilities can be verified directly. Irrational circle rotation has the Fourier basis $e^{2\pi ikx}$ with eigenvalues $e^{2\pi ika}$. It has zero entropy by Theorem 4.38 with consecutive times. For a mixed example take $T(x,y)=(x+a,y+x)$ on the two-torus with Haar measure. On characters $e_{k,l}$ the Koopman map sends $e_{k,l}$ to $e^{2\pi ika}e_{k+l,l}$. For $l=0$ this is discrete, while for every $l\ne0$ each residue class of $k$ modulo $|l|$ gives a bilateral shift after absorbing the phases into the basis.

To see zero entropy, for a fixed rectangular grid the first $n$ preimages of its boundary consist in a fundamental square of $O(n^2)$ straight segments, since the second coordinate of $T^j$ is $y+jx+\binom j2a$ modulo one. Their arrangement has $O(n^4)$ regions, and boundaries are null. Thus block entropy is $O(\log n)$. Refining dyadic grids generate, proving zero entropy. These examples show that zero entropy allows a Lebesgue component as well as eigenvalues. They do not classify all spectral types or multiplicity functions.
