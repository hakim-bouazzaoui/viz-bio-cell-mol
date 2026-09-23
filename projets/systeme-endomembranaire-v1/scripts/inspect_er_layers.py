"""Inspect connected source parts without changing the saved ER model."""
from pathlib import Path
import json
import bpy
import bmesh
from mathutils import Vector

PROJECT = Path(__file__).resolve().parents[1]


def components(obj):
    mesh = bmesh.new()
    mesh.from_mesh(obj.data)
    bmesh.ops.remove_doubles(mesh, verts=list(mesh.verts), dist=.000001)
    mesh.verts.ensure_lookup_table()
    unseen = set(mesh.verts)
    groups = []
    while unseen:
        first = unseen.pop()
        group, stack = [first], [first]
        while stack:
            current = stack.pop()
            for edge in current.link_edges:
                other = edge.other_vert(current)
                if other in unseen:
                    unseen.remove(other)
                    group.append(other)
                    stack.append(other)
        groups.append(group)
    groups.sort(key=lambda group: (-len(group), sum(v.co.x for v in group)/len(group)))
    return mesh, groups


if __name__ == '__main__':
    bpy.ops.wm.open_mainfile(filepath=str(PROJECT/'blender/components/er-provided-01/er-provided-3d-0.1.0.blend'))
    report = {}
    for name in ('MODEL_ER_CISTERNAE', 'MODEL_ER_RIBOSOMES'):
        obj = bpy.data.objects[name]
        mesh, groups = components(obj)
        entries = []
        for index, group in enumerate(groups):
            points = [obj.matrix_world @ v.co for v in group]
            center = sum(points, Vector())/len(points)
            entries.append({'id':index,'vertices':len(group),'center':list(center),
                'min':[min(p[i] for p in points) for i in range(3)],
                'max':[max(p[i] for p in points) for i in range(3)]})
        report[name] = entries
        mesh.free()
    output = PROJECT/'renders/components/er-provided-01/layers.json'
    output.write_text(json.dumps(report,indent=2)+'\n')
    print('LAYER_REPORT', output)
