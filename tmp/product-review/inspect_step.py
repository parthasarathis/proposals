import os
import FreeCAD
import Import

source = os.environ["STEP_REVIEW_SOURCE"]
doc = FreeCAD.newDocument("Review")
Import.insert(source, doc.Name)
doc.recompute()
objects = [obj for obj in doc.Objects if hasattr(obj, "Shape") and not obj.Shape.isNull()]
solids = sum(len(obj.Shape.Solids) for obj in objects)
boxes = [obj.Shape.BoundBox for obj in objects]
boxes = [b for b in boxes if b.XLength < 1e6 and b.YLength < 1e6 and b.ZLength < 1e6]
xmin = min(b.XMin for b in boxes)
ymin = min(b.YMin for b in boxes)
zmin = min(b.ZMin for b in boxes)
xmax = max(b.XMax for b in boxes)
ymax = max(b.YMax for b in boxes)
zmax = max(b.ZMax for b in boxes)
print("GEOMETRY_OBJECTS={}".format(len(objects)))
print("SOLIDS={}".format(solids))
print("BOUNDING_BOX_MM={:.3f} x {:.3f} x {:.3f}".format(xmax-xmin, ymax-ymin, zmax-zmin))
