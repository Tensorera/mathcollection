# Example 5.2.4, radar verification

**Label:** Example 5.2.4, radar verification

[Source](../../../../ConvertedLatex%28EN%29/GTM048/chapters/ch05-s02-light-signals.tex#L42)

**Status:** Solved

At reflection write $x=l-s\sinh\theta$ and $t=s\cosh\theta$ for the second observer's position and time. Prior to collision the reflector is to the right, so the outgoing ray satisfies $t-x=u_0$ and the returning ray satisfies $t+x=u_2$. Substitution gives $se^\theta-l=u_0$ and $u_2=l+se^{-\theta}$. Eliminating $s$ yields

$u_2=u_0e^{-2\theta}+l(1+e^{-2\theta})=u_0e^{-2\theta}+2le^{-\theta}\cosh\theta$.

For two distinct emission times the slope $q=(u_2'-u_2)/(u_0'-u_0)$ determines $\theta=-\tfrac12\log q$. The intercept determines $l=(u_2-qu_0)/(1+q)$. These recover the second observer's line under the stated inertial-motion assumption.
