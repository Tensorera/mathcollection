# GTM060 · App. 1 A, 2

- **Statement:** [back01-ss01-a-parallel-translation-on-surfaces.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back01-ss01-a-parallel-translation-on-surfaces.tex)
- **Status:** Solved

Let the sphere have radius $1$. The cone tangent to the sphere along the parallel of latitude $\lambda$ has its vertex on the axis, and its generators are tangent to the meridians; the length of a generator from the vertex to the parallel is $\cot\lambda$. The sphere and the cone have the same tangent planes along the parallel, and parallel translation along the parallel is the same on both surfaces: the covariant derivative is the projection of the ordinary derivative on the tangent plane.

Unroll the cone on the plane. The parallel, of length $2\pi\cos\lambda$, becomes an arc of a circle of radius $\cot\lambda$ with central angle $2\pi\cos\lambda/\cot\lambda=2\pi\sin\lambda$. On the plane the translated vector stays parallel to itself. At the start it points to the vertex $O$ (north). After going along the arc through the angle $2\pi\sin\lambda$, counterclockwise around $O$ (moving east, seen from above the north pole), the direction to $O$ has turned by $2\pi\sin\lambda$ counterclockwise, while the vector has not turned. So relative to the direction to the north the vector has turned by $2\pi\sin\lambda$ clockwise, that is to the east, or, which is the same modulo $2\pi$, by

```math
2\pi-2\pi\sin\lambda=2\pi(1-\sin\lambda)
```

counterclockwise, to the west. For $\lambda=60^\circ$ this is $360^\circ(1-0.8660)\approx48^\circ$, about $50^\circ$ to the west.

The area of the cap north of the parallel is $2\pi(1-\sin\lambda)$, so the angle is equal to the area (for the unit sphere), and the direction of rotation is that in which the vector's origin goes around the pole. $\blacksquare$
