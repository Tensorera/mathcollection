# Theorem 19.13 — Direct construction of a discrete extension

**Label:** Theorem 19.13

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch19-elementary-equivalence.tex#L183)

**Status:** Solved

For a simple ordering $(A,\le)$ take $A\times\mathbb Z$ with the lexicographic order, comparing the first coordinates first. The map $a\mapsto(a,0)$ is injective and preserves and reflects the order. The immediate predecessor and successor of $(a,n)$ are $(a,n-1)$ and $(a,n+1)$. Indeed, any point whose first coordinate differs from $a$ is outside the entire interval between those adjacent points in the $a$-block. This constructs the desired discrete ordering directly.

For the application of Henkin's theorem, the class of discrete simple orders is axiomatized by the order axioms and the first-order requirements for immediate neighbors away from endpoints. Every finitely generated substructure of a simple order is finite in the relational language, and every finite simple order satisfies these requirements. Thus 19.13 also applies.
