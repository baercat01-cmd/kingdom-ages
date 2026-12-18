"""Blender (background, CPU): encode a JPEG frame folder to H.264 MP4, CRF 23.
blender -b --factory-startup --python maps/encode.py -- <frames_dir> <out.mp4> <fps>"""
import sys
from pathlib import Path
import bpy

src, out, fps = sys.argv[sys.argv.index("--") + 1:]
files = sorted(Path(src).glob("*.jpg"))
sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1920, 1080, 100
sc.render.fps = int(fps)
sc.frame_start, sc.frame_end = 1, len(files)
sc.view_settings.view_transform = "Standard"  # no AgX/Filmic tone change on the graphics
ed = sc.sequence_editor_create()
coll = ed.strips if hasattr(ed, "strips") else ed.sequences
s = coll.new_image("frames", str(files[0]), 1, 1)
for f in files[1:]:
    s.elements.append(f.name)
im = sc.render.image_settings
if hasattr(im, "media_type"):
    im.media_type = "VIDEO"
im.file_format = "FFMPEG"
ff = sc.render.ffmpeg
ff.format, ff.codec = "MPEG4", "H264"
ff.constant_rate_factor, ff.ffmpeg_preset = "MEDIUM", "GOOD"  # MEDIUM = CRF 23
ff.audio_codec = "NONE"
sc.render.filepath = out
bpy.ops.render.render(animation=True)
