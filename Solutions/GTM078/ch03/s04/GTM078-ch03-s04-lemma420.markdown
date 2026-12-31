# III§4 Lemma 4.20, equivalence relation verification

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch03-s04-finite-state-acceptors.tex#L373-L388)

**Label:** III§4 Lemma 4.20, equivalence relation verification

**Status:** Solved

Associate to a word $w$ the set $C_w=\{(u,v)\in(\mathcal F^*)^2:uwv\in L\}$. Then $w\equiv_L w'$ means exactly $C_w=C_{w'}$. Reflexivity, symmetry and transitivity follow from the corresponding properties of equality of sets.

For completeness, if $w\equiv_L w'$ and $s\equiv_L s'$, then for any $u,v$ the membership of $uwsv$ in $L$ is equivalent first to that of $uw'sv$, using context $(u,sv)$, and then to that of $uw's'v$, using context $(uw',v)$. Hence $ws\equiv_L w's'$, so this is a monoid congruence. Choosing both context words empty shows that equivalent words have the same membership in $L$, making $L$ a union of classes.

Finally any monoid congruence $\theta$ saturating $L$ relates $uwv$ to $uw'v$ whenever $w\mathrel{\theta}w'$. Saturation makes their membership agree in every context. Thus $\theta\subseteq\equiv_L$, proving maximality as well.
