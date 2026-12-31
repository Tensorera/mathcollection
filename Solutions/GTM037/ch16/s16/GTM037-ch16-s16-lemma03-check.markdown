# Lemma 16.3. — Four-square multiplication identity

**Label:** Lemma 16.3.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L56)

**Status:** Solved

Write $a=x_1,b=x_2,c=x_3,d=x_4$ and let $y$ be the column of the four $y_i$. The four expressions being squared on the right are the entries of $My$, where

$$M=\begin{pmatrix}a&b&c&d\\-b&a&-d&c\\-c&d&a&-b\\-d&-c&b&a\end{pmatrix}.$$

Each column has squared norm $S=a^2+b^2+c^2+d^2$. The six pairwise column products are respectively $ab-ab-cd+dc$, $ac+bd-ac-bd$, $ad-bc+bc-ad$, $bc-ad+ad-bc$, $bd+ac-bd-ac$ and $cd-cd-ab+ab$, all zero. Therefore $M^{\mathsf T}M=SI_4$. The sum of the four displayed squares is $y^{\mathsf T}M^{\mathsf T}My=S\sum_i y_i^2$, exactly the claimed product. In particular a product of two sums of four integer squares is again a sum of four integer squares.
