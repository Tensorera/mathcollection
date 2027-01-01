# Theorem 3.3. — Step 3.

**Label:** Theorem 3.3. — Step 3.

[Source and gluing verification](../../../../ConvertedLatex%28EN%29/GTM052/chapters/ch02-s03-first-properties-of-schemes.tex#L152-L162)

**Status:** Solved

Suppose the morphisms $f_i:U_i\to Y$ agree as scheme morphisms on all overlaps of an open cover of $X$. Their underlying maps glue to a continuous $f:X\to Y$, since inverse images of opens are unions of the corresponding open inverse images on the pieces.

For $V\subseteq Y$ open and $s\in\mathcal O_Y(V)$, the sections $f_i^\#(s)$ on $U_i\cap f^{-1}V$ agree on all overlaps. They glue uniquely to a section of $\mathcal O_X(f^{-1}V)$. This gives the map $f^\#$ on $V$. Addition, multiplication, identity and compatibility with restriction can be tested on the open cover and follow from the corresponding properties of the $f_i^\#$. At a point $x\in U_i$ the stalk map is that of $f_i$, hence is local. Thus $(f,f^\#)$ is a scheme morphism. Its underlying point map and all pullbacks of sections are forced by their restrictions, proving uniqueness. Conversely every morphism supplies compatible restrictions, establishing the claimed equivalence.
