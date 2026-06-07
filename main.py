from build123d import *
from math import sqrt
from scipy.spatial import ConvexHull
from ocp_vscode import show

verts = [(1,1,1), (1,-1,-1), (-1,1,1), (-1,-1,1)]
faces = []
for tri in ConvexHull(verts).simplices:
    faces.append(Face(Wire.make_polygon([verts[i] for i in tri])))


tetra = Solid(Shell(faces)).clean()
tetra = tetra.scale(40/Vector(tetra.vertices()[0]).length)

hole_rad = 5
hole_len = 120
holes = (
    Rot(0, 90, 0) * Cylinder(hole_rad, hole_len) +
    Rot(90, 0, 0) * Cylinder(hole_rad, hole_len) +
    Cylinder(hole_rad, hole_len)
)

part = tetra - holes


export_step(part, "tet.step")
export_stl(part, "tet.stl")

show(part)
