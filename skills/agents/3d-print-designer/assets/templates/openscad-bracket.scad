// Milímetros; fuente paramétrica. Agujero vertical para prueba de exportación.
width_mm = 30;
depth_mm = 20;
height_mm = 8;
hole_diameter_mm = 6;
$fn = 96;
difference() {
    cube([width_mm, depth_mm, height_mm]);
    translate([width_mm/2, depth_mm/2, -1])
        cylinder(h=height_mm+2, d=hole_diameter_mm);
}
