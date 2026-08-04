import os
import sys

import FreeCAD
import Import
import Mesh
import MeshPart


def convert(source, destination, linear_deflection, angular_deflection):
    document = FreeCAD.newDocument("StepToStl")
    Import.insert(source, document.Name)
    document.recompute()

    meshes = []
    for obj in document.Objects:
        shape = getattr(obj, "Shape", None)
        if shape is None or shape.isNull():
            continue
        mesh = MeshPart.meshFromShape(
            Shape=shape,
            LinearDeflection=linear_deflection,
            AngularDeflection=angular_deflection,
            Relative=False,
        )
        meshes.append(mesh)

    if not meshes:
        raise RuntimeError("The STEP file contains no convertible solid or surface geometry.")

    combined = Mesh.Mesh()
    for mesh in meshes:
        combined.addMesh(mesh)
    combined.write(destination)
    FreeCAD.closeDocument(document.Name)


source = os.environ.get("STEP_TO_STL_SOURCE")
destination = os.environ.get("STEP_TO_STL_DESTINATION")
linear = os.environ.get("STEP_TO_STL_LINEAR")
angular = os.environ.get("STEP_TO_STL_ANGULAR")
if not all((source, destination, linear, angular)):
    raise RuntimeError("Conversion parameters were not supplied by the app")
convert(
    os.path.abspath(source),
    os.path.abspath(destination),
    float(linear),
    float(angular),
)
