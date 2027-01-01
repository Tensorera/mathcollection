# Run in a fresh Maple session with read "worksheet10_5.mpl";
kernelopts(version);
pde := diff(u(t,x),t) - diff(u(t,x),x,x) = -(x+t^2)*exp(-x*t):
data := {u(t,0)=1, u(t,1)=exp(-t), u(0,x)=1}:
infolevel['pdsolve/numeric'] := 3:
setupMS := table(): finalMS := table(): surfaceMS := table():
# Pass zero warms up both paths. Use a fresh solver for every surface.
for j from 0 to 9 do
    a := time[real]():
    V := pdsolve(pde,data,numeric):
    b := time[real]():
    sample := V:-value(t=1.0):
    c := time[real]():
    W := pdsolve(pde,data,numeric):
    surfacePlot := W:-plot3d(t=0..1,x=0..1.0,orientation=[50,40],
                              numpoints=2000,axes=framed,color="gray"):
    d := time[real]():
    setupMS[j] := 1000*(b-a):
    finalMS[j] := 1000*(c-a):
    surfaceMS[j] := 1000*(d-c):
end do:
for runs in [[seq(setupMS[i],i=1..9)], [seq(finalMS[i],i=1..9)],
             [seq(surfaceMS[i],i=1..9)]] do
    print(runs, 'median_ms'=sort(runs)[5]):
end do:
V:-settings();
sample;
# Compare the returned profile against exp(-x) at its reported coordinates.
