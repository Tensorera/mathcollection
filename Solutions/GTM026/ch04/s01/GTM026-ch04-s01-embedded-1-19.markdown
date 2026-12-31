# Chapter 4, Section 1, 1.19 Distal Transformation Groups.

**Label:** 1.19 Distal Transformation Groups.

[Source, lines 166–189](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch04-s01-minimal-algebras-interactions-with-topological-dynamics.tex#L166)

**Status:** Solved

For the rotation put $u(t)=\theta_0+\gamma t$. Differentiating $x=r_0\cos u$, $y=r_0\sin u$ gives $x'=-\gamma r_0\sin u=-\gamma y$ and $y'=\gamma r_0\cos u=\gamma x$. At zero the values are the prescribed Cartesian coordinates. Addition of angles gives the group action law and each rotation preserves Euclidean distance, so two distinct points stay separated by their initial distance.

For the second formula put $r(t)=1-e^{-t^2}(1-r_0)$. Then $r'=2t(1-r)$, and multiplying by $\cos\theta_0,\sin\theta_0$ gives the displayed differential equations and initial values. The distance to the boundary point on the same ray is $e^{-t^2}(1-r_0)$, tending to zero for interior starting points.

There is a qualification to this second example. Its time maps do not give an action of the additive group: successive times $s,t$ multiply the distance to the boundary by $e^{-s^2-t^2}$, whereas time $s+t$ multiplies it by $e^{-(s+t)^2}$. Also a nonzero time map is not onto the annulus. It is a valid nonautonomous solution exhibiting approach of trajectories, but is not a non-distal transformation group as defined in the section.
