# Chapter III, §3 — the derivative of a family of connections

**Label:** Chapter III, §3 — the derivative of a family of connections

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch03-s03-chern-classes-of-differentiable-vector-bundles.tex#L179)

Hold the section $s$ and the scalar function $a$ fixed while differentiating $D_t(as)=da\otimes s+aD_ts$. The first summand has zero parameter derivative, so $\dot D_t(as)=a\dot D_t(s)$. Locally $D_ts=ds+\theta_t s$ in a fixed frame, giving $\dot D_ts=\dot\theta_t s$.

Indeed in a second fixed frame the connection matrix is $g^{-1}dg+g^{-1}\theta_tg$. Its derivative is $g^{-1}\dot\theta_tg$, the endomorphism-valued form transformation law. Thus the derivative is a global smooth endomorphism-valued one-form. Differentiating $\Theta_t=d\theta_t+\theta_t\wedge\theta_t$ further gives $\dot\Theta_t=d\dot\theta_t+\dot\theta_t\wedge\theta_t+\theta_t\wedge\dot\theta_t$. The fixed-frame hypothesis matters because a parameter-dependent change of frame would have additional derivative terms.
