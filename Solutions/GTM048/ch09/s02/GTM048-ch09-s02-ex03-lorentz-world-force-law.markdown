# 9.2.3 LORENTZ WORLD-FORCE LAW

**Label:** 9.2.3 LORENTZ WORLD-FORCE LAW

[Source](../../../../ConvertedLatex%28EN%29/GTM048/chapters/ch09-s02-conventions.tex#L57)

**Status:** Solved

The source repeats number 9.2.3 here. Later references call this exercise 9.2.4. Its printed classical formula also loses the derivatives on position, and the claimed exact equivalence with Newtonian dynamics needs a low-speed qualification.

(a) Write $v=\dot r$, $\Gamma=(1-|v|^2)^{-1/2}$ and $q=e$ for charge. The momentum tangent is $(m\Gamma v,m\Gamma)$, with $dt/du=m\Gamma$. Substitution into $D_{\gamma'}\gamma'=q\widetilde F\gamma'$ and division by $dt/du$ gives exactly

$$\frac d{dt}(m\Gamma v)=q(E+v\times B),\qquad \frac d{dt}(m\Gamma)=qE\cdot v,$$

where fields are evaluated at $(r(t),t)$. Conversely the spatial equation implies the temporal one by taking its scalar product with $v$, since $v\cdot d(\Gamma v)/dt=d\Gamma/dt$. The two equations reconstruct the world-force law. Equivalently

$$m\dot v=\frac q\Gamma[E+v\times B-(E\cdot v)v].$$

Replacing $\Gamma$ by one and neglecting the higher-speed corrections gives the intended classical $m\ddot r=q(E+\dot r\times B)$. Exact equality would fail even for a constant electric field parallel to a nonzero velocity, when the exact acceleration is $qE/(m\Gamma^3)$.

(b) **Newtonian proof.** Dot the corrected classical force equation with $v$. The magnetic contribution is perpendicular to $v$, giving $d(m|v|^2/2)/dt=qE\cdot v$.

**Relativistic proof to Newtonian order.** The temporal world-force component gives $d(m\Gamma)/dt=qE\cdot v$ exactly. Expand $m\Gamma=m+m|v|^2/2+3m|v|^4/8+\cdots$ and retain the Newtonian kinetic term to obtain the stated work law to that order. More precisely the exact law for Newtonian kinetic energy along a relativistic trajectory is $d(m|v|^2/2)/dt=q(E\cdot v)/\Gamma^3$. Thus an exact proof of the printed Newtonian conclusion from fully relativistic dynamics is impossible without the approximation.
