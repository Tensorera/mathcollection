# 16.3.12(1)

**Label:** 16.3.12(1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L406)

For $u=B(e_j,e_k)$, the two translation identities give $T_au=e^{-ija}u=e^{-ika}u$ for every $a$. Thus $u=0$ if $j\ne k$. When $j=k=n$, comparison of Fourier coefficients gives $B(e_n,e_n)=a_ne_n$ for some scalar $a_n$.

To obtain a polynomial growth bound, apply the joint continuity of $B$ together with uniform boundedness to the trilinear pairing $(f,g,h)\mapsto B(f,g)(h)$. More directly, this pairing is separately continuous on three Fréchet spaces and hence jointly continuous by the multilinear uniform boundedness theorem. Thus its absolute value is bounded by $C p_r(f)p_s(g)p_t(h)$ for finite derivative seminorms $p_j$. Taking $(e_n,e_n,e_{-n})$ shows $|a_n|\leq C(1+|n|)^{r+s+t}$. Hence there is a distribution $A$ with $\widehat A(n)=a_n$.

Bilinearity gives $B(f,g)=A*f*g$ for polynomials. Approximate both smooth inputs by their Fourier polynomials in $C^\infty$. Continuity of $B$ and of smooth convolution with $A$ gives the formula for all smooth inputs. Testing on pairs $(e_n,e_n)$ also proves uniqueness.
