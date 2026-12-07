// AURA R1 original dimensioned geometry. mm. Bench fit-check only.
// No printed part here is flight-qualified. Guard rings are visual keep-outs.
part="assembly"; // [assembly,deck,bezel,camera,payload]
$fn=64;
p=300/sqrt(8); prop=127; guard=150;
module slot(l=10,w=3.4,h=5){hull(){for(x=[-(l-w)/2,(l-w)/2])translate([x,0,0])cylinder(d=w,h=h,center=true);}}
module deck(){difference(){hull(){for(x=[-45,45],y=[-31,31])translate([x,y,0])cylinder(r=5,h=3);}for(x=[-40,40],y=[-26,26])translate([x,y,1.5])slot();for(x=[-25,25])translate([x,0,1.5])slot(16,5,5);}}
module bezel(){difference(){cylinder(d=70,h=5);translate([0,0,-1])cylinder(d=45,h=7);for(a=[0,120,240])rotate([0,0,a])translate([29,0,-1])cylinder(d=3.4,h=7);}}
module camera(){difference(){union(){translate([-20,-10,0])cube([40,20,3]);translate([-20,7,0])cube([40,3,32]);}for(x=[-13,13])translate([x,0,1.5])slot(8,3.4,5);translate([0,8.5,19])rotate([90,0,0])cylinder(d=17,h=6,center=true);for(x=[-10,10])translate([x,8.5,19])rotate([90,0,0])cylinder(d=2.8,h=6,center=true);}}
module payload(){difference(){translate([-25,-18,0])cube([50,36,18]);translate([-22,-15,3])cube([44,30,16]);for(x=[-19,19])translate([x,0,1.5])slot(8,4,5);}}
module motor_envelope(){color("dimgray")translate([0,0,-15])cylinder(d=29,h=15);color([.1,.6,.9,.20])cylinder(d=prop,h=1);color([.3,.4,.5,.65])difference(){translate([0,0,-8])cylinder(d=guard,h=30);translate([0,0,-9])cylinder(d=140,h=32);}}
module assembly(){
 for(x=[-p,p],y=[-p,p]){color("#344354")hull(){translate([0,0,-11])cylinder(d=24,h=5);translate([x,y,-11])cylinder(d=24,h=5);}translate([x,y,0])motor_envelope();}
 color("#dce2ea")translate([0,0,-4])deck();
 color("#344354")translate([-45,-18,7])cube([90,36,35]); // battery envelope not actual model
 color("#aab8c5")translate([0,0,-14])rotate([0,180,0])bezel();
 color("white")translate([48,0,-9])rotate([0,0,-90])camera();
 color("#65798d")translate([0,0,-48])payload();
 color([.95,.95,1,.35])translate([0,0,10])scale([1,.85,.56])sphere(d=115); // housing envelope only
}
if(part=="deck")deck();else if(part=="bezel")bezel();else if(part=="camera")camera();else if(part=="payload")payload();else assembly();
