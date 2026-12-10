"""Open this in Blender (Scripting tab > Open) and press Run Script.
It starts TEST 01 in a separate background Blender so this window stays usable.
Log: BiboStudio/_tests/test_01_log.txt   Results: BiboStudio/_tests/test_01/
"""
import bpy, subprocess, os
ROOT = os.path.join(os.path.expanduser('~'), 'BiboStudio')
script = os.path.join(ROOT, 'pipeline', 'test_01_mood_plush.py')
os.makedirs(os.path.join(ROOT, '_tests'), exist_ok=True)
log = open(os.path.join(ROOT, '_tests', 'test_01_log.txt'), 'w')
subprocess.Popen([bpy.app.binary_path, '-b', '--factory-startup', '-P', script, '--', ROOT],
                 stdout=log, stderr=subprocess.STDOUT)
print('TEST 01 started in the background:', bpy.app.binary_path)
