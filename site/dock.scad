// Passive test pad in millimetres. XY origin is the marker centre.
// Marker outline and aircraft envelope are visual references only.
pad=450; thickness=6; marker=100; aircraft=362.132;
translate([-pad/2,-pad/2,0]) cube([pad,pad,thickness]);
%translate([-marker/2,-marker/2,thickness]) cube([marker,marker,0.2]);
%translate([-aircraft/2,-aircraft/2,thickness+1]) cube([aircraft,aircraft,1]);
