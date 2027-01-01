# Chapter VI, §2 — A quadratic intermediate extension

**Label:** Chapter VI, §2, verification of the quadratic intermediate extension in the Galois argument

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch06-ex02-exercises.tex#L148)

**Status:** Solved

Put $K=\Phi(\sqrt{-1})$. Since $\Phi$ is ordered, $[K:\Phi]=2$. For $[E:\Phi]=2^e$ with $e>1$, the group $H=\operatorname{Gal}(E/K)$ is a nontrivial finite $2$-group of order $2^{e-1}$. Such a group has a subgroup of index two. Indeed its center has even order by the class equation, so it contains a central subgroup of order two. For a group of order two take the trivial subgroup, and otherwise induct on the quotient by that central subgroup and pull back an index-two subgroup. If $J$ is the resulting subgroup of $H$, then $\Gamma=E^J$ contains $K$ and $[\Gamma:K]=[H:J]=2$. This contradicts the preceding result that every element of $K$ is a square, since in characteristic zero any quadratic extension is obtained by adjoining a square root.
