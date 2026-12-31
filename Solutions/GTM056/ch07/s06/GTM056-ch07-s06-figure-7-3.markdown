# Figure 7.3, verification of the construction of X′

**Label:** Figure 7.3, verification of the construction of X′

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch08-s06-grushko-s-theorem.tex#L77) · [Figure 7.3](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch08-s06-grushko-s-theorem.tex#L80)

**Status:** Solved

Map all the new edges to the common basepoint. Read the boundaries in the figure, ignoring the constant portions. The orange discs $e_1,e_2,e_3,e_6$ each have two remaining orange edges, so their boundary classes are trivial in $C_2$ regardless of direction. For $e_4$ one can traverse $b_2,c_1,b_3,c_2^{-1},b_1,c_4^{-1}$, giving $b^3=1$. For $e_5$ the two nonconstant portions are $b_2$ and $b_3^{-1}$, giving $bb^{-1}=1$. Reversing a boundary orientation only inverts its class. Each boundary loop is therefore nullhomotopic in its designated summand, and the disc extension criterion supplies the desired extensions. They agree on the common edges and define a continuous map by the CW topology.

The six new edges have endpoint pairs $41,32,43,56,51,60$, where $ij$ abbreviates $v_iv_j$. They connect all seven vertices and have six edges, hence form a tree. Both colored subcomplexes contain this tree and every remaining cell meets it along its boundary, so both are connected. Only the new edges and the vertices have both colors.

Finally collapse $e_6$ across $c_6$, then $e_5$ across $c_5$, and $e_4$ across $c_4$. The remaining discs $e_1,e_2,e_3$ can be collapsed across $c_1,c_2,c_3$, respectively. At each step the indicated edge is free and the disc retracts onto its remaining boundary arc relative to that arc. The resulting strong deformation retraction fixes precisely the original complex throughout and ends on $X$.
