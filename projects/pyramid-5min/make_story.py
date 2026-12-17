import json
from pathlib import Path

WORDS_PATH = Path(__file__).parent / "words.json"
OUT_PATH = Path(__file__).parent / "story.json"

words_data = json.loads(WORDS_PATH.read_text(encoding="utf-8"))
words = words_data["words"]

TWO_SIDED_HOUSES = {"houses": {"sides": ["left", "right"], "rightX": 20, "rightZ0": -2}}

SCENES = {
    "aerial_egypt": {
        "set": "aerialKingdoms",
        "look": "DAY_SUN",
        "lookOverrides": {"fog": {"color": "#e6d2aa", "density": 0.0005}},
        "shadow": {"focus": [0, 0, -20], "extent": 85},
    },
    "plaza_desert": {
        "set": "tabletPlaza",
        "look": "DAY_SUN",
        "lookOverrides": {"fog": {"color": "#ecdab8", "density": 0.0028}},
        "shadow": {"focus": [0, 2, -4], "extent": 32},
    },
    "courtyard_palace": {
        "set": "fireCourtyard",
        "look": "FIRE_WARM",
        "lookOverrides": {"fog": {"color": "#d8a888", "density": 0.0028}},
        "shadow": {"focus": [0, 2, -6], "extent": 34},
    },
    "science_fair": {
        "set": "kitchen",
        "setParams": {"chairs": []},
        "look": "INTERIOR_NEUTRAL",
        "lookOverrides": {"fog": {"color": "#d5dce6", "density": 0.0018}},
        "shadow": {"focus": [0, 2, -2], "extent": 18},
    },
    "desert_site": {
        "set": "fireStreet",
        "setParams": TWO_SIDED_HOUSES,
        "look": "DAY_SUN",
        "lookOverrides": {"fog": {"color": "#e8d4b0", "density": 0.003}},
        "shadow": {"focus": [0, 2, -6], "extent": 34},
    },
    "dusk_site": {
        "set": "fireCourtyard",
        "look": "DUSK_MAGENTA",
        "lookOverrides": {"fog": {"color": "#a88296", "density": 0.0032}},
        "shadow": {"focus": [0, 2, -6], "extent": 34},
    },
    "night_nile": {
        "set": "nightField",
        "look": "NIGHT_EMBER",
        "lookOverrides": {
            "lights": {
                "key": {"color": "#ffd8c0", "intensity": 3.4, "from": [-0.35, 0.6, 0.8], "shadow": True},
                "hemi": {"sky": "#54658c", "ground": "#222638", "intensity": 0.9},
            },
            "fog": {"color": "#262d42", "density": 0.0035},
        },
        "shadow": {"focus": [0, 2, -4], "extent": 36},
    },
    "sunrise_palace": {
        "set": "fireCourtyard",
        "look": "PEACH_HIGHKEY",
        "lookOverrides": {"fog": {"color": "#f4d6b8", "density": 0.0028}},
        "shadow": {"focus": [0, 2, -6], "extent": 34},
    },
    "cold_wall": {
        "set": "waterCourtyard",
        "look": "DAY_COOL",
        "lookOverrides": {"fog": {"color": "#c8d8ee", "density": 0.004}},
        "shadow": {"focus": [0, 2, -6], "extent": 34},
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

def med_cam(cx, cz, tx, tz, cy=4.3, ty=3.9, push=0.20, whip=False, shake=None, fov=45):
    dx, dz = tx - cx, tz - cz
    ex, ez = cx + dx * push, cz + dz * push
    keys = []
    if whip:
        keys.append({"f": -4, "pos": [cx - 9, cy + 0.2, cz + 2], "target": [tx - 6, ty, tz]})
        keys.append({"f": 4, "pos": [cx, cy, cz], "target": [tx, ty, tz], "ease": "easeOutCubic"})
    else:
        keys.append({"u": 0, "pos": [cx, cy, cz], "target": [tx, ty, tz]})
    keys.append({"u": 1, "pos": [ex, cy, ez], "target": [tx, ty, tz], "ease": "linear"})
    cam = {"fov": fov, "keys": keys}
    if shake:
        cam["shake"] = shake
    return cam

def close_cam(ax, az, dist=6.8, yaw_off=1.0, push=0.07, fov=38):
    cx0, cz0 = ax + yaw_off, az + dist
    cx1, cz1 = ax + yaw_off * (1 - push), az + dist * (1 - push)
    return {
        "fov": fov,
        "keys": [
            {"u": 0, "pos": [cx0, 4.7, cz0], "target": [ax, 4.65, az]},
            {"u": 1, "pos": [cx1, 4.7, cz1], "target": [ax, 4.65, az], "ease": "linear"},
        ],
    }

def wide_cam(p0, t0, p1, t1, fov=46, shake=None):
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

# Define ~64 shots covering 0..760 words (232 s)
shots = [
    {"id": "01_open_aerial", "cue": 0, "scene": "aerial_egypt", "actors": [],
     "camera": wide_cam([0, 42, 46], [0, 4, -18], [5, 32, 34], [0, 4, -18]),
     "sfx": [{"type": "riser", "word": 12, "lead": 1.84, "gain": -3}]},

    {"id": "02_khufu_deadline", "cue": 17, "scene": "courtyard_palace", "sound": "whoosh",
     "actors": [A("khufu", -1.5, -4, 20, "angryTalk", "smug", 24, [{"clip": "pointUp", "word": 22}], talk=[20, 29]),
                A("narrator", 2.0, -4, -25, "nervous", "worried", 25, [{"clip": "shrugOut", "word": 25}], look=[-0.04, 0])],
     "crowds": [{"palette": "fire", "count": 28, "area": [-12, -24, 12, -10], "facing": 0, "mood": "calm", "seed": 1}],
     "camera": med_cam(0, 7.2, 0, -4, push=0.2, whip=True),
     "sfx": [{"type": "whoosh_air", "at": 0, "gain": -2}]},

    {"id": "03_science_fair", "cue": 30, "scene": "science_fair", "sound": "hit",
     "actors": [A("narrator", -1.8, -3, 25, "neutralTalk", "smug", 34, [{"clip": "wave", "word": 32}], talk=[30, 36]),
                A("brad", 1.8, -3, -25, "bigHappy", "laugh", 35, [{"clip": "presentPlate", "word": 33}], look=[-0.04, 0])],
     "camera": med_cam(0, 6.2, 0, -3, push=0.18, fov=42),
     "sfx": [{"type": "transition", "at": 0, "gain": -2}]},

    {"id": "04_red_button", "cue": 37, "scene": "science_fair",
     "actors": [A("brad", 0.5, -3, -10, "smug", "bigHappy", 58, [{"clip": "pointUp", "word": 52}], talk=[37, 64])],
     "camera": close_cam(0.5, -3, dist=6.5, yaw_off=-0.8, push=0.07, fov=38),
     "sfx": [{"type": "clock_tick", "word": 49, "dur": 2.5, "gain": -4}, {"type": "click", "word": 62, "gain": 0}]},

    {"id": "05_flash_desert", "cue": 65, "scene": "plaza_desert", "sound": "whoosh",
     "actors": [A("narrator", 0, -4, 0, "hollowShock", "nervous", 78, [{"clip": "armsUp", "at": 0}], talk=[65, 83])],
     "vfx": [{"type": "embers", "count": 120, "box": [24, 16, 24], "centre": [0, 6, -4], "size": 0.18}],
     "camera": med_cam(0, 7.2, 0, -4, push=0.24, whip=True, shake=[{"f0": 0, "f1": 18, "ampDeg": [0.15, 0.5], "decay": 0.74}]),
     "sfx": [{"type": "riser_burst", "at": 0, "gain": -2}, {"type": "whoosh_air", "at": 0, "gain": -1}]},

    {"id": "06_two_hundred_men", "cue": 84, "scene": "plaza_desert",
     "actors": [A("narrator", 0, -3.5, 0, "worried", "blank", 89, [{"clip": "rest", "at": 0}], talk=[84, 92])],
     "crowds": [{"palette": "fire", "count": 40, "area": [-14, -22, 14, -8], "facing": 0, "mood": "stunned", "seed": 4}],
     "camera": wide_cam([0, 8.5, 11], [0, 3.6, -6], [0, 6.5, 8.5], [0, 3.6, -6]),
     "sfx": [{"type": "pop_soft_in", "at": 0, "gain": -2}]},

    {"id": "07_nuri_asks", "cue": 93, "scene": "plaza_desert",
     "actors": [A("nuri", -1.6, -4, 25, "angryTalk", "smug", 103, [{"clip": "pointUp", "word": 98}], talk=[103, 108]),
                A("narrator", 1.8, -4, -25, "nervous", "worried", 105, [{"clip": "rest", "at": 0}], look=[-0.04, 0])],
     "crowds": [{"palette": "fire", "count": 20, "area": [-12, -20, 12, -10], "facing": 0, "mood": "calm", "spears": 0.5, "seed": 6}],
     "camera": med_cam(0, 7.0, 0, -4, push=0.2),
     "sfx": [{"type": "pop_b", "word": 98, "gain": -2}]},

    {"id": "08_guards_ruler", "cue": 109, "scene": "plaza_desert",
     "actors": [A("narrator", 0, -4, 0, "nervous", "smug", 123, [{"clip": "handUpQuick", "word": 123}], talk=[109, 133])],
     "crowds": [{"palette": "fire", "count": 24, "area": [-12, -18, 12, -9], "facing": 0, "mood": "calm", "spears": 0.6, "seed": 7}],
     "camera": close_cam(0, -4, dist=6.8, yaw_off=0.9, push=0.07),
     "sfx": [{"type": "click", "word": 123, "gain": 0}]},

    {"id": "09_walk_to_khufu", "cue": 134, "scene": "courtyard_palace", "sound": "whoosh",
     "actors": [A("nuri", -3.0, -5, 75, "angryTalk", "neutralTalk", 140, [{"clip": "walk", "at": -100}], to=[2.5, -5]),
                A("narrator", -4.5, -5.5, 75, "nervous", "worried", 142, [{"clip": "walk", "at": -100}], to=[1.0, -5.5])],
     "crowds": [{"palette": "fire", "count": 30, "area": [-14, -26, 14, -12], "facing": 0, "mood": "calm", "spears": 0.3, "seed": 9}],
     "camera": wide_cam([-3.0, 4.4, 7.5], [-3.0, 3.8, -5], [2.0, 4.4, 7.2], [2.0, 3.8, -5]),
     "sfx": [{"type": "transition", "at": 0, "gain": -2}]},

    {"id": "10_khufu_tomb", "cue": 148, "scene": "courtyard_palace",
     "actors": [A("khufu", -1.4, -4, 20, "angryFrown", "angryTalk", 157, [{"clip": "shrugOut", "word": 152}, {"clip": "castForward", "word": 160}], talk=[148, 171]),
                A("narrator", 2.0, -4, -25, "worried", "blank", 164, [{"clip": "rest", "at": 0}], look=[-0.04, 0])],
     "camera": med_cam(0, 7.2, 0, -4, push=0.2),
     "sfx": [{"type": "pop_c", "word": 157, "gain": -2}]},

    {"id": "11_toy_blocks", "cue": 172, "scene": "courtyard_palace",
     "actors": [A("narrator", 0, -4, 0, "nervous", "neutralTalk", 184, [{"clip": "presentPlate", "word": 185}], talk=[172, 209])],
     "camera": close_cam(0, -4, dist=6.8, yaw_off=-0.8, push=0.07),
     "sfx": [{"type": "loading_anim", "word": 185, "dur": 3.5, "gain": -4}, {"type": "pop_soft_in", "word": 201, "gain": 0}]},

    {"id": "12_big_triangle", "cue": 210, "scene": "courtyard_palace",
     "actors": [A("khufu", -1.6, -4, 25, "blank", "bigHappy", 225, [{"clip": "pointUp", "word": 225}], talk=[210, 233]),
                A("narrator", 1.8, -4, -25, "nervous", "hollowShock", 229, [{"clip": "rest", "at": 0}], look=[-0.04, 0])],
     "camera": med_cam(0, 7.0, 0, -4, push=0.22),
     "sfx": [{"type": "bell_pop", "word": 220, "gain": 0}, {"type": "riser", "word": 225, "lead": 1.84, "gain": -3}]},

    {"id": "13_forty_joke", "cue": 234, "scene": "courtyard_palace",
     "actors": [A("narrator", -1.4, -4, 20, "worried", "deadpan", 244, [{"clip": "shrugOut", "word": 236}], talk=[234, 247]),
                A("khufu", 1.8, -4, -20, "laugh", "bigHappy", 243, [{"clip": "cheerLoop", "word": 242}], look=[-0.04, 0])],
     "camera": med_cam(0, 6.8, 0, -4, push=0.18),
     "sfx": [{"type": "pop_b", "word": 242, "gain": -1}]},

    {"id": "14_day_one_sand", "cue": 248, "scene": "desert_site", "sound": "whoosh",
     "actors": [A("worker", -2.5, -5, 45, "grittedAngry", "angryFrown", 262, [{"clip": "reachForward", "at": 0}], look=[0.04, 0]),
                A("guard", 1.5, -5, -35, "angryTalk", "grittedAngry", 264, [{"clip": "pointUp", "word": 262}], look=[-0.04, 0])],
     "crowds": [{"palette": "fire", "count": 32, "area": [-10, -32, 10, -12], "facing": 0, "mood": "worried", "walk": 0.4, "seed": 12}],
     "vfx": [{"type": "steam", "count": 16, "box": [18, 4, 14], "centre": [0, 2, -14], "size": 0.7}],
     "camera": wide_cam([0, 5.2, 9.0], [-0.5, 3.6, -5], [0, 4.4, 7.2], [-0.5, 3.6, -5]),
     "sfx": [{"type": "transition", "at": 0, "gain": -2}, {"type": "hiss", "word": 265, "gain": -3}]},

    {"id": "15_kick_log", "cue": 268, "scene": "desert_site",
     "actors": [A("narrator", 0, -4.5, 10, "deadpan", "neutralTalk", 276, [{"clip": "castForward", "word": 274}], talk=[268, 293])],
     "camera": med_cam(0, 7.2, 0, -4.5, push=0.22),
     "sfx": [{"type": "whoosh_quick", "word": 274, "gain": 0}, {"type": "pop_soft", "word": 285, "gain": 0}]},

    {"id": "16_rollers_invented", "cue": 294, "scene": "desert_site",
     "actors": [A("worker", -2.2, -4.5, 25, "blank", "bigHappy", 311, [{"clip": "handUpQuick", "word": 294}], talk=[294, 305]),
                A("nuri", 1.8, -4.5, -25, "hollowShock", "smug", 317, [{"clip": "pointUp", "word": 317}], talk=[317, 324])],
     "camera": med_cam(0, 7.0, 0, -4.5, push=0.2),
     "sfx": [{"type": "bell_pop", "word": 311, "gain": 0}]},

    {"id": "17_sit_down", "cue": 325, "scene": "desert_site",
     "actors": [A("narrator", -1.2, -4, 15, "deadpan", "worried", 331, [{"clip": "shrugOut", "word": 326}], talk=[325, 336]),
                A("nuri", 2.0, -4, -25, "smug", "happyArcs", 333, [{"clip": "presentPlate", "word": 333}], look=[-0.04, 0])],
     "camera": close_cam(-1.2, -4, dist=6.8, yaw_off=1.2, push=0.07),
     "sfx": [{"type": "click", "word": 333, "gain": 0}]},

    {"id": "18_crooked_base", "cue": 337, "scene": "dusk_site", "sound": "hit",
     "actors": [A("nuri", -1.5, -4, 20, "worried", "angryFrown", 344, [{"clip": "pointUp", "word": 344}], talk=[344, 356]),
                A("narrator", 1.8, -4, -25, "nervous", "hollowShock", 357, [{"clip": "rest", "at": 0}], look=[-0.04, 0])],
     "camera": med_cam(0, 7.2, 0, -4, push=0.22),
     "sfx": [{"type": "transition", "at": 0, "gain": -2}, {"type": "riser_fear", "word": 357, "lead": 1.5, "gain": -3}]},

    {"id": "19_ruler_leans", "cue": 357, "scene": "dusk_site",
     "actors": [A("narrator", 0, -4, 0, "hollowShock", "worried", 366, [{"clip": "armsUp", "word": 366}], talk=[357, 370])],
     "camera": close_cam(0, -4, dist=6.8, yaw_off=0.8, push=0.07),
     "sfx": [{"type": "pop_c", "word": 366, "gain": -1}]},

    {"id": "20_dig_trenches", "cue": 371, "scene": "night_nile", "sound": "whoosh",
     "actors": [A("narrator", -1.6, -4.5, 25, "nervous", "smug", 390, [{"clip": "castForward", "word": 378}], talk=[371, 403]),
                A("worker", 2.0, -4.5, -25, "worried", "neutralTalk", 385, [{"clip": "reachForward", "word": 378}], look=[-0.04, 0])],
     "crowds": [{"palette": "fire", "count": 28, "area": [-12, -24, 12, -10], "facing": 0, "mood": "worried", "walk": 0.5, "seed": 18}],
     "camera": wide_cam([0, 7.5, 10.5], [0, 3.6, -5], [0, 5.5, 8.0], [0, 3.6, -5]),
     "sfx": [{"type": "splash", "word": 384, "gain": -2}]},

    {"id": "21_water_level", "cue": 404, "scene": "night_nile",
     "actors": [A("worker", -1.5, -4, 20, "blank", "bigHappy", 424, [{"clip": "pointUp", "word": 424}], talk=[424, 434]),
                A("narrator", 1.8, -4, -20, "blank", "smug", 428, [{"clip": "rest", "at": 0}], look=[-0.04, 0])],
     "camera": med_cam(0, 7.0, 0, -4, push=0.2),
     "sfx": [{"type": "drip", "word": 410, "gain": 0}, {"type": "bell_pop", "word": 424, "gain": -1}]},

    {"id": "22_sunrise_double_lunch", "cue": 435, "scene": "sunrise_palace", "sound": "whoosh",
     "actors": [A("khufu", -1.5, -4, 20, "smug", "bigHappy", 449, [{"clip": "handUpQuick", "word": 449}], talk=[449, 456]),
                A("narrator", 1.8, -4, -20, "nervous", "bigHappy", 453, [{"clip": "shrugOut", "word": 453}], look=[-0.04, 0])],
     "crowds": [{"palette": "fire", "count": 26, "area": [-12, -22, 12, -10], "facing": 0, "mood": "happyArcs", "seed": 21}],
     "camera": med_cam(0, 7.2, 0, -4, push=0.2, whip=True),
     "sfx": [{"type": "transition", "at": 0, "gain": -2}, {"type": "money", "word": 449, "gain": -1}]},

    {"id": "23_month_eight_snap", "cue": 457, "scene": "desert_site", "sound": "hit",
     "actors": [A("worker", -2.0, -4.5, 25, "scream", "hollowShock", 475, [{"clip": "armsUp", "at": 0}], look=[0, -0.04]),
                A("narrator", 1.8, -4.5, -20, "hollowShock", "scream", 472, [{"clip": "armsUp", "word": 470}], talk=[457, 480])],
     "crowds": [{"palette": "fire", "count": 30, "area": [-10, -28, 10, -12], "facing": 0, "mood": "panic", "walk": 0.5, "run": True, "seed": 25}],
     "camera": wide_cam([0, 2.2, 8.5], [0, 4.4, -4.5], [0, 2.6, 6.8], [0, 4.6, -4.5], shake=[{"f0": 35, "f1": 65, "ampDeg": [0.18, 0.55], "decay": 0.74}]),
     "sfx": [{"type": "riser_fear", "at": 0, "lead": 1.0, "gain": -3}, {"type": "thunder", "word": 470, "gain": -2}, {"type": "crowd_panic", "at": 0, "dur": "shot", "gain": -6}]},

    {"id": "24_bucket_pulley", "cue": 481, "scene": "desert_site",
     "actors": [A("narrator", -1.4, -4, 15, "scream", "nervous", 512, [{"clip": "castUpBoth", "at": 0}], talk=[481, 511]),
                A("nuri", 2.0, -4, -25, "blank", "bigHappy", 515, [{"clip": "pointUp", "word": 515}], talk=[512, 520])],
     "camera": med_cam(0, 7.2, 0, -4, push=0.22),
     "sfx": [{"type": "whoosh_air", "word": 490, "gain": 0}, {"type": "pop_b", "word": 515, "gain": -1}]},

    {"id": "25_lower_me", "cue": 521, "scene": "desert_site",
     "actors": [A("narrator", 0, -4, 0, "deadpan", "nervous", 532, [{"clip": "castUpBoth", "at": 0}], talk=[521, 534])],
     "camera": close_cam(0, -4, dist=6.8, yaw_off=0.9, push=0.07),
     "sfx": [{"type": "click", "word": 532, "gain": 0}]},

    {"id": "26_gold_capstone", "cue": 535, "scene": "dusk_site", "sound": "whoosh",
     "actors": [A("narrator", 0, -4.5, 0, "worried", "nervous", 547, [{"clip": "walk", "at": -100}], talk=[535, 558])],
     "crowds": [{"palette": "fire", "count": 42, "area": [-14, -26, 14, -10], "facing": 0, "mood": "calm", "seed": 30}],
     "camera": wide_cam([0, 2.4, 9.0], [0, 4.5, -4.5], [0, 2.8, 7.2], [0, 4.5, -4.5], shake=[{"f0": 15, "f1": 55, "ampDeg": [0.08, 0.35], "mode": "alt", "bursts": 2}]),
     "sfx": [{"type": "transition", "at": 0, "gain": -2}, {"type": "riser", "word": 553, "lead": 1.84, "gain": -3}]},

    {"id": "27_khufu_calls", "cue": 559, "scene": "dusk_site",
     "actors": [A("khufu", -1.5, -4, 20, "bigHappy", "angryTalk", 564, [{"clip": "pointUp", "word": 562}], talk=[559, 574]),
                A("narrator", 1.8, -4, -20, "nervous", "hollowShock", 570, [{"clip": "rest", "at": 0}], look=[-0.04, 0])],
     "camera": med_cam(0, 7.0, 0, -4, push=0.2),
     "sfx": [{"type": "pop_soft_in", "word": 562, "gain": -1}]},

    {"id": "28_shoelace_trip", "cue": 575, "scene": "dusk_site",
     "actors": [A("narrator", 0, -4, 0, "scream", "hollowShock", 598, [{"clip": "castForward", "word": 582}], talk=[575, 609])],
     "camera": med_cam(0, 6.8, 0, -4, push=0.25, shake=[{"f0": 20, "f1": 45, "ampDeg": [0.2, 0.6], "decay": 0.72}]),
     "sfx": [{"type": "whoosh_short", "word": 582, "gain": 0}, {"type": "riser_burst", "word": 610, "lead": 2.31, "gain": -2}]},

    {"id": "29_valley_cheers", "cue": 610, "scene": "sunrise_palace", "sound": "hit",
     "actors": [A("nuri", -1.5, -4.5, 25, "bigHappy", "laugh", 625, [{"clip": "cheerLoop", "at": 0}], talk=[621, 636]),
                A("narrator", 1.8, -4.5, -20, "blank", "bigHappy", 620, [{"clip": "armsUp", "word": 617}], look=[-0.04, 0])],
     "crowds": [{"palette": "fire", "count": 46, "area": [-14, -26, 14, -10], "facing": 0, "mood": "cheer", "cheer": 0.7, "seed": 33}],
     "camera": wide_cam([0, 7.5, 10.5], [0, 3.8, -5], [0, 5.2, 7.8], [0, 3.8, -5]),
     "sfx": [{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -3}, {"type": "bell_pop", "at": 0, "gain": 0}]},

    {"id": "30_coil_sparks", "cue": 637, "scene": "sunrise_palace",
     "actors": [A("narrator", 0, -4, 0, "worried", "scream", 650, [{"clip": "armsUp", "word": 650}], talk=[637, 650])],
     "vfx": [{"type": "embers", "count": 180, "box": [18, 14, 18], "centre": [0, 5, -4], "size": 0.22}],
     "camera": close_cam(0, -4, dist=6.6, yaw_off=0.8, push=0.08),
     "sfx": [{"type": "riser_burst", "word": 650, "lead": 1.8, "gain": -1}]},

    {"id": "31_back_science_fair", "cue": 651, "scene": "science_fair", "sound": "whoosh",
     "actors": [A("narrator", -1.5, -3, 20, "blank", "worried", 669, [{"clip": "rest", "at": 0}], talk=[651, 668]),
                A("brad", 1.8, -3, -25, "bigHappy", "smug", 669, [{"clip": "wave", "word": 669}], talk=[669, 673])],
     "camera": med_cam(0, 6.2, 0, -3, push=0.18, whip=True, fov=42),
     "sfx": [{"type": "transition", "at": 0, "gain": -2}, {"type": "whoosh_air", "at": 0, "gain": -1}]},

    {"id": "32_gold_note", "cue": 674, "scene": "science_fair",
     "actors": [A("narrator", 0, -3, 0, "blank", "hollowShock", 696, [{"clip": "presentPlate", "word": 683}], talk=[674, 713])],
     "camera": close_cam(0, -3, dist=6.4, yaw_off=-0.7, push=0.07, fov=38),
     "sfx": [{"type": "money", "word": 688, "gain": -1}, {"type": "pop_c", "word": 696, "gain": -1}]},

    {"id": "33_brad_clicks", "cue": 714, "scene": "science_fair",
     "actors": [A("narrator", -1.6, -3, 25, "angryTalk", "scream", 734, [{"clip": "pointUp", "word": 714}], talk=[714, 727]),
                A("brad", 1.8, -3, -25, "smug", "laugh", 734, [{"clip": "handUpQuick", "word": 734}], look=[-0.04, 0])],
     "camera": med_cam(0, 6.0, 0, -3, push=0.22, fov=42),
     "sfx": [{"type": "click", "word": 734, "gain": 1}]},

    {"id": "34_great_wall", "cue": 735, "scene": "cold_wall", "sound": "hit",
     "actors": [A("general", -1.5, -4, 20, "smug", "bigHappy", 750, [{"clip": "pointUp", "word": 750}], talk=[748, 760]),
                A("narrator", 1.8, -4, -20, "hollowShock", "deadpan", 755, [{"clip": "rest", "at": 0}], look=[-0.04, 0])],
     "crowds": [{"palette": "water", "count": 28, "area": [-12, -22, 12, -10], "facing": 0, "mood": "calm", "seed": 40}],
     "camera": wide_cam([0, 4.6, 8.8], [0, 3.8, -4], [0, 4.2, 6.8], [0, 3.8, -4]),
     "sfx": [{"type": "transition", "at": 0, "gain": -2}, {"type": "whoosh_quick", "at": 0, "gain": -2}]},
]

for s in shots:
    sc = SCENES[s.pop("scene")]
    for k, v in sc.items():
        s.setdefault(k, v)

story = {
    "width": 1920,
    "height": 1080,
    "audio": "audio/pyramid-5min.wav",
    "names": ["Brad", "Khufu", "Nuri", "Nile", "Royal", "Architect"],
    "sfx": ["Flash", "Click"],
    "endHoldFrames": 32,
    "shots": shots,
}

OUT_PATH.write_text(json.dumps(story, indent=2), encoding="utf-8")
print(f"Wrote {OUT_PATH} with {len(shots)} shots (1920x1080).")
