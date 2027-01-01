# 16.5.3(1) (the estimate (16.5.5))

**Label:** 16.5.3(1) (the estimate (16.5.5))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s05-a-theorem-of-kaczmarz-stein.tex#L52)

Write $u=U_\phi f$. Since $\widehat u(0)=0$, the primitive $g(x)=\int_0^xu(y)\,dy$ is $2\pi$-periodic. The intervals $[-b_k,-a_k]$ have disjoint interiors and lie in one interval of length $2\pi$. Therefore

$$\left|\sum_k[g(-b_k)-g(-a_k)]\right|\leq\sum_k\int_{-b_k}^{-a_k}|u(y)|\,dy\leq2\pi\|u\|_1.$$

The factor $2\pi$ converts ordinary Lebesgue integration to the book's normalized Haar norm. Finally $\|u\|_1\leq\|u\|_p\leq\|\phi\|_{p,p}\|f\|_p$, which gives (16.5.5).
