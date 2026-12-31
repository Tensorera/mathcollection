# Theorem 14.3 — verification

**Label:** Theorem 14.3 — verification

[Verification prompt](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch00-s14-ex01-problem-set-14.tex#L3) · [Theorem 14.3](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch00-s14-the-fundamental-group-summary-14.tex#L67)

**Status:** Solved

By Theorem 14.2 the product descends to classes. For any path $a$ and continuous reparametrizations $u,v:[0,1]\to[0,1]$ fixing zero and one, the formula $a((1-s)u(t)+sv(t))$ is an endpoint-fixed homotopy between the reparametrized paths. In particular it allows constant waiting intervals.

Traverse $p,q,r$ in three equal time intervals to form a reference loop. Both $(pq)r$ and $p(qr)$ are reparametrizations of it by piecewise linear increasing changes of time, since their successive break times are $1/4,1/2$ and $1/2,3/4$. Thus multiplication is associative on classes. Similarly $ep$ and $pe$ differ from $p$ by waiting periods and represent its class, so $\bar e$ is the identity.

Write $p^{-1}(t)=p(1-t)$. The homotopy $H(t,s)=p((1-s)\min(2t,2-2t))$ contracts $pp^{-1}$ to the constant loop while fixing the endpoints. Applying the same formula to $p^{-1}$ contracts $p^{-1}p$. Hence $\overline{p^{-1}}$ is a two-sided inverse. All group axioms follow.
