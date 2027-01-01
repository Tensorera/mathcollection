# Theorem 3.17(a)–(b)

**Label:** Theorem 3.17(a)–(b)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L504)

Work in the localized calculus with smooth off-diagonal kernels. Compactly supported chart cutoffs permit application of Proposition 3.10. Terms whose input and output supports are separated have smooth kernels, so they contribute zero principal symbol.

(b) First take ordinary Euclidean pairings. If $P$ has matrix symbol $p(x,\xi)$, interchange the two spatial variables of its kernel and take conjugate transpose. The phase retains the form $e^{i(x-y)\cdot\xi}$ and the amplitude becomes $p(y,\xi)^*$. Proposition 3.10 gives an operator of order $m$ with principal symbol $\sigma_m(p)(x,\xi)^*$. For bundle metrics and density the local amplitude is $(\rho(x)H_E(x))^{-1}p(y,\xi)^*\rho(y)H_F(y)$. On the diagonal the density cancels, leaving exactly the fibre adjoint. The integral identity on test sections identifies the result with the formal adjoint by uniqueness.

(a) In Euclidean local frames let $q'$ represent the ordinary adjoint of $Q$, so $Q=(Q^*)^*$. Fourier inversion expresses the composition kernel by the amplitude $p(x,\xi)q'(y,\xi)^*$. Each frequency derivative lowers the combined order by one, and the diagonal leading part is $\sigma_s(P)\sigma_r(Q)$. Proposition 3.10 reduces it to an order-$r+s$ symbol. Localizing the intermediate variable with a cutoff equal to one near the relevant diagonal leaves smooth off-diagonal contributions, since the other factor acts on a smooth compactly supported kernel there. A finite atlas on compact $X$ patches these calculations. Thus composition and adjunction have the asserted orders and principal symbols.
