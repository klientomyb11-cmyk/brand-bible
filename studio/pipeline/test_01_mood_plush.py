"""BiboStudio TEST 01: Blender check + plush material + mood-color system + render benchmark.
Status: WRITTEN, NOT YET RUN (no Blender was available when it was written).

Run (Blender 4.2+ / 5.x):
  blender -b --factory-startup -P test_01_mood_plush.py -- <BiboStudio folder>

Makes in <BiboStudio>/_tests/test_01/:
  frames/f_0001.png ...  (48 frames, 1920x1080)
  report.json            (Blender version, engine, GPU, seconds per frame)
The stand-in is a plain gumdrop shape, NOT the Bibo model: it only tests the material + mood system.
"""
import bpy, sys, os, json, time, platform

ROOT = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv else os.path.expanduser('~/BiboStudio')
CFG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'config', 'mood_palette.json')
OUT = os.path.join(ROOT, '_tests', 'test_01'); os.makedirs(os.path.join(OUT, 'frames'), exist_ok=True)
PAL = json.load(open(CFG))
MIX = PAL['mix_toward_mood']

def lin(hexs):
    """hex sRGB -> linear RGB (what Blender's colour sockets expect)"""
    h = hexs.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]

def mood_rgb(char, mood):
    m = PAL['aliases'].get(mood, mood)
    col = PAL['approved'].get(m) if m in PAL['approved'] else PAL['proposed_pending_approval'].get(m)
    return lin(col or PAL['base'][char])   # happy / unknown -> base colour

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
report = {'blender': bpy.app.version_string, 'os': platform.platform(), 'python': platform.python_version()}

# ---------- GPU detection (for Cycles stills later; EEVEE uses the GPU automatically) ----------
gpu = None
try:
    prefs = bpy.context.preferences.addons['cycles'].preferences
    for t in ('OPTIX', 'CUDA', 'HIP', 'METAL', 'ONEAPI'):
        try:
            prefs.compute_device_type = t; prefs.get_devices()
            devs = [d for d in prefs.devices if d.type == t]
            if devs:
                for d in devs: d.use = True
                gpu = {'backend': t, 'devices': [d.name for d in devs]}; break
        except Exception:
            pass
except Exception as e:
    report['gpu_error'] = str(e)
report['gpu'] = gpu

# ---------- engine ----------
for eng in ('BLENDER_EEVEE_NEXT', 'BLENDER_EEVEE'):
    try: sc.render.engine = eng; break
    except Exception: pass
report['engine'] = sc.render.engine
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1920, 1080, 100
sc.frame_start, sc.frame_end = 1, 48
sc.render.fps = 24
sc.render.image_settings.file_format = 'PNG'
sc.render.filepath = os.path.join(OUT, 'frames', 'f_')
try: sc.view_settings.view_transform = 'AgX'
except Exception: pass
sc.view_settings.exposure = 0.3

# ---------- world ----------
w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (*lin('#FFF1E3'), 1)
w.node_tree.nodes['Background'].inputs[1].default_value = 0.8

# ---------- plush material with mood colour ----------
def plush_material(name, char):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; L = nt.links
    bs = N['Principled BSDF']
    # mood colour comes from the object's custom property "mood_color" (animatable)
    attr = N.new('ShaderNodeAttribute'); attr.attribute_type = 'OBJECT'; attr.attribute_name = 'mood_color'
    mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.inputs['Factor'].default_value = MIX
    sock = lambda coll, nm: [x for x in coll if x.name == nm and x.type == 'RGBA'][0]   # Mix node has float/vector/colour sockets with the same names
    sock(mix.inputs, 'A').default_value = (*lin(PAL['base'][char]), 1)
    L.new(attr.outputs['Color'], sock(mix.inputs, 'B'))
    L.new(sock(mix.outputs, 'Result'), bs.inputs['Base Color'])
    bs.inputs['Roughness'].default_value = 0.82
    for k, v in (('Sheen Weight', 1.0), ('Sheen Roughness', 0.35)):
        if k in bs.inputs: bs.inputs[k].default_value = v
    if 'Sheen Tint' in bs.inputs:
        try: bs.inputs['Sheen Tint'].default_value = (1, 1, 1, 1)
        except Exception: bs.inputs['Sheen Tint'].default_value = 0.5
    # soft fabric micro-bump
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 180; nz.inputs['Detail'].default_value = 6
    bump = N.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = 0.12; bump.inputs['Distance'].default_value = 0.02
    L.new(nz.outputs['Fac'], bump.inputs['Height']); L.new(bump.outputs['Normal'], bs.inputs['Normal'])
    return m

def flat_material(name, hexs, rough=0.3, coat=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; bs = m.node_tree.nodes['Principled BSDF']
    bs.inputs['Base Color'].default_value = (*lin(hexs), 1); bs.inputs['Roughness'].default_value = rough
    if coat and 'Coat Weight' in bs.inputs: bs.inputs['Coat Weight'].default_value = coat
    return m

# ---------- stand-in gumdrop (test shape only) ----------
root = bpy.data.objects.new('BIBO_TEST_root', None); sc.collection.objects.link(root)
bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=48, ring_count=24, location=(0, 0, 1.05))
body = bpy.context.active_object; body.name = 'BIBO_TEST_body'; body.scale = (1, .92, 1.1)
body.modifiers.new('sub', 'SUBSURF').levels = 2; bpy.ops.object.shade_smooth()
body.data.materials.append(plush_material('MAT_plush_bibo', 'bibo'))
body.parent = root
MOOD_PARTS = [body]   # every object that wears the body colour (body, horns; later fins, feet, tuft)
eye_w = flat_material('MAT_eye_white', '#FFFFFF', .15, .8); eye_p = flat_material('MAT_eye_pupil', '#1A1A2E', .05, 1.0)
for sx in (-1, 1):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.22, location=(sx * .34, -.86, 1.35)); e = bpy.context.active_object
    e.scale = (1, .55, 1.15); e.data.materials.append(eye_w); bpy.ops.object.shade_smooth(); e.parent = root
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.13, location=(sx * .34, -.97, 1.33)); p = bpy.context.active_object
    p.scale = (1, .5, 1.15); p.data.materials.append(eye_p); bpy.ops.object.shade_smooth(); p.parent = root
for sx in (-1, 1):
    bpy.ops.mesh.primitive_cone_add(radius1=.14, depth=.45, location=(sx * .55, 0, 2.15), rotation=(0, sx * -.45, 0))
    h = bpy.context.active_object; h.data.materials.append(body.data.materials[0]); bpy.ops.object.shade_smooth(); h.parent = root; MOOD_PARTS.append(h)

# ---------- mood animation: happy -> excited -> happy (only the body colour changes) ----------
def key_mood(obj, char, mood, frame):
    obj['mood_color'] = mood_rgb(char, mood) + [1.0]
    obj.keyframe_insert('["mood_color"]', frame=frame)
for f, m in ((1, 'happy'), (8, 'happy'), (20, 'excited'), (32, 'excited'), (44, 'happy')):
    for part in MOOD_PARTS: key_mood(part, 'bibo', m, f)
# small squash/bounce so the test also shows motion
for f, s in ((1, 1.0), (14, 1.06), (20, .96), (26, 1.04), (44, 1.0)):
    root.scale = (1 / s ** .5, 1 / s ** .5, s); root.keyframe_insert('scale', frame=f)

# ---------- lights + camera ----------
def area(name, loc, energy, size, col):
    d = bpy.data.lights.new(name, 'AREA'); d.energy = energy; d.size = size; d.color = col
    o = bpy.data.objects.new(name, d); o.location = loc; sc.collection.objects.link(o)
    c = o.constraints.new('TRACK_TO'); c.target = body; return o
area('KEY', (-3, -4, 4), 900, 3, (1, .95, .88)); area('FILL', (4, -3, 2), 300, 4, (.88, .93, 1)); area('RIM', (0, 4, 3.5), 600, 2, (1, 1, 1))
bpy.ops.mesh.primitive_plane_add(size=30); fl = bpy.context.active_object; fl.data.materials.append(flat_material('MAT_floor', '#FBE7D6', .9))
cam = bpy.data.objects.new('CAM', bpy.data.cameras.new('CAM')); sc.collection.objects.link(cam); sc.camera = cam
cam.location = (2.6, -5.6, 2.2); cam.data.lens = 50
c = cam.constraints.new('TRACK_TO'); c.target = body

# ---------- benchmark render ----------
times = []; t0 = [0]
bpy.app.handlers.render_pre.append(lambda *a: t0.__setitem__(0, time.time()))
bpy.app.handlers.render_post.append(lambda *a: times.append(time.time() - t0[0]))
start = time.time()
bpy.ops.render.render(animation=True)
report['frames'] = len(times)
report['seconds_per_frame_avg'] = round(sum(times) / max(1, len(times)), 3)
report['total_seconds'] = round(time.time() - start, 1)
report['projected_hours_per_7min_episode'] = round(report['seconds_per_frame_avg'] * 7 * 60 * 24 / 3600, 2)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, 'test_01.blend'))
json.dump(report, open(os.path.join(OUT, 'report.json'), 'w'), indent=2)
print('TEST01_REPORT', json.dumps(report))
