# Example 8.1

**Label:** Example 8.1

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch02-s09-examples.tex#L4)

**Status:** Solved

For the sphere, take $p$ meridians from pole to pole and $q$ intermediate latitude circles. There are $pq+2$ vertices, $p(q+1)+pq$ edges and $p(q+1)$ regions, since the caps are triangular sectors. Their alternating sum is 2. Equivalently a rectangular grid on each of two hemispherical discs gives the same count after gluing, since each gridded disc contributes 1 and the shared boundary contributes zero.

For the torus, a periodic $p$ by $q$ grid has $pq$ vertices, $2pq$ edges and $pq$ faces, giving zero.

For the projective plane, use $2p$ equally spaced rays and $q$ circular levels including the boundary. Before pairing there are $1+2pq$ vertices, $4pq$ edges and $2pq$ faces. Pairing antipodal boundary points removes $p$ vertices and $p$ edges from the counts, so the alternating sum stays 1.

In every case inserting a diagonal into a quadrilateral increases both edge and face counts by one. Thus triangulating gives the claimed values independently of the chosen grid sizes, taken sufficiently large for a genuine simplicial triangulation.
