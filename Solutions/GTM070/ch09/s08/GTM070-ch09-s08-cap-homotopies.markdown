# Lemma 8.3. Verification of the homotopies D and E

**Label:** Lemma 8.3. Verification of the homotopies D and E

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch09-s08-appendix-proof-of-two-lemmas-about-cap-products.tex#L527-L546)

For a fixed chain $c$ define $F_c(u)=(-1)^q u\cap c$ on degree-$q$ cochains. Using (8.1) gives $\partial F_c(u)+F_c(\delta u)=u\cap\partial c$, since the two terms involving $\delta u$ have opposite signs. The same identity holds after restricting the input cochain or including the output chain.

Apply it componentwise to $D$ with $c=b_\alpha$. The first term of $\partial b_\alpha=q_{\alpha\#}v'_\alpha-m_{\alpha\#}v'$ yields the corresponding component of $\beta'\varphi$ by cap naturality. The second yields that of $\varphi'\alpha'$. Thus $\partial D+D\delta=\beta'\varphi-\varphi'\alpha'$.

For $E$ use $F_{a_1}(u)-F_{a_2}(v)$. Substitute $\partial a_\alpha=i_{\alpha\#}\mu'-k_{\alpha\#}v'_\alpha$. The two $\mu'$ terms contract with $i_1^\#u-i_2^\#v$, yielding $\gamma'\psi$. The remaining terms are the negative of the difference of the included contractions defining $\psi'\beta'$. This proves $\partial E+E\delta=\gamma'\psi-\psi'\beta'$. These computations use precisely the signed differential making (8.1) valid.
