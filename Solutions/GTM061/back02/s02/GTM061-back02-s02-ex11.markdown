# Appendix B, Exercise 11

**Label:** Appendix B, Exercise 11

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/back02-s02-ex01-exercises.tex#L135)

**Status:** Solved

The first relation in the source is truncated. Write it as $F:A\rightsquigarrow B$, with $G:B\rightsquigarrow C$. Put $J=\operatorname{Ind}F$, $R=\operatorname{Im}F$, $K=\ker G$ and $D=\operatorname{Dom}G$.

**First sequence.** The first map is inclusion. The map $\ker(GF)\to K/(K\cap J)$ sends $a$ to $b+(K\cap J)$ for a witness $aFbG0$. Differences between witnesses lie in $K\cap J$, so this is well defined and additive. Its kernel is $\ker F$: a witness in $J$ can be subtracted from the output, and an input related to zero has zero as a witness. Its image is $(K\cap R)/(K\cap J)$.

The next map $K/(K\cap J)\to D/(D\cap R)$ is induced by inclusion since $J\subseteq R$. Its kernel is the preceding image. Define $D/(D\cap R)\to C/\operatorname{Im}(GF)$ by choosing $bGc$ and sending the class of $b$ to the class of $c$. The ambiguity $\operatorname{Ind}G$ lies in $\operatorname{Im}(GF)$, and inputs in $D\cap R$ have outputs there. Thus the map is well defined. If $c\in\operatorname{Im}(GF)$, choose $b'\in R$ with $b'Gc$. Then $b-b'\in K$, so the kernel is precisely the preceding image. Conversely every element of $K$ has output zero.

The image is $\operatorname{Im}G/\operatorname{Im}(GF)$, which is the kernel of the natural surjection $C/\operatorname{Im}(GF)\to C/\operatorname{Im}G$. This proves exactness throughout the first sequence.

**Second sequence.** Apply the first sequence to $G^{-1}:C\rightsquigarrow B$ followed by $F^{-1}:B\rightsquigarrow A$. Their composite is $(GF)^{-1}$. For any relation $L$, inversion exchanges kernel with indeterminacy and domain with image, while $\operatorname{Cok}(L^{-1})=\operatorname{Coin}L$. Consequently the first two nonzero terms become $\operatorname{Ind}G$ and $\operatorname{Ind}(GF)$. The next two become $J/(J\cap K)$ and $R/(R\cap D)$, and the last two become $\operatorname{Coin}(GF)$ and $\operatorname{Coin}F$. The maps and exactness are exactly those of the asserted second sequence.
