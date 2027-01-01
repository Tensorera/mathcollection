# Example 2.8, logarithm branches

**Label:** Example 2.8, logarithm branches

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch06-s03-examples.tex#L88)

**Status:** Solved

Fix $z\ne0$ and $U_z=\{w:|w-z|<|z|\}$. For $w\in U_z$, the number $w/z$ lies in the disc of radius one about 1 and therefore has positive real part. Choose an argument $\theta_0$ of $z$. The function $\theta(w)=\theta_0+\arctan(\operatorname{Im}(w/z)/\operatorname{Re}(w/z))$ is a continuous argument of $w$ on $U_z$.

For each integer $k$, put $L_k(w)=\log|w|+i(\theta(w)+2\pi k)$. Then $\exp L_k(w)=w$, and all solutions of $\exp v=w$ occur once in this list. The images $L_k(U_z)$ are disjoint and connected. They are open in $\exp^{-1}(U_z)$ because the integer-valued function $(\operatorname{Im}v-\theta(\exp v))/(2\pi)$ is continuous there and its level sets are exactly those images. Thus they are the components, and $L_k$ is the inverse of the corresponding restricted exponential map. This proves the covering and elementary-neighborhood claims directly. Polar coordinates also give the product of the real exponential homeomorphism and the angular covering.
