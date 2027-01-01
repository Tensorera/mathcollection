# Theorem 17.10 — verification

**Label:** Theorem 17.10 — verification

[Source](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch00-s17-the-pl-schonflies-theorem-in-r-3-17.tex#L226) · [Reduction](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch00-s17-the-pl-schonflies-theorem-in-r-3-17.tex#L205)

**Status:** Solved

Write the triangulated cell as $v*D$ with $D$ a triangulated disk. If $D$ has one triangle, the cell is already a tetrahedron. Otherwise choose a free boundary triangle $\tau$ of the disk, so that deleting it and taking the closure of the remainder gives another disk $D'$. The tetrahedron $v*\tau$ attaches to $v*D'$ along the cone on the attaching arc of $\tau$. This is a disk, and the rest of its boundary is the exposed complementary disk.

Push the exposed disk onto the attaching disk using the tetrahedral push property. Its supporting neighborhood can be confined to the given convex open set $W$ containing the boundary and kept away from the rest of the outer boundary except along the fixed rim. Indeed the cell lies in the convex hull of its boundary, and the two boundary portions meet only along that rim, where a polyhedral neighborhood can be tapered. The new boundary is exactly $\partial(v*D')$. Repetition reduces the disk to a single triangle. The finite composite carries the original boundary to a tetrahedral boundary and fixes the complement of $W$, as required.
