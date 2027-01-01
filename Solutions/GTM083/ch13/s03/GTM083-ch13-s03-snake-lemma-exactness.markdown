# §13.3. Iwasawa's Theorem

**Label:** Section 13.3, exactness left to the reader

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch13-s03-iwasawa-s-theorem.tex#L442)

## Solution

Abbreviate $\nu=\nu_{n,e}$, $Y'=\nu Y$, $E'=\nu E$. Let $\phi':Y'\to E'$ be the restriction of $\phi:Y\to E$, and $\phi'':Y/Y'\to E/E'$ its induced map. The connecting map is

$$\partial:\ker\phi''\to E'/\phi(Y'),\qquad y+Y'\mapsto\phi(y)+\phi(Y').$$

Membership in the kernel means $\phi(y)\in E'$. Replacing $y$ by $y+y'$ changes its image by $\phi(y')$, so the map is well-defined and additive.

The inclusion $\ker\phi'\to\ker\phi$ is injective. The kernel of $\ker\phi\to\ker\phi''$ consists of $\ker\phi\cap Y'=\ker\phi'$. Next, $\partial(y+Y')=0$ exactly when $\phi(y)=\phi(y')$ for some $y'\in Y'$, which is equivalent to the class having a representative $y-y'\in\ker\phi$. Thus exactness holds at $\ker\phi''$.

The kernel of $E'/\phi(Y')\to E/\phi(Y)$ consists of classes represented by $\phi(y)\in E'$. These are precisely the images under $\partial$. The kernel of $E/\phi(Y)\to E/(E'+\phi(Y))$ consists of classes represented by elements of $E'$, exactly the image of the preceding map. The last quotient is $\operatorname{coker}\phi''$ and is reached surjectively. This establishes the complete six-term exact sequence with zeros at both ends.

In particular $|\ker\phi''|\le|\ker\phi|\,|\operatorname{coker}\phi'|$. Multiplication by $\nu$ maps $E/\phi(Y)$ onto $E'/\phi(Y')$, yielding the bound $|\ker\phi''|\le|\ker\phi|\,|\operatorname{coker}\phi|$ used in the text.
