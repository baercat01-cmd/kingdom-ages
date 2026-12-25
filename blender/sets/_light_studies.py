"""Light studies of the new Ep 1 and Ep 2 sets: flat colours, real sun / moon / lamp / fire light, hero cameras only.
Light modes: day, overcast, predawn, moon, lamp, dusk, fires (night: a point light at every visible *flame object);
day@AZ/EL or moon@AZ/EL re-aims the sun for that shot (sets with several stations or times of day);
a trailing +fires adds the fire lights to any mode (a hearth by day); +haze makes the light hazy (pale bright sky, softer sun); depth haze is left to the AI pass.

Run on a built set:
  blender -b blender/sets/<set>.blend --python blender/sets/_light_studies.py -- [cycles_cpu|eevee] [--dry]
cycles_cpu (default): Cycles on the CPU, 6 threads, 32 samples, denoised. Never touches the GPU.
eevee: only if the GPU is idle (nvidia-smi: under 15 % busy and 3 GB free); otherwise it refuses.
--dry: set everything up and check cameras and collections, render nothing.
Writes blender/previews/light/<set>_<camera>.jpg (Eevee: previews/light_eevee/). The .blend is not saved.
"""
import bpy, math, os, subprocess, sys
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ENGINE = "eevee" if "eevee" in args else "cycles_cpu"
DRY = "--dry" in args
stem = os.path.splitext(os.path.basename(bpy.data.filepath))[0]
here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(here, "..", "previews", "light_eevee" if ENGINE == "eevee" else "light")

# stem: (collections this script toggles, [(camera, collections to show, light mode, frame)])
SPECS = {
    "farmer_village_well": (["STONE_closed", "STONE_open", "O1_cold_open", "O2_barley", "O3_night_walk"], [
        ("V1_gate_whole_slope", ["STONE_closed", "O1_cold_open"], "predawn", 1),
        ("V2_past_fig", ["STONE_closed", "O1_cold_open"], "predawn", 1),
        ("V3_at_stones_low", ["STONE_closed", "O1_cold_open"], "day", 1),
        ("V4_open_hand", ["STONE_closed", "O1_cold_open"], "day", 1),
        ("V7_from_farmers_roof", ["STONE_closed", "O1_cold_open"], "day", 1),
        ("V9_O1b_barley_jar", ["STONE_closed", "O1_cold_open"], "day", 1),
        ("V10_O1b_courtyard", ["STONE_closed", "O1_cold_open"], "day", 1),
        ("V5_wide_from_valley", ["STONE_closed", "O1_cold_open"], "day", 1),
        ("V6_look_up_to_landowner", ["STONE_open", "O2_barley"], "day", 1),
        ("V8_night_walk", ["STONE_closed", "O3_night_walk"], "moon", 1)]),
    "aphek_israelite_camp": (["PLAIN_ark_taken", "PLAIN_battle_049"], [
        ("A1_043_wounded_up_slope", [], "day", 1),
        ("A3_045_ark_in", [], "day", 1),
        ("A3_045_ark_in", [], "day", 360),
        ("A4_046_priests_from_behind", [], "day", 400),
        ("A7_049_battle_from_spur", ["PLAIN_battle_049"], "day", 1),
        ("A9_051_foreign_hands_on_poles", ["PLAIN_ark_taken"], "day", 1)]),
    "shiloh_by_the_gate": (["S_runner_arrives", "S_runner_at_eli"], [
        ("S1_052_eli_from_behind", ["S_runner_arrives"], "day", 1),
        ("S3_054_eli_face", ["S_runner_at_eli"], "day", 1)]),
    "mizpah_and_the_stone": (["MIZPAH_1056", "STONE_1056_new", "STONE_1038_day2", "DAY2_163_walk"], [
        ("M3_079_toward_samuel_and_line", ["MIZPAH_1056"], "overcast", 1),
        ("M4_080_crying_out", ["MIZPAH_1056"], "overcast", 1),
        ("M8_084_raising", ["STONE_1056_new"], "overcast", 1),
        ("D1_163_ridge_road_first_light", ["DAY2_163_walk"], "predawn", 1),
        ("D1_163_ridge_road_first_light", ["DAY2_163_walk"], "predawn", 96),
        ("M9_085_D2_164_hand_on_stone", ["STONE_1038_day2"], "predawn", 1),
        ("D2_165_samuel_face", ["STONE_1038_day2"], "predawn", 1)]),
    "ashdod_dagon_temple": (["SET_roof", "MORNING1_fallen", "MORNING2_stump", "DAGON_standing"], [
        ("T1_doors_open_behind_servants", ["SET_roof", "MORNING1_fallen"], "day", 1),
        ("T2_push_in_from_doorway", ["SET_roof", "MORNING1_fallen"], "day", 1),
        ("T4_head_and_palms_on_threshold", ["SET_roof", "MORNING2_stump"], "day", 1),
        ("T5_060_wide_push_from_doorway", ["SET_roof", "MORNING1_fallen"], "day", 1),
        ("T6_061_doors_again_second_morning", ["SET_roof", "MORNING2_stump"], "day", 1),
        ("T7_063_head_ecu", ["SET_roof", "MORNING2_stump"], "day", 1)]),
    "shiloh_sanctuary_night": (["SET_curtains_above"], [
        ("SH1_145_flame_ecu", ["SET_curtains_above"], "lamp", 1),
        ("SH2_146_boy_by_the_lamp", ["SET_curtains_above"], "lamp", 1)]),
    "royal_kitchen_illustration": (["SET_roof"], [
        ("K1_177_track_along_trough", ["SET_roof"], "day", 96)]),
    # ---- Ep 2
    "mizpah_assembly_ep02": (["EP02_dayM1_establish", "EP02_night_fires", "EP02_night_baggage", "EP02_assembly",
                              "EP02_found", "EP02_saul_sitting_day", "EP02_saul_standing", "EP02_presented", "EP02_scroll"], [
        ("Z2_200_pull_out", ["EP02_dayM1_establish"], "day@270/25", 1),
        ("Z2_200_pull_out", ["EP02_dayM1_establish"], "day@270/25", 120),
        ("Z3_201_family_fire", ["EP02_night_fires"], "fires", 1),
        ("Z4_202_next_fire_over_jonathan", ["EP02_night_fires"], "fires", 1),
        ("Z10_216_nook_toward_samuels_fire", ["EP02_night_baggage"], "fires", 1),
        ("A1_222_assembly_ews", ["EP02_assembly"], "day", 1),
        ("A2_223_samuel_from_the_crowd", ["EP02_assembly"], "day", 1),
        ("A10_240_the_gap", ["EP02_assembly"], "day", 1),
        ("A15_251_stands_tilt", ["EP02_found", "EP02_saul_standing"], "day", 48),
        ("A18_256_over_them_to_the_crowd", ["EP02_presented", "EP02_assembly"], "day", 1),
        ("A19_259_reed_on_scroll", ["EP02_scroll"], "day@180/75", 1)]),
    "gibeah_hill_of_god": (["EP02_post", "EP02_street_band", "EP02_turn", "EP02_high_place_sitting", "EP02_lane_uncle",
                            "EP02_roof_night"], [
        ("P1_139_town_above_terraces", ["EP02_post"], "day", 1),
        ("P2_140_spear_across", ["EP02_post"], "day", 1),
        ("Q2_145_band_down_the_path", ["EP02_street_band"], "day", 1),
        ("Q4_147_locked_off_cu", ["EP02_street_band"], "day", 1),
        ("H1_155_over_saul_to_the_roofs", ["EP02_high_place_sitting"], "day@270/27", 1),
        ("H2_156_sitting_locked_off", ["EP02_high_place_sitting"], "day@270/27", 1),
        ("L1_157_into_the_lane", ["EP02_lane_uncle"], "day@270/27", 1),
        ("R1_183_roof_match_r7b", ["EP02_roof_night"], "lamp", 1),
        ("R6_192_hands_and_lamp", ["EP02_roof_night"], "lamp", 1)]),
    "ramah_high_place_and_path": (["EP02_hall_morning", "EP02_hall_wash", "EP02_altar_blessing", "EP02_hall_meal",
                                   "EP02_fold_dayC", "EP02_anointing_dawn", "EP02_fork_dayD"], [
        ("A1_001_two_on_the_path_ws", ["EP02_anointing_dawn"], "day@72/4", 1),
        ("A3_004_oil_ecu", ["EP02_anointing_dawn"], "day@72/4", 1),
        ("A5_008_servant_down_the_path_135", ["EP02_anointing_dawn"], "day@72/4", 1),
        ("F1_032_boy_starts_up_ws", ["EP02_fold_dayC"], "day@105/45", 1),
        ("H1_035_high_place_ws", ["EP02_hall_morning"], "day", 1),
        ("H7_060_altar_from_the_hall_door", ["EP02_altar_blessing"], "day@230/62", 1),
        ("H8_061_down_the_hall_to_the_head", ["EP02_hall_meal"], "day@230/62+fires", 1),
        ("H11_067_portion_ecu", ["EP02_hall_meal"], "day@230/62+fires", 1),
        ("K1_097_fork_ms", ["EP02_fork_dayD"], "day@80/12", 1)]),
    "benjamin_road_stations": (["R_rachel_day", "G_birth", "G_grave", "O_oak_meeting", "W_wall_bread", "M_road_home"], [
        ("R1_100_pillar_ws", ["R_rachel_day"], "day@120/50", 1),
        ("R7_113_saul_turns_cu", ["R_rachel_day"], "day@120/50", 1),
        ("G1_107_roadside_ws", ["G_birth"], "overcast@200/40", 1),
        ("G3_109_the_stone_on_the_grave", ["G_grave"], "overcast@200/40", 1),
        ("O1_118_the_oak_ws", ["O_oak_meeting"], "day@135/62", 1),
        ("O2_119_three_men_on_the_road", ["O_oak_meeting"], "day@135/62", 1),
        ("W1_127_two_on_the_wall", ["W_wall_bread"], "day@180/75", 1),
        ("M1_262_walking_toward_us_follow", ["M_road_home"], "day@285/12", 240),
        ("M5_268_three_at_the_wall", ["M_road_home"], "day@285/12", 999)]),
    "gilead_jabesh_hook": (["V_dusk_line", "J_night_arrival", "J_dawn_army"], [
        ("V1_275_the_line_at_the_firelight", ["V_dusk_line"], "dusk@290/3+fires", 1),
        ("V2_276_nahash_by_the_fire", ["V_dusk_line"], "dusk@290/3+fires", 1),
        ("J1_279_through_the_gate_by_torchlight", ["J_night_arrival"], "fires", 1),
        ("J2_280_jabesh_at_night_ews", ["J_night_arrival"], "fires", 1),
        ("J3_281_from_the_wall_at_dawn", ["J_dawn_army"], "day@75/3", 1)]),
    # ---- Ep 3
    "ep03_new_sets": (["B_bezek_muster", "B_brow_answer", "F_ford_chain", "G_gilgal_farewell", "T_threshing_floor"], [
        ("B2_counting_by_tens", ["B_bezek_muster"], "day@180/70", 1),
        ("B4_brow_answer_toward_gilead", ["B_brow_answer"], "day@75/15", 1),
        ("F1_chain_across_the_ford", ["F_ford_chain"], "moon@250/25", 1),
        ("G1_gilgal_ring_ws", ["G_gilgal_farewell"], "day@250/40", 1),
        ("G2_samuel_from_the_people", ["G_gilgal_farewell"], "overcast@90/30", 1),
        ("T1_threshing_floor_faces", ["T_threshing_floor"], "day@110/50", 1)]),
    # ---- Ep 3 coverage files (Q-308): one frame per scene and station, the widest camera, light from the CSV's light column.
    # Toggles None = every collection a shot here shows. Jabesh by day (E03-24): the Ep 2 night and dusk staging stays hidden.
    "gibeah_hill_of_god_ep03": (None, [
        ("03-002", ["EP03_lane_at_the_gate"], "day@280/10", 1),
        ("03-020", ["EP03_threshold_above_elbow_line"], "dusk@290/3", 1),
        ("03-063", ["EP03_outbound_runners_above_shoulders"], "moon@150/40", 1),
        ("03-069", ["EP03_basin_at_the_gate"], "moon@150/40", 1)]),
    "gilead_jabesh_hook_ep03": (None, [
        ("03-041", ["EP03_gate_path"], "day@95/30", 1),
        ("03-049", ["EP03_rope_station"], "moon@200/35", 1),
        ("03-056", ["EP03_open_river_path"], "moon@200/35", 1),
        ("03-122", ["EP03_watch_at_the_parapet"], "moon@220/45", 1),
        ("03-140", ["EP03_rope_return"], "dusk@285/3", 1),
        ("03-148", ["EP03_sentry_line"], "dusk@285/1", 1),
        ("03-165", ["EP03_wadi_fork"], "predawn", 1),
        ("03-172", ["EP03_tent_mouth", "J_dawn_army"], "predawn+fires", 1),
        ("03-186", ["EP03_bare_eastern_ridge"], "day@180/78", 1),
        ("03-189", ["EP03_relief_at_the_gate"], "day@180/80", 1),
        ("03-194", ["EP03_crowd_below_the_gate"], "day@240/50", 1)]),
    "ep03_new_sets_ep03": (None, [
        ("03-059", ["EP03_westward_crossing"], "day@80/3", 1),
        ("03-080", ["EP03_floor_above_the_kerb"], "day@115/35", 1),
        ("03-090", ["EP03_ridge_road"], "day@150/55", 1),
        ("03-107", ["EP03_muster_slope", "B_bezek_muster"], "day@180/75", 1),
        ("03-114", ["EP03_Samuel_arrival"], "day@255/25", 1),
        ("03-120", ["EP03_north_approach"], "dusk@285/3", 1),
        ("03-137", ["EP03_brow_reverse"], "day@80/5", 1),
        ("03-154", ["EP03_parallel_landings"], "dusk@280/3", 1),
        ("03-163", ["EP03_waterline_downstream", "F_ford_chain"], "moon@260/15", 1),
        ("03-208", ["EP03_offering_ground"], "day@240/40", 1),
        ("03-269", ["EP03_east_rise_and_listeners", "G_gilgal_farewell"], "day@240/40", 1),
        ("03-245", ["EP03_listeners_during_history", "G_gilgal_farewell"], "day@240/40", 1),
        ("03-278", ["EP03_weather_over_the_ring", "G_gilgal_farewell"], "overcast@90/30", 1),
        ("03-283", ["EP03_rain_on_the_assembly", "G_gilgal_farewell"], "overcast@90/30", 1)]),
    # ---- Ep 4-6 sets (Q-408): hero cameras, light from the scripts
    "ep04_michmash_pass": (None, [
        ("G1_geba_post", ["M_geba_garrison"], "predawn", 1),
        ("A1_saul_at_the_rim_to_geba", ["M_saul_camp_michmash", "M_saul_camp_rings"], "day@100/20", 1),
        ("P2_between_the_crags", ["M_climb"], "day@150/40", 1),
        ("P3_up_bozez", ["M_climb", "M_outpost"], "day@150/40", 1),
        ("P1_across_the_gorge_to_michmash", ["M_philistine_camp"], "dusk@285/3", 1),
        ("E1_empty_camp_officer", ["M_saul_camp_empty", "M_saul_camp_rings"], "dusk@285/3", 1),
        ("M1_stone_in_the_dust", ["M_geba_post_taken"], "day@200/55", 1),
        ("T1_watch_under_the_pomegranate", ["M_pomegranate_600", "M_philistine_camp"], "day@110/30", 1),
        ("S1_smithy_farmers_wait", ["S_smithy"], "day@190/65+haze", 1),
        ("S2_smithy_palms_west", ["S_smithy"], "day@190/65+haze", 1),
        ("R1_bethhoron_road_west", ["R_bethhoron_column"], "day@200/50+haze", 1)]),
    "ep05_ep06_sets": (None, [
        ("W1_comb_from_the_path", ["W_pursuit"], "day@255/18", 1),
        ("W2_pursuit_through_the_wood", ["W_pursuit"], "day@255/18", 1),
        ("A1_spoil_in_the_road", ["A_spoil_evening"], "dusk@280/2", 1),
        ("A4_dusk_toward_aijalon", ["A_spoil_evening"], "dusk@280/2+haze", 1),
        ("A2_great_stone_in_firelight", ["A_great_stone_night"], "fires", 1),
        ("A3_altar_beside_the_stone", ["A_great_stone_night"], "fires", 1),
        ("K1_city_from_the_wadi", ["K_ambush_in_wadi"], "day@120/30", 1),
        ("K2_ambush_along_the_wadi", ["K_ambush_in_wadi"], "day@120/30", 1),
        ("C1_monument_on_the_skyline", ["C_carmel_monument"], "day@210/45", 1)]),
}
assert stem in SPECS, f"no light-study spec for {stem}"
toggles, shots = SPECS[stem]
toggles = toggles or sorted({c for _, show, _, _ in shots for c in show})
sc = bpy.context.scene


def gpu_idle(rendering=False):  # once we render, the load is our own: only the memory says whether someone else moved in
    try:
        q = subprocess.run(["nvidia-smi", "--query-gpu=utilization.gpu,memory.used,memory.total",
                            "--format=csv,noheader,nounits"], capture_output=True, text=True, timeout=10).stdout
        util, used, total = (float(v) for v in q.split(",")[:3])
        return (rendering or util < 15) and total - used > 3000, f"GPU {util:.0f} % busy, {total - used:.0f} MB free"
    except Exception as e:  # no nvidia-smi: assume busy, stay on the safe side
        return False, f"GPU state unknown ({e})"


if ENGINE == "eevee":
    ok, why = gpu_idle()
    if not ok:
        print(f"REFUSED: Eevee needs the GPU and it is in use ({why}). Run with cycles_cpu instead.")
        sys.exit(0)
    sc.render.engine = "BLENDER_EEVEE" if "BLENDER_EEVEE" in {e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items} else "BLENDER_EEVEE_NEXT"
    sc.eevee.taa_render_samples = 32
else:
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = 32
    sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 4
    sc.render.threads_mode, sc.render.threads = "FIXED", 6  # leave cores for the other jobs on the laptop
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 960, 540, 100
sc.render.image_settings.file_format, sc.render.image_settings.quality = "JPEG", 85
sc.view_settings.exposure = 0.0

# flat palette colours into the node materials (the sets set only diffuse_color)
GLOW = {"flame": 40.0, "glow": 6.0, "predawn": 2.0}
for m in bpy.data.materials:
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    if not b:
        continue
    b.inputs["Base Color"].default_value = m.diffuse_color
    b.inputs["Roughness"].default_value = 0.9
    key = m.name
    if key in GLOW:
        b.inputs["Emission Color"].default_value = m.diffuse_color
        b.inputs["Emission Strength"].default_value = GLOW[key]

world = sc.world or bpy.data.worlds.new("light_study_world")
sc.world = world
world.use_nodes = True
bg = world.node_tree.nodes.get("Background")

suns = [o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "SUN"]
sun = suns[0] if suns else None
sun_rot = sun.rotation_euler.copy() if sun else None


def aim_sun(az, el):
    a, e = math.radians(az), math.radians(el)
    to_sun = Vector((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)))
    sun.rotation_euler = (-to_sun).to_track_quat("-Z", "Y").to_euler()


lamp_light = None
fire_lights = []


def visible(o):
    return any(not c.hide_render for c in o.users_collection)


def light(mode):
    global lamp_light
    if lamp_light:
        lamp_light.hide_render = True
    for o in fire_lights:
        bpy.data.objects.remove(o)
    fire_lights.clear()
    plus_haze = mode.endswith("+haze")
    mode = mode[:-5] if plus_haze else mode
    mode, plus_fires = (mode[:-6], True) if mode.endswith("+fires") else (mode, False)
    mode, _, ang = mode.partition("@")
    sun.rotation_euler = sun_rot
    sun.data.color = (1.0, 0.96, 0.9)
    if mode == "day":
        sun.data.energy, sky, strength = 4.0, (0.55, 0.65, 0.80), 1.0
    elif mode == "overcast":  # Mizpah: grey, storm coming from the west
        sun.data.energy, sky, strength = 0.6, (0.60, 0.62, 0.65), 1.3
    elif mode == "predawn":   # blue-grey before sunrise, no direct sun
        sun.data.energy, sky, strength = 0.0, (0.30, 0.38, 0.52), 0.5
    elif mode == "moon":      # O3: near-full moon high in the south-west
        aim_sun(225, 50)
        sun.data.energy, sun.data.color, sky, strength = 0.12, (0.75, 0.82, 1.0), (0.02, 0.03, 0.05), 1.0
    elif mode == "lamp":      # Shiloh: one oil flame, deep dark
        sun.data.energy, sky, strength = 0.0, (0.01, 0.012, 0.02), 1.0
        if not lamp_light:
            fl = bpy.data.objects["Lamp_flame"]
            ld = bpy.data.lights.new("Lamp_of_God", "POINT")
            ld.energy, ld.color, ld.shadow_soft_size = 6.0, (1.0, 0.62, 0.30), 0.01
            lamp_light = bpy.data.objects.new("Lamp_of_God", ld)
            sc.collection.objects.link(lamp_light)
            lamp_light.location = fl.matrix_world.translation + Vector((0, 0, .03))
        lamp_light.hide_render = False
    elif mode == "dusk":      # Q-208: the last warm rim low in the west, a dark sky, so the fire keys the faces
        sun.data.energy, sun.data.color, sky, strength = 0.35, (1.0, 0.55, 0.30), (0.03, 0.025, 0.04), 1.0
    elif mode == "fires":     # Ep 2 nights: starlight, and the fires
        sun.data.energy, sky, strength = 0.0, (0.004, 0.006, 0.012), 1.0
    if mode == "fires" or plus_fires:
        for fl in [o for o in bpy.data.objects if "flame" in o.name.lower() and o.type == "MESH" and visible(o)]:
            ld = bpy.data.lights.new("Firelight", "POINT")
            ld.energy, ld.color, ld.shadow_soft_size = 120.0, (1.0, 0.55, 0.25), 0.2
            lo = bpy.data.objects.new("Firelight", ld)
            sc.collection.objects.link(lo)
            lo.location = fl.matrix_world.translation + Vector((0, 0, .1))
            fire_lights.append(lo)
    if ang:
        aim_sun(*(float(v) for v in ang.split("/")))
    if plus_haze:   # Q-408: coastal haze as light only: a pale bright sky, the sun softened (a world volume blacks out km-scale sets)
        sun.data.energy *= .6
        sky, strength = tuple(.5 * c + .5 * .86 for c in sky), strength * 1.4
    bg.inputs["Color"].default_value = (*sky, 1)
    bg.inputs["Strength"].default_value = strength


os.makedirs(out, exist_ok=True)
for cam, show, mode, frame in shots:
    assert cam in bpy.data.objects, f"missing camera {cam}"
    for n in toggles:
        c = bpy.data.collections[n]
        c.hide_render = n not in show
        c.hide_viewport = n not in show
    light(mode)
    sc.frame_set(frame)
    sc.camera = bpy.data.objects[cam]
    repeat = sum(1 for c, *_ in shots if c == cam) > 1
    path = os.path.join(out, f"{stem}_{cam}" + (f"_f{frame:04d}" if repeat else "") + ".jpg")
    if DRY:
        print(f"DRY {stem} {cam}: show {show or 'all'}, light {mode}, frame {frame} -> {path}")
        continue
    if ENGINE == "eevee":
        ok, why = gpu_idle(rendering=True)
        if not ok:
            print(f"STOPPED before {cam}: {why}")
            break
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
    print("light study:", path)
