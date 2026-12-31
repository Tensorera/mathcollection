# Example 8.3, integral curves and the non-Hausdorff quotient

**Label:** Example 8.3, integral curves and the non-Hausdorff quotient

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch06-s09-examples.tex#L4) · [Elapsed-time question](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch06-s09-examples.tex#L57)

**Status:** Solved

The vector field $(\cos^2x,\sin x)$ is smooth and bounded, so its solutions exist for every real time and define a flow. At $x=(k+1/2)\pi$ the motion is vertical at speed $(-1)^k$. In each intervening strip, $dy/dx=\sin x/\cos^2x$, so $y=\sec x+C$. Also $d(\tan x)/dt=1$, making $\tan x$ a time coordinate along each such curve. In the interior of a strip a small neighborhood on which the range of $\tan x$ has length less than one has disjoint integer translates.

At a vertical boundary line choose a small horizontal interval about its $x$-coordinate on which $\sin x$ has constant sign and absolute value greater than $1/2$. Choose a rectangle there of vertical height less than $1/2$. If integer-time-related points both lie in this rectangle, monotonicity of $x(t)$ keeps the intervening orbit segment within the horizontal interval. The vertical displacement over any nonzero integer time is then at least $1/2$, impossible. Thus the integer action is properly discontinuous everywhere.

For $0<a<\pi/2$ the points $(-\pi/2+a,0)$ and $(\pi/2-a,0)$ are on the same integral curve because their secants agree. The elapsed time is $\int_{-\pi/2+a}^{\pi/2-a}\sec^2x\,dx=2\cot a$. Taking $a_k=\arctan(2/k)$ makes this time the integer $k$ and gives $a_k\to0$. Hence arbitrarily close to the two limiting points $(-\pi/2,0)$ and $(\pi/2,0)$ are pairs in one integer orbit. The limiting points lie on different vertical lines and are not in one orbit. Their quotient images have no disjoint neighborhoods, proving non-Hausdorffness.
