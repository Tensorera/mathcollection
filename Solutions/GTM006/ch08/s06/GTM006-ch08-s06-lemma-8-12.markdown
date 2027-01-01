# Lemma 8.12 (ii) and (iii), unnumbered exercise, line 22

[Source](../../../../ConvertedLatex%28EN%29/GTM006/chapters/ch08-s06-on-the-solubility-of-the-autotopism-group.tex#L8-L22)

**Status:** Solved

Write $P(x),Q(y),R(z)$ for the three additive bijections, so $P(x)Q(y)=R(xy)$, $P(b)=Q(a)=1$, $P(x)=R(xa)$ and $Q(y)=R(by)$.

**Middle nucleus.** For $n\in N_m$, applying $R$ to $(xn)y=x(ny)$ gives $P(xn)Q(y)=P(x)Q(ny)$. Set $x=b,y=a$ to obtain the common element $c=P(bn)=Q(na)=R((bn)a)=R(b(na))$. Separately setting $y=a$ and $x=b$ gives $P(xn)=P(x)c$ and $Q(ny)=cQ(y)$. Substituting back yields $(P(x)c)Q(y)=P(x)(cQ(y))$. Surjectivity gives $c\in N_m$. This is exactly the companion $n\mapsto(bna)R$.

**Left nucleus.** For $n\in N_l$, applying $R$ to $(nx)y=n(xy)$ gives $P(nx)Q(y)=R(n(xy))$. Set $x=b$ and use $Q(y)=R(by)$ to obtain $R(nz)=P(nb)R(z)$ for every $z$, since $by$ runs over $D$. Set $y=a$ in the original identity to get $P(nx)=P(nb)P(x)$. Hence with $c=P(nb)=R((nb)a)$ we have $(cP(x))Q(y)=c(P(x)Q(y))$, so $c\in N_l$. This is the stated left companion.

Both companions are additive by their formulas. For the middle case apply $P(xn)=P(x)c_n$ successively to $(xn)m=x(nm)$ to obtain $c_{nm}=c_nc_m$, taking $P(x)=1$. For the left case apply $P(nx)=c_nP(x)$ to $(nm)x=n(mx)$ and again take $P(x)=1$. Both maps fix one. Their injectivity follows from the displayed intertwining identities. To see surjectivity without a finiteness assumption, repeat these arguments for the inverse autotopism $(P^{-1},Q^{-1},R^{-1})$. Its companion undoes the original one by the intertwining identities and uniqueness of the multiplier, in both orders. Thus both companions are automorphisms.
