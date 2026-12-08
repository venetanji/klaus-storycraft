"""Check the actual builder's wave functions without importing Blender."""
import ast
import math
from pathlib import Path

source = ast.parse(Path(__file__).with_name("cog_guide.py").read_text())
constants = {"LENGTH", "BEAM", "WAVE_AMPLITUDE", "WAVE_LENGTH", "WAVE_SPEED", "BOAT_SPEED"}
nodes = [node for node in source.body if
         (isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id in constants for t in node.targets))
         or (isinstance(node, ast.FunctionDef) and node.name in {"water", "pose"})]
namespace = {"math": math}
exec(compile(ast.Module(body=nodes, type_ignores=[]), "cog-wave-functions", "exec"), namespace)
water, pose = namespace["water"], namespace["pose"]
length, beam = namespace["LENGTH"], namespace["BEAM"]
speed, wave_speed = namespace["BOAT_SPEED"], namespace["WAVE_SPEED"]
assert wave_speed > speed
stern_crest = 0.0
bow_crest = length / (wave_speed - speed)
assert stern_crest < bow_crest

# Opposite transverse phases cancel the small cross-wave component.
def primary_height(x, t):
    return (water(x, 0, t) + water(x, math.pi / .16, t)) / 2

for t, endpoint in [(stern_crest, -length / 2), (bow_crest, length / 2)]:
    assert math.isclose(primary_height(speed * t + endpoint, t), namespace["WAVE_AMPLITUDE"], abs_tol=1e-10)
for t in (0, 1, 2, 3, 4, 5, 6, 7):
    x = speed * t
    stern, bow = water(x - length / 2, 0, t), water(x + length / 2, 0, t)
    port, starboard = water(x, -beam / 2, t), water(x, beam / 2, t)
    heave, pitch, roll = pose(x, t)
    assert math.isclose(heave, (stern + bow) / 2, abs_tol=1e-10)
    assert (stern - bow) * pitch >= 0
    assert (starboard - port) * roll >= 0
print("PASS: actual guide functions follow crest order, water height and hull pitch/roll signs.")
