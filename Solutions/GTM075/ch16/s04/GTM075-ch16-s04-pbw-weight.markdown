# XVI.4, Lemma 4.1, weight induction

**Label:** XVI.4, Lemma 4.1, weight induction

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM075/chapters/ch16-the-universal-enveloping-algebra.tex#L331-L333)

Choose a basis adapted to the descending central series, listing earlier layers first. Then every nonzero component of $[x_i,x_j]$ has index $k>\max(i,j)$. Give $x_i$ weight $2^i$ and a word the sum of its letter weights. Replacing an adjacent inversion by $x_ix_j=x_jx_i+[x_i,x_j]$ preserves the weight of the swapped term. Each bracket term has weight at least $2^{\max(i,j)+1}\ge2^i+2^j$. Induct on word length and then inversion count. The bracket terms have smaller length and the swapped term fewer inversions, so every ordered term obtained has weight at least the original word's weight. Cancellation can only increase the minimum weight. This proves the claimed inequality and its linear extension.

The augmentation ideal $I$ is spanned by nonempty words. Every term of $I^q$ thus has weight at least $2q$ with indices starting at one. A nonzero PBW expansion has a finite minimum weight, so it cannot belong to all the $I^q$. Consequently $\bigcap_{q\ge1}I^q=0$, including the trivial case $L=0$.
