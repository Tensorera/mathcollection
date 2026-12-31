# Chapter II §9 — Exercise 4. Quaternion matrices

**Label:** 4.

[Source, lines 26–32](../../../../ConvertedLatex%28EN%29/GTM030/chapters/ch02-s09-ex01-exercises.tex#L26-L32) · [Quaternion multiplication, lines 115–121](../../../../ConvertedLatex%28EN%29/GTM030/chapters/ch02-ex06-exercises.tex#L115-L121)

**Status:** Solved

Let $M(a)$ be the displayed matrix and $v(x)$ the row of coefficients of $x$ in the basis $1,i,j,k$. Its four rows are exactly $v(a),v(ia),v(ja),v(ka)$. For example $ia=-\alpha_1+\alpha_0i-\alpha_3j+\alpha_2k$. Real linearity therefore gives $v(x)M(a)=v(xa)$ for every quaternion $x$.

The entries depend linearly on $a$, so $M(a+b)=M(a)+M(b)$. Associativity gives $v(x)M(a)M(b)=v((xa)b)=v(x(ab))=v(x)M(ab)$. Taking $x=1,i,j,k$ proves equality of the four rows and hence $M(a)M(b)=M(ab)$. The first row determines $a$, so the map is injective and gives the required isomorphism into $R_4$.
