"""Build a new set on top of an existing set's .blend, so the shared ground and buildings stay identical.

    from _derive import open_base
    sc = open_base("mizpah_and_the_stone.blend", "MIZPAH_root", hide=["MIZPAH_1056", ...])

Opens the base file (never saves over it: finish() writes <new script>.blend), points _common at its root
empty and its materials, and hides the base's scene collections that the new episode doesn't use.
"""
import os, bpy
import _common as C


def open_base(blend, root_name, hide=(), drop_suns=True):
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), blend)
    bpy.ops.wm.open_mainfile(filepath=path)
    C.ROOT = bpy.data.objects[root_name]
    C.MATS.clear()
    C.MATS.update({m.name: m for m in bpy.data.materials})
    for n in hide:
        c = bpy.data.collections[n]
        c.hide_render = c.hide_viewport = True
    if drop_suns:  # the new episode sets its own sun; light studies use the first sun they find
        for o in [o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "SUN"]:
            bpy.data.objects.remove(o)
    return bpy.context.scene
