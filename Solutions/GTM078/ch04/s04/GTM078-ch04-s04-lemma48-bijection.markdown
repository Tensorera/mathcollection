# IV§4 Lemma 4.8, verification of the map β

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch04-s04-stone-duality.tex#L350-L372)

**Label:** IV§4 Lemma 4.8, verification of the map β

**Status:** Solved

Use tagged points $(i,F)$ in the disjoint union $B_1^*\sqcup B_2^*$. Each product ultrafilter has exactly one of the forms $F\times B_2$ or $B_1\times F$, with $F$ a proper ultrafilter on the indicated factor. Thus $\beta(U)=(i,\pi_i(U))$ for the unique proper projection determines $U$ entirely, proving injectivity. Conversely $F\times B_2$ is an ultrafilter whenever $F\in B_1^*$, since it is a proper filter and decides each complementary pair by the first coordinate. Similarly $B_1\times F$ works for the second factor. These give the inverse map, proving surjectivity.

For a basic clopen set the correct membership test is $\beta(U)=(i,F)$ with $b_i\in F$. Therefore $\beta(N_{(b_1,b_2)})=(\{1\}\times N_{b_1})\cup(\{2\}\times N_{b_2})$. Taking the other $b_j=0$ gives the individual tagged basic sets as images. The bijection and these basis formulas prove that $\beta$ is a homeomorphism.

**Source correction.** The intermediate condition on line 371 using $b_1\in\pi_1(U)$ or $b_2\in\pi_2(U)$ is always true because one projection is the entire factor. Only the proper projection should be tested. The final tagged-union formula is correct with this qualification.
