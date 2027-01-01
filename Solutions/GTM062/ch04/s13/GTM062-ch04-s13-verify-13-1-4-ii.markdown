# 13.1.4. Example. Embedding theorems. (ii)

**Label:** 13.1.4. Example. Embedding theorems. (ii)

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch04-s13-ss01-the-regular-representation.tex#L51)

**Status:** Solved

The root property in the [statement](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch04-s13-ss01-the-regular-representation.tex#L33) should quantify over $G^*$, since the original group need not possess roots.

For any group $L$ embed it by right translations on the first coordinate of $L\times\mathbf Z$ into the full symmetric group of that set. Fix $g\in L$ and $n>0$. Write each integer uniquely as $kn+j$ with $0\le j<n$. Define a permutation $s$ by sending $(x,kn+j)$ to $(x,kn+j+1)$ for $j<n-1$, and sending $(x,kn+n-1)$ to $(xg,kn)$. This is bijective, with the backwards transition across a boundary multiplying by $g^{-1}$. Exactly one transition in every $n$ consecutive steps multiplies by $g$, so $s^n(x,i)=(xg,i)$.

Iterate this embedding starting at $G$. Every element in the union lies in a stage whose successor supplies a root of each positive degree, as required.
