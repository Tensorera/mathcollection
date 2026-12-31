# V§1 Figure 30 example, verification of (ii), (iii), and (iv)

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s01-first-order-languages-first-order-structures-and-satisfaction.tex#L238-L306)

**Label:** V§1 Figure 30 example, verification of (ii), (iii), and (iv)

**Status:** Solved

The figure gives $N(a)=\{b\}$, $N(b)=\{a,c,d\}$, $N(c)=\{b,d\}$ and $N(d)=\{b,c\}$. The quantified condition for fixed $x,y$ says exactly that $N(x)\cup N(y)$ covers the four vertices.

For (ii) take $x=b,y=a$. Their neighborhoods cover $a,b,c,d$. For (iii) take $x=c,y=b$. The neighbors of $b$ cover $a,c,d$, and $c$ covers $b$. For (iv) take $x=d,y=b$, with $d$ covering $b$ and $b$ covering $a,c,d$. Together with the given witness $y=b$ for $x=a$, these establish the sentence.
