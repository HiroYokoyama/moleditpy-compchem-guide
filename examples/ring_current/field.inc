// the magnetic field: in this scene the viewer is on the side of -z
union
{ cylinder { <0,0,2.2>, <0,0,-2.5>, 0.05 }
  cone { <0,0,-2.5>, 0.14, <0,0,-3.0>, 0 }
  pigment { color rgb <0.1,0.3,0.9> }
  finish { ambient 0.4 diffuse 0.6 }
}
