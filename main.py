from build123d import *
from math import sqrt
from scipy.spatial import ConvexHull
from ocp_vscode import show

verts = [(6,0,0),(-6,0,0),(0,0,6),(0,0,-6),
         (5,1,0),(-5,1,0),(0,1,5),(0,1,-5),
         (5,1,1),(-5,1,1),(1,1,5),(1,1,-5),
         (5,1,-1),(-5,1,-1),(-1,1,5),(-1,1,-5),]
faces = []
for tri in ConvexHull(verts).simplices:
    faces.append(Face(Wire.make_polygon([verts[i] for i in tri])))


tetra = Solid(Shell(faces)).clean()
#tetra = tetra.scale(40/Vector(tetra.vertices()[0]).length)
box = Pos(0,0.5,0)*Rot(0,45,0)*Box(9*sqrt(2)/2,1,9*sqrt(2)/2)
hole_rad = 0.25
hole_len = 120
holes = (
#     Rot(0,45,0) * Rot(0, 45, 0) *Cylinder(hole_rad, hole_len) +
#    Rot(0,225,0) * Rot(0, 45, 0) *Cylinder(hole_rad, hole_len) +
#    Rot(0,135,0) * Rot(0, 45, 0) *Cylinder(hole_rad, hole_len) +
    Pos(0,-5,0)*(Rot(0, 0, 0) * Rot(45, 0, 0) * Cylinder(hole_rad, hole_len)+
    Rot(0, 90, 0) * Rot(45, 0, 0) * Cylinder(hole_rad, hole_len)+
    Rot(0, 180, 0) * Rot(45, 0, 0) * Cylinder(hole_rad, hole_len)+
    Rot(0, 270, 0) * Rot(45, 0, 0) * Cylinder(hole_rad, hole_len))+
    Pos(5.25/2, 0, 5.25/2) * Rot(90, 0, 0) * Cylinder(hole_rad, hole_len)+
    Pos(5.25/2, 0, -5.25/2) * Rot(90, 0, 0) * Cylinder(hole_rad, hole_len)+
    Pos(-5.25/2, 0, 5.25/2) * Rot(90, 0, 0) * Cylinder(hole_rad, hole_len)+
    Pos(-5.25/2, 0, -5.25/2) * Rot(90, 0, 0) * Cylinder(hole_rad, hole_len)
)

part = tetra - box - holes


export_step(part, "tet.step")
export_stl(part, "tet.stl")

show(part)
