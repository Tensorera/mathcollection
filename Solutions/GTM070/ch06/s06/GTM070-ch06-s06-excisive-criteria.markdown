# Definition 6.1. Sufficient conditions (a) and (b) for an excisive couple

**Label:** Definition 6.1. Sufficient conditions (a) and (b) for an excisive couple

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch06-s06-formulas-for-the-homology-groups-of-product-spaces.tex#L73-L81)

Write $U=X_1\cup X_2$ and $D=X_1\cap X_2$.

(a) If the relative interiors cover $U$, then $\{X_1,X_2\}$ is a generalized open cover of $U$. Its small-chain complex is exactly $C(X_1)+C(X_2)$. The small-chain theorem makes the inclusion into $C(U)$ a homology isomorphism.

(b) Suppose $X_1,X_2$ are CW subcomplexes. Then $U,D$ are subcomplexes. The relative cellular complex of $(X_1,D)$ has basis the cells of $X_1$ outside $D$. These are exactly the cells of $U$ outside $X_2$. The inclusion identifies the two relative cellular complexes, since the corresponding cellular boundary coefficients are the same after quotienting. Cellular homology and naturality therefore give an isomorphism $H_*(X_1,D)\to H_*(U,X_2)$.

To recover the required chain statement, compare the short exact sequences with common first complex $C(X_2)$ and middle complexes $C(X_1)+C(X_2)$ and $C(U)$. The quotient of the first middle complex by $C(X_2)$ identifies with $C(X_1,D)$ by the cube bases. The quotient map is the relative homology isomorphism just proved. The five-lemma on the resulting exact sequences gives the desired isomorphism on the middle complexes.
