# Height and Type

**Label:** Height and Type — equivalence relation

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch04-s05-height-and-type.tex#L8-L16)

For heights $h,k$ write $I(h)=\{i:h_i=\infty\}$ and $D(h,k)=\{i:h_i\ne k_i\}$. The relation in the source is exactly $I(h)=I(k)$ together with finiteness of $D(h,k)$. It is reflexive since $D(h,h)$ is empty, and symmetric since the disagreement set is unchanged by interchanging the heights. If $h\sim k$ and $k\sim l$, then $I(h)=I(k)=I(l)$ and $D(h,l)\subseteq D(h,k)\cup D(k,l)$ is finite. Hence $h\sim l$, proving transitivity.
