# IV§4 Lemma 4.8, projected ultrafilter verification

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch04-s04-stone-duality.tex#L294-L350)

**Label:** IV§4 Lemma 4.8, projected ultrafilter verification

**Status:** Solved

Let $U$ be an ultrafilter on $B_1\times B_2$. The complementary elements $(1,0)$ and $(0,1)$ cannot both belong to $U$, and exactly one must belong. Suppose $(1,0)\in U$. For $(b,c)\in U$, meeting with $(1,0)$ gives $(b,0)\in U$. Conversely $(b,0)\in U$ implies $(b,c)\in U$ for all $c$ by upward closure. Hence $U=F\times B_2$ where $F=\pi_1(U)=\{b:(b,0)\in U\}$.

The family $F$ contains $1$, omits $0$, and is upward and meet closed by the corresponding properties of $U$. For every $b$, exactly one of $(b,0)$ and $(b',1)$ belongs to $U$. The latter belongs iff $(b',0)$ does, by the product description. Thus exactly one of $b,b'$ belongs to $F$, proving that $F$ is an ultrafilter. The second projection is the entire $B_2$ and therefore improper. When $(0,1)\in U$ the coordinate-reversed proof gives $U=B_1\times F$ with $F$ an ultrafilter of $B_2$. Thus precisely one projection is an ultrafilter.
