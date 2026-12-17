import json
from pathlib import Path

WORDS_PATH = Path(__file__).parent / "words.json"
OUT_PATH = Path(__file__).parent / "story.json"

words_data = json.loads(WORDS_PATH.read_text(encoding="utf-8"))
words = words_data["words"]

def wf(idx: int) -> int:
    return round(words[idx]["t"] * 30)

TWO_SIDED_HOUSES = {"houses": {"sides": ["left", "right"], "rightX": 20, "rightZ0": -2}}

SCENES = {
    "aerial": {
        "set": "aerialKingdoms",
        "look": "DAY_SUN",
        "lookOverrides": {
            "fog": {"color": "#b9d0ea", "density": 0.0006},
        },
        "shadow": {"focus": [0, 0, -20], "extent": 80},
    },
    "street_day": {
        "set": "waterStreet",
        "setParams": TWO_SIDED_HOUSES,
        "look": "DAY_SUN",
        "lookOverrides": {
            "fog": {"color": "#c6daf0", "density": 0.0035},
        },
        "shadow": {"focus": [0, 2, -6], "extent": 32},
    },
    "plaza_day": {
        "set": "tabletPlaza",
        "look": "DAY_COOL",
        "lookOverrides": {
            "fog": {"color": "#c4d7ed", "density": 0.0035},
        },
        "shadow": {"focus": [0, 2, -4], "extent": 28},
    },
    "kitchen_day": {
        "set": "kitchen",
        "setParams": {"chairs": []},
        "look": "INTERIOR_NEUTRAL",
        "lookOverrides": {
            "fog": {"color": "#d5dce6", "density": 0.002},
        },
        "shadow": {"focus": [0, 2, -2], "extent": 18},
    },
    "street_dusk": {
        "set": "waterStreet",
        "setParams": TWO_SIDED_HOUSES,
        "look": "DUSK_MAGENTA",
        "lookOverrides": {
            "fog": {"color": "#8f84a8", "density": 0.0038},
        },
        "shadow": {"focus": [0, 2, -6], "extent": 32},
    },
    "night_storm": {
        "set": "nightField",
        "look": "NIGHT_EMBER",
        "lookOverrides": {
            "lights": {
                "key": {"color": "#ffd8c0", "intensity": 3.4, "from": [-0.35, 0.6, 0.8], "shadow": True},
                "hemi": {"sky": "#54658c", "ground": "#222638", "intensity": 0.9},
            },
            "fog": {"color": "#262d42", "density": 0.004},
        },
        "shadow": {"focus": [0, 2, -4], "extent": 34},
    },
    "street_night": {
        "set": "fireStreet",
        "setParams": TWO_SIDED_HOUSES,
        "look": "NIGHT_EMBER",
        "lookOverrides": {
            "lights": {
                "key": {"color": "#ffd8c0", "intensity": 3.5, "from": [-0.35, 0.6, 0.8], "shadow": True},
                "hemi": {"sky": "#4d5d82", "ground": "#202330", "intensity": 0.9},
            },
            "fog": {"color": "#242b3d", "density": 0.0035},
        },
        "shadow": {"focus": [0, 2, -6], "extent": 32},
    },
    "coda_late": {
        "set": "waterStreet",
        "setParams": TWO_SIDED_HOUSES,
        "look": "PEACH_HIGHKEY",
        "lookOverrides": {
            "fog": {"color": "#f0d4ae", "density": 0.003},
        },
        "shadow": {"focus": [0, 2, -6], "extent": 30},
    },
}

def A(char, x, z, yaw=0, f0="neutralTalk", f1=None, f1_w=None, clips=None, talk=None, look=None, to=None):
    faces = [{"f": 0, "v": f0}]
    if f1 and f1_w is not None:
        faces.append({"word": f1_w, "v": f1})
    actor = {"character": char, "pos": [x, z], "yaw": yaw, "faces": faces}
    if clips:
        actor["clips"] = clips
    if talk is not None:
        actor["talk"] = talk
    if look is not None:
        actor["look"] = look
    if to is not None:
        actor["to"] = to
    return actor

def med_cam(cx, cz, tx, tz, push=0.18, whip=False, shake=None, fov=57):
    dx, dz = tx - cx, tz - cz
    ex, ez = cx + dx * push, cz + dz * push
    keys = []
    if whip:
        keys.append({"f": -4, "pos": [cx - 8, 4.4, cz + 2], "target": [tx - 6, 3.8, tz]})
        keys.append({"f": 4, "pos": [cx, 4.3, cz], "target": [tx, 3.9, tz], "ease": "easeOutCubic"})
    else:
        keys.append({"u": 0, "pos": [cx, 4.3, cz], "target": [tx, 3.9, tz]})
    keys.append({"u": 1, "pos": [ex, 4.3, ez], "target": [tx, 3.9, tz], "ease": "linear"})
    cam = {"fov": fov, "keys": keys}
    if shake:
        cam["shake"] = shake
    return cam

def close_cam(ax, az, dist=8.2, yaw_off=1.2, push=0.06, fov=50):
    cx0, cz0 = ax + yaw_off, az + dist
    cx1, cz1 = ax + yaw_off * (1 - push), az + dist * (1 - push)
    return {
        "fov": fov,
        "keys": [
            {"u": 0, "pos": [cx0, 4.7, cz0], "target": [ax, 4.65, az]},
            {"u": 1, "pos": [cx1, 4.7, cz1], "target": [ax, 4.65, az], "ease": "linear"},
        ],
    }

def wide_cam(p0, t0, p1, t1, fov=57, shake=None):
    cam = {
        "fov": fov,
        "keys": [
            {"u": 0, "pos": p0, "target": t0},
            {"u": 1, "pos": p1, "target": t1, "ease": "linear"},
        ],
    }
    if shake:
        cam["shake"] = shake
    return cam

shots = [
    # 1. Premise: In this world, rain falls upward into the sky. (0..8)
    {
        "id": "01_aerial_world",
        "cue": 0,
        "scene": "aerial",
        "actors": [],
        "vfx": [
            {"type": "rain", "count": 260, "box": [120, 40, 120], "centre": [0, 18, -20], "speed": -18},
            {"type": "steam", "count": 25, "box": [80, 12, 80], "centre": [0, 26, -20], "size": 1.1},
        ],
        "camera": wide_cam([0, 42, 46], [0, 4, -18], [4, 34, 36], [0, 4, -18]),
        "sfx": [
            {"type": "rain_light", "at": 0, "dur": "shot", "gain": -6},
            {"type": "riser", "word": 6, "lead": 1.84, "gain": -3},
        ],
    },
    # 2. How it works: You see, every drop lifts whatever it touches. (9..16)
    {
        "id": "02_street_drop",
        "cue": 9,
        "scene": "street_day",
        "sound": "whoosh",
        "actors": [
            A("toby", -1.5, -4, 15, "neutralTalk", "smug", 13, [{"clip": "pointUp", "word": 11}], talk=[9, 16]),
        ],
        "crowds": [
            {"palette": "water", "count": 24, "area": [-9, -35, 9, -12], "facing": 0, "mood": "calm", "walk": 0.4, "bothWays": True, "seed": 2},
        ],
        "vfx": [
            {"type": "rain", "count": 140, "box": [30, 20, 30], "centre": [0, 10, -8], "speed": -16},
        ],
        "camera": med_cam(1.2, 7.5, -1.2, -4, push=0.2, whip=True),
        "sfx": [
            {"type": "whoosh_air", "at": 0, "gain": -2},
            {"type": "rain_light", "at": 0, "dur": "shot", "gain": -7},
            {"type": "drip", "word": 12, "gain": 0},
        ],
    },
    # 3. Farmers tie cows to trees. (17..21)
    {
        "id": "03_farmer_ties",
        "cue": 17,
        "scene": "street_day",
        "actors": [
            A("farmer", -2.2, -5, 25, "worried", "angryFrown", 19, [{"clip": "reachForward", "word": 18}], look=[-0.03, -0.02]),
            A("toby", 2.0, -5.5, -20, "deadpan", "neutralTalk", 20, [{"clip": "shrugOut", "word": 19}], talk=[17, 21]),
        ],
        "crowds": [
            {"palette": "water", "count": 18, "area": [-8, -32, 8, -14], "facing": 0, "mood": "calm", "walk": 0.35, "seed": 5},
        ],
        "vfx": [{"type": "rain", "count": 110, "box": [24, 16, 24], "centre": [0, 8, -6], "speed": -15}],
        "camera": med_cam(0, 7.8, 0, -5.2, push=0.18),
        "sfx": [
            {"type": "pop_soft_in", "at": 0, "gain": -2},
            {"type": "rain_light", "at": 0, "dur": "shot", "gain": -7},
        ],
    },
    # 4. Kids wear lead boots to school. (22..27)
    {
        "id": "04_kids_boots",
        "cue": 22,
        "scene": "plaza_day",
        "actors": [
            A("cole", -3.0, -4, 40, "happyArcs", "smug", 25, [{"clip": "walk", "at": -100}], to=[2.5, -4]),
        ],
        "crowds": [
            {"palette": "water", "count": 20, "area": [-12, -18, 12, -9], "facing": 0, "mood": "calm", "walk": 0.5, "bothWays": True, "seed": 8},
        ],
        "vfx": [{"type": "rain", "count": 90, "box": [24, 16, 24], "centre": [0, 8, -6], "speed": -14}],
        "camera": wide_cam([-1.5, 4.1, 7.5], [-2.5, 3.6, -4], [2.5, 4.1, 6.8], [2.0, 3.6, -4]),
        "sfx": [
            {"type": "pop_b", "at": 0, "gain": -2},
            {"type": "rain_light", "at": 0, "dur": "shot", "gain": -8},
        ],
    },
    # 5. Rule: And there's only one rule. Never step outside when puddles hum. (28..38)
    {
        "id": "05_one_rule",
        "cue": 28,
        "scene": "plaza_day",
        "sound": "hit",
        "actors": [
            A("mayor", -1.2, -3.5, 10, "angryTalk", "angryFrown", 33, [{"clip": "pointUp", "word": 31}, {"clip": "handUpQuick", "word": 34}], talk=[28, 38], look=[0, 0]),
        ],
        "crowds": [
            {"palette": "water", "count": 16, "area": [-10, -16, 10, -9], "facing": 0, "mood": "worried", "seed": 11},
        ],
        "camera": med_cam(1.0, 6.5, -1.2, -3.5, push=0.22),
        "sfx": [
            {"type": "transition", "at": 0, "gain": -2},
            {"type": "click", "word": 33, "gain": 0},
        ],
    },
    # 6. Odd detail: But here's the weird part. Nobody checks why clouds stay grey all year. (39..51)
    {
        "id": "06_weird_part",
        "cue": 39,
        "scene": "street_day",
        "actors": [
            A("toby", 0, -4, 5, "smug", "worried", 46, [{"clip": "shrugOut", "word": 42}], talk=[39, 51], look=[0, -0.05]),
        ],
        "vfx": [
            {"type": "steam", "count": 30, "box": [24, 6, 18], "centre": [0, 14, -8], "size": 1.2},
            {"type": "rain", "count": 100, "box": [24, 16, 20], "centre": [0, 8, -6], "speed": -14},
        ],
        "camera": close_cam(0, -4, dist=8.2, yaw_off=1.0, push=0.07),
        "sfx": [
            {"type": "pop_c", "at": 0, "gain": -2},
            {"type": "rain_light", "at": 0, "dur": "shot", "gain": -7},
            {"type": "drip", "word": 47, "gain": -1},
        ],
    },
    # 7. Narrator: My name is Toby, and I collect scrap iron. (52..60)
    {
        "id": "07_toby_intro",
        "cue": 52,
        "scene": "kitchen_day",
        "actors": [
            A("toby", -1.2, -3.0, 15, "neutralTalk", "bigHappy", 57, [{"clip": "wave", "word": 55}], talk=[52, 60]),
        ],
        "camera": med_cam(0.8, 5.2, -1.0, -3.0, push=0.15, fov=48),
        "sfx": [
            {"type": "transition", "at": 0, "gain": -2},
            {"type": "pop_soft", "word": 55, "gain": -1},
        ],
    },
    # 8. My pockets hold rusty bolts and heavy chains. (61..68)
    {
        "id": "08_pockets_iron",
        "cue": 61,
        "scene": "kitchen_day",
        "actors": [
            A("toby", 0.5, -3.0, -10, "smug", "deadpan", 66, [{"clip": "presentPlate", "word": 63}], talk=[61, 68], look=[-0.02, 0.02]),
        ],
        "camera": close_cam(0.5, -3.0, dist=7.6, yaw_off=-0.8, push=0.06, fov=48),
        "sfx": [
            {"type": "click", "word": 64, "gain": 0},
            {"type": "bell_pop", "word": 67, "gain": -2},
        ],
    },
    # 9. Cost: Our fastest runner, Cole, calls me Anchor. Now everyone calls me Anchor. (69..80)
    {
        "id": "09_cole_mocks",
        "cue": 69,
        "scene": "street_day",
        "sound": "whoosh",
        "actors": [
            A("cole", -2.2, -4.5, 35, "laugh", "smug", 75, [{"clip": "handUpQuick", "word": 72}], talk=[73, 75], look=[0.04, 0]),
            A("toby", 1.8, -4.5, -35, "deadpan", "blank", 77, [{"clip": "rest", "at": 0}], look=[-0.04, 0]),
        ],
        "crowds": [
            {"palette": "water", "count": 26, "area": [-10, -28, 10, -10], "facing": 0, "mood": "happyArcs", "walk": 0.3, "seed": 14},
        ],
        "camera": med_cam(0.2, 7.2, -0.2, -4.5, push=0.2, whip=True),
        "sfx": [
            {"type": "whoosh_quick", "at": 0, "gain": -2},
            {"type": "pop_b", "word": 75, "gain": -1},
        ],
    },
    # 10. Keepsake: Grandpa always says one thing. "Nothing floats if you lock it down." (81..92)
    {
        "id": "10_grandpa_rule",
        "cue": 81,
        "scene": "kitchen_day",
        "actors": [
            A("grandpa", -1.4, -3.2, 20, "dotSmile", "neutralTalk", 86, [{"clip": "pointUp", "word": 86}], talk=[86, 92], look=[0.03, 0]),
            A("toby", 1.6, -3.0, -25, "neutralTalk", "worried", 89, [{"clip": "rest", "at": 0}], look=[-0.04, 0]),
        ],
        "camera": med_cam(0.2, 6.2, 0.0, -3.1, push=0.14, fov=48),
        "sfx": [
            {"type": "transition", "at": 0, "gain": -2},
            {"type": "clock_tick", "word": 83, "dur": 2.8, "gain": -4},
        ],
    },
    # 11. The Turn: Then one Tuesday, the street began to hum. (93..100)
    {
        "id": "11_street_hums",
        "cue": 93,
        "scene": "street_dusk",
        "sound": "hit",
        "actors": [
            A("toby", 0, -4.5, 0, "worried", "hollowShock", 97, [{"clip": "armsUp", "word": 98}], talk=[93, 100], look=[0, 0.04]),
        ],
        "crowds": [
            {"palette": "water", "count": 28, "area": [-10, -30, 10, -10], "facing": 0, "mood": "worried", "walk": 0.4, "seed": 19},
        ],
        "vfx": [
            {"type": "rain", "count": 160, "box": [26, 20, 26], "centre": [0, 8, -8], "speed": -22},
        ],
        "camera": med_cam(0, 8.0, 0, -4.5, push=0.22, shake=[{"f0": 15, "f1": 65, "ampDeg": [0.06, 0.35], "mode": "alt", "bursts": 2}]),
        "sfx": [
            {"type": "riser_fear", "word": 93, "lead": 1.0, "gain": -2},
            {"type": "rain_light", "at": 0, "dur": "shot", "gain": -4},
        ],
    },
    # 12. Silver drops shot upward like needles. (101..106)
    {
        "id": "12_silver_drops",
        "cue": 101,
        "scene": "night_storm",
        "actors": [
            A("toby", -1.5, -4, 15, "hollowShock", "scream", 104, [{"clip": "armsUp", "at": 0}], look=[0, -0.05]),
        ],
        "crowds": [
            {"palette": "water", "count": 32, "area": [-14, -26, 14, -10], "facing": 0, "mood": "panic", "walk": 0.6, "run": True, "seed": 22},
        ],
        "vfx": [
            {"type": "rain", "count": 360, "box": [32, 26, 32], "centre": [0, 10, -8], "speed": -34},
            {"type": "steam", "count": 20, "box": [26, 8, 20], "centre": [0, 14, -10], "size": 1.1},
        ],
        "camera": wide_cam([2, 3.6, 8.5], [-1, 4.4, -4], [0, 4.2, 6.2], [-1, 4.8, -4], shake=[{"f0": 0, "f1": 55, "ampDeg": [0.1, 0.45], "mode": "random"}]),
        "sfx": [
            {"type": "rain_heavy", "at": 0, "dur": "shot", "gain": -2},
            {"type": "crowd_panic", "at": 0, "dur": "shot", "gain": -5},
            {"type": "thunder", "at": 5, "gain": -3},
        ],
    },
    # 13. Failure 1: Cole sprinted for shelter, then lifted off his feet. (107..115)
    {
        "id": "13_cole_lifts",
        "cue": 107,
        "scene": "street_night",
        "sound": "whoosh",
        "actors": [
            A("cole", -3.5, -5, 70, "worried", "scream", 112, [{"clip": "runLeaning", "at": -100}, {"clip": "armsUp", "word": 112}], to=[2.5, -5]),
        ],
        "crowds": [
            {"palette": "water", "count": 24, "area": [-10, -30, 10, -12], "facing": 0, "mood": "panic", "walk": 0.5, "seed": 25},
        ],
        "vfx": [
            {"type": "rain", "count": 280, "box": [30, 24, 30], "centre": [0, 10, -8], "speed": -30},
        ],
        "camera": wide_cam([-3.5, 4.3, 7.5], [-3.5, 4.0, -5], [2.5, 4.3, 7.2], [2.5, 4.5, -5]),
        "sfx": [
            {"type": "whoosh_air", "word": 112, "gain": 0},
            {"type": "rain_heavy", "at": 0, "dur": "shot", "gain": -3},
        ],
    },
    # 14. Failure 2: The mayor threw ropes. They floated away. (116..122)
    {
        "id": "14_mayor_ropes",
        "cue": 116,
        "scene": "street_night",
        "actors": [
            A("mayor", -1.0, -4.5, 10, "angryTalk", "hollowShock", 120, [{"clip": "castForward", "word": 118}], look=[0, -0.05]),
        ],
        "crowds": [
            {"palette": "water", "count": 22, "area": [-10, -28, 10, -11], "facing": 0, "mood": "panic", "seed": 28},
        ],
        "vfx": [
            {"type": "rain", "count": 260, "box": [26, 22, 26], "centre": [0, 9, -7], "speed": -28},
        ],
        "camera": med_cam(1.0, 7.0, -1.0, -4.5, push=0.22),
        "sfx": [
            {"type": "whoosh_short", "word": 118, "gain": 0},
            {"type": "rain_heavy", "at": 0, "dur": "shot", "gain": -3},
        ],
    },
    # 15. Failure 3: Two guards grabbed a lamp post. It snapped in half. (123..132)
    {
        "id": "15_guards_snap",
        "cue": 123,
        "scene": "night_storm",
        "sound": "hit",
        "actors": [
            A("guard", -1.8, -4.5, 25, "grittedAngry", "scream", 130, [{"clip": "castUpBoth", "word": 125}], look=[0, -0.03]),
            A("farmer", 1.8, -4.5, -25, "worried", "hollowShock", 130, [{"clip": "reachForward", "word": 125}], look=[0, -0.03]),
        ],
        "crowds": [
            {"palette": "water", "count": 26, "area": [-12, -26, 12, -10], "facing": 0, "mood": "panic", "seed": 31},
        ],
        "vfx": [
            {"type": "rain", "count": 300, "box": [30, 24, 30], "centre": [0, 10, -8], "speed": -32},
        ],
        "camera": med_cam(0, 7.6, 0, -4.5, push=0.2, shake=[{"f0": 40, "f1": 65, "ampDeg": [0.15, 0.5], "decay": 0.74}]),
        "sfx": [
            {"type": "rain_heavy", "at": 0, "dur": "shot", "gain": -3},
            {"type": "thunder", "word": 130, "gain": -1},
        ],
    },
    # 16. Reframe: Wait. Those grey clouds weren't water. They were lost things, pulled too high to drop. (133..147)
    {
        "id": "16_reframe",
        "cue": 133,
        "scene": "night_storm",
        "actors": [
            A("toby", 0, -4, 0, "blank", "smug", 139, [{"clip": "pointUp", "word": 139}], talk=[133, 147], look=[0, -0.05]),
        ],
        "vfx": [
            {"type": "rain", "count": 240, "box": [26, 22, 26], "centre": [0, 10, -8], "speed": -26},
            {"type": "steam", "count": 24, "box": [24, 6, 18], "centre": [0, 14, -8], "size": 1.1},
        ],
        "camera": close_cam(0, -4, dist=8.2, yaw_off=0.8, push=0.07),
        "sfx": [
            {"type": "riser_burst", "word": 139, "lead": 2.31, "gain": -2},
            {"type": "rain_heavy", "at": 0, "dur": "shot", "gain": -5},
        ],
    },
    # 17. The Act 1: I clipped my heavy chain to Cole's belt and slammed my padlock onto the grate. Clank! (148..163)
    {
        "id": "17_chain_clank",
        "cue": 148,
        "scene": "street_night",
        "sound": "whoosh",
        "actors": [
            A("toby", -1.6, -4.5, 30, "grittedAngry", "angryTalk", 157, [{"clip": "castForward", "word": 157}], talk=[148, 162], look=[0.04, 0]),
            A("cole", 1.8, -4.5, -30, "scream", "hollowShock", 158, [{"clip": "armsUp", "at": 0}], look=[-0.04, 0]),
        ],
        "vfx": [
            {"type": "rain", "count": 320, "box": [28, 24, 28], "centre": [0, 10, -8], "speed": -30},
        ],
        "camera": med_cam(0.2, 7.2, 0.0, -4.5, push=0.22, whip=True, shake=[{"f0": 115, "f1": 140, "ampDeg": [0.18, 0.55], "decay": 0.73}]),
        "sfx": [
            {"type": "whoosh_air", "at": 0, "gain": -1},
            {"type": "rain_heavy", "at": 0, "dur": "shot", "gain": -3},
            {"type": "click", "word": 149, "gain": 1},
            {"type": "bell_pop", "word": 163, "gain": 1},
        ],
    },
    # 18. The Act 2: Up, up, up the wind pulled us. I held tight. (164..173)
    {
        "id": "18_up_up_up",
        "cue": 164,
        "scene": "night_storm",
        "actors": [
            A("toby", -1.2, -4, 15, "grittedAngry", "nervous", 171, [{"clip": "castUpBoth", "at": 0}], talk=[164, 173], look=[0, -0.05]),
            A("cole", 1.6, -4, -15, "scream", "worried", 171, [{"clip": "armsUp", "at": 0}], look=[0, -0.05]),
        ],
        "vfx": [
            {"type": "rain", "count": 360, "box": [30, 26, 30], "centre": [0, 10, -8], "speed": -36},
        ],
        "camera": med_cam(0, 7.4, 0.2, -4.0, push=0.22, shake=[{"f0": 0, "f1": 80, "ampDeg": [0.12, 0.45], "mode": "alt", "bursts": 3}]),
        "sfx": [
            {"type": "rain_heavy", "at": 0, "dur": "shot", "gain": -2},
            {"type": "riser", "word": 171, "lead": 1.84, "gain": -3},
        ],
    },
    # 19. Resolution: Slowly, the humming stopped, and Cole dropped onto the cobbles. The whole town stood staring. (174..188)
    {
        "id": "19_town_staring",
        "cue": 174,
        "scene": "street_dusk",
        "actors": [
            A("toby", -1.5, -4.5, 20, "blank", "dotSmile", 184, [{"clip": "rest", "at": 0}], talk=[174, 188], look=[0.04, 0]),
            A("cole", 1.5, -4.5, -20, "blank", "happyArcs", 184, [{"clip": "shrugOut", "word": 179}], look=[-0.04, 0]),
        ],
        "crowds": [
            {"palette": "water", "count": 34, "area": [-11, -30, 11, -10], "facing": 0, "mood": "stunned", "seed": 37},
        ],
        "camera": wide_cam([0, 4.4, 8.8], [0, 3.8, -5], [0, 4.2, 6.8], [0, 3.8, -5]),
        "sfx": [
            {"type": "transition", "at": 0, "gain": -2},
            {"type": "pop_soft_in", "word": 179, "gain": 0},
            {"type": "crowd_cheer", "word": 184, "dur": 4.5, "gain": -5},
        ],
    },
    # 20. Coda: Now nobody laughs at my pockets. And Cole still asks me to hold his lunchbox. (189..203)
    {
        "id": "20_coda",
        "cue": 189,
        "scene": "coda_late",
        "sound": "whoosh",
        "actors": [
            A("toby", -1.4, -4.2, 20, "smug", "bigHappy", 198, [{"clip": "presentPlate", "word": 198}], talk=[189, 203], look=[0.03, 0]),
            A("cole", 1.6, -4.2, -25, "happyArcs", "laugh", 199, [{"clip": "wave", "word": 196}], look=[-0.04, 0]),
        ],
        "crowds": [
            {"palette": "water", "count": 24, "area": [-10, -28, 10, -11], "facing": 0, "mood": "happyArcs", "walk": 0.35, "bothWays": True, "seed": 41},
        ],
        "camera": med_cam(0, 7.2, 0.1, -4.2, push=0.18, whip=True),
        "sfx": [
            {"type": "whoosh_quick", "at": 0, "gain": -2},
            {"type": "pop_c", "word": 198, "gain": -1},
            {"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -7},
        ],
    },
]

for s in shots:
    sc = SCENES[s.pop("scene")]
    for k, v in sc.items():
        s.setdefault(k, v)

story = {
    "audio": "audio/rain-upward.wav",
    "names": ["Toby", "Cole", "Anchor", "Grandpa", "Tuesday"],
    "sfx": ["Clank"],
    "endHoldFrames": 32,
    "shots": shots,
}

OUT_PATH.write_text(json.dumps(story, indent=2), encoding="utf-8")
print(f"Wrote {OUT_PATH} with {len(shots)} shots.")
