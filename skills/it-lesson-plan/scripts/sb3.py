# -*- coding: utf-8 -*-
"""Helper sinh file .sb3 (Scratch 3) dùng chung cho chủ đề 5_Scratch.

Asset (svg/wav) phải nằm sẵn trong thư mục assets, tên file = <md5>.<ext>
(tải bằng fetch_assets.py cạnh file này). Khối lệnh khai báo dạng cây,
Project.save() lo id / parent / next / shadow menu.

ponytail: chỉ hỗ trợ các khối cấp Nhập môn cần; thêm opcode khi chương sau cần.
"""
import hashlib
import json
import struct
import uuid
import zipfile
from pathlib import Path


def _var_id(name):
    """id biến ổn định theo tên — cùng tên ở mọi lần build ra cùng id."""
    return "var_" + hashlib.md5(name.encode("utf-8")).hexdigest()[:16]

# ---------------------------------------------------------------- blocks ----

def _b(opcode, inputs=None, fields=None, **extra):
    d = {"opcode": opcode, "inputs": inputs or {}, "fields": fields or {}}
    d.update(extra)
    return d

def _num(v):   return [1, [4, str(v)]]
def _pos(v):   return [1, [5, str(v)]]   # số dương (wait)
def _int(v):   return [1, [6, str(v)]]   # số nguyên (repeat)
def _angle(v): return [1, [8, str(v)]]
def _text(v):  return [1, [10, str(v)]]

# --- sự kiện (hat)
def when_flag():         return _b("event_whenflagclicked")
def when_key(key):       return _b("event_whenkeypressed", fields={"KEY_OPTION": [key, None]})
def when_clicked():      return _b("event_whenthisspriteclicked")
def when_receive(msg):   return _b("event_whenbroadcastreceived", fields={"BROADCAST_OPTION": [msg, "bc_" + msg]})
def when_backdrop(name): return _b("event_whenbackdropswitchesto", fields={"BACKDROP": [name, None]})
def broadcast(msg):      return _b("event_broadcast", inputs={"BROADCAST_INPUT": [1, [11, msg, "bc_" + msg]]})
def broadcast_wait(msg): return _b("event_broadcastandwait", inputs={"BROADCAST_INPUT": [1, [11, msg, "bc_" + msg]]})

# --- chuyển động
def move(steps):         return _b("motion_movesteps", inputs={"STEPS": _num(steps)})
def go_to(x, y):         return _b("motion_gotoxy", inputs={"X": _num(x), "Y": _num(y)})
def glide(secs, x, y):   return _b("motion_glidesecstoxy", inputs={"SECS": _num(secs), "X": _num(x), "Y": _num(y)})
def turn(deg):           return _b("motion_turnright", inputs={"DEGREES": _num(deg)})
def point(direction):    return _b("motion_pointindirection", inputs={"DIRECTION": _angle(direction)})
def bounce():            return _b("motion_ifonedgebounce")
def rotation_style(style="left-right"):
    return _b("motion_setrotationstyle", fields={"STYLE": [style, None]})

# --- ngoại hình
def costume(name):       return _b("looks_switchcostumeto", inputs={"COSTUME": ("menu", "looks_costume", "COSTUME", name)})
def next_costume():      return _b("looks_nextcostume")
def backdrop(name):      return _b("looks_switchbackdropto", inputs={"BACKDROP": ("menu", "looks_backdrops", "BACKDROP", name)})
def next_backdrop():     return _b("looks_nextbackdrop")
def say(msg, secs=None):
    if secs is None:
        return _b("looks_say", inputs={"MESSAGE": _text(msg)})
    return _b("looks_sayforsecs", inputs={"MESSAGE": _text(msg), "SECS": _num(secs)})
def think(msg, secs=None):
    if secs is None:
        return _b("looks_think", inputs={"MESSAGE": _text(msg)})
    return _b("looks_thinkforsecs", inputs={"MESSAGE": _text(msg), "SECS": _num(secs)})
def go_to_front(where="front"):   # "front" hoặc "back"
    return _b("looks_gotofrontback", fields={"FRONT_BACK": [where, None]})
def go_layers(n, direction="forward"):   # "forward" (lớp trước) / "backward" (lớp sau)
    return _b("looks_goforwardbackwardlayers", fields={"FORWARD_BACKWARD": [direction, None]}, inputs={"NUM": _int(n)})
def change_effect(by, effect="COLOR"):
    return _b("looks_changeeffectby", fields={"EFFECT": [effect, None]}, inputs={"CHANGE": _num(by)})
def set_effect(value, effect="GHOST"):
    return _b("looks_seteffectto", fields={"EFFECT": [effect, None]}, inputs={"VALUE": _num(value)})
def clear_effects():     return _b("looks_cleargraphiceffects")
def set_size(pct):       return _b("looks_setsizeto", inputs={"SIZE": _num(pct)})
def change_size(by):     return _b("looks_changesizeby", inputs={"CHANGE": _num(by)})
def show():              return _b("looks_show")
def hide():              return _b("looks_hide")

# --- âm thanh
def play(name):          return _b("sound_play", inputs={"SOUND_MENU": ("menu", "sound_sounds_menu", "SOUND_MENU", name)})
def play_done(name):     return _b("sound_playuntildone", inputs={"SOUND_MENU": ("menu", "sound_sounds_menu", "SOUND_MENU", name)})
def stop_sounds():       return _b("sound_stopallsounds")
def set_volume(pct):     return _b("sound_setvolumeto", inputs={"VOLUME": _num(pct)})
def change_volume(by):   return _b("sound_changevolumeby", inputs={"VOLUME": _num(by)})

# --- điều khiển
def wait(secs):          return _b("control_wait", inputs={"DURATION": _pos(secs)})
def repeat(times, *body):
    return _b("control_repeat", inputs={"TIMES": _int(times)}, substack=list(body))
def forever(*body):
    return _b("control_forever", substack=list(body))
def repeat_until(cond, *body):
    """lặp cho đến khi <cond>. cond là 1 khối boolean (vd touching_edge)."""
    return _b("control_repeat_until", inputs={"CONDITION": ("bool", cond)}, substack=list(body))
def if_(cond, *body):
    """nếu <cond> thì. cond = khối boolean."""
    return _b("control_if", inputs={"CONDITION": ("bool", cond)}, substack=list(body))
def if_else(cond, then_body, else_body):
    return _b("control_if_else", inputs={"CONDITION": ("bool", cond)},
              substack=list(then_body), substack2=list(else_body))
def wait_until(cond):
    return _b("control_wait_until", inputs={"CONDITION": ("bool", cond)})
def stop(opt="all"):
    return _b("control_stop", fields={"STOP_OPTION": [opt, None]},
              mutation={"tagName": "mutation", "children": [],
                        "hasnext": "false" if opt in ("all", "this script") else "true"})

# --- bản sao (clone)
def when_clone():        return _b("control_start_as_clone")   # hat: khi tôi bắt đầu là 1 bản sao
def delete_clone():      return _b("control_delete_this_clone")  # cap: xoá bản sao này
def create_clone(obj="_myself_"):
    return _b("control_create_clone_of",
              inputs={"CLONE_OPTION": ("menu", "control_create_clone_of_menu",
                                       "CLONE_OPTION", obj)})

# --- cảm biến (boolean, dùng làm điều kiện cho repeat_until / if)
def touching(obj="_edge_"):
    return _b("sensing_touchingobject",
              inputs={"TOUCHINGOBJECTMENU": ("menu", "sensing_touchingobjectmenu",
                                             "TOUCHINGOBJECTMENU", obj)}, _bool=True)
def touching_color(hexv):
    return _b("sensing_touchingcolor", inputs={"COLOR": [1, [9, hexv]]}, _bool=True)
def distance_to(obj):
    return _b("sensing_distanceto",
              inputs={"DISTANCETOMENU": ("menu", "sensing_distancetomenu",
                                         "DISTANCETOMENU", obj)})
def key_pressed(key):
    return _b("sensing_keypressed",
              inputs={"KEY_OPTION": ("menu", "sensing_keyoptions",
                                     "KEY_OPTION", key)}, _bool=True)
def mouse_x():   return _b("sensing_mousex")
def mouse_y():   return _b("sensing_mousey")

# --- chuyển động thêm
def point_towards(obj):
    return _b("motion_pointtowards",
              inputs={"TOWARDS": ("menu", "motion_pointtowards_menu", "TOWARDS", obj)})
def goto_target(obj):
    return _b("motion_goto",
              inputs={"TO": ("menu", "motion_goto_menu", "TO", obj)})
def change_x(n):  return _b("motion_changexby", inputs={"DX": _num2(n)})
def change_y(n):  return _b("motion_changeyby", inputs={"DY": _num2(n)})
def set_x(n):     return _b("motion_setx", inputs={"X": _num2(n)})
def set_y(n):     return _b("motion_sety", inputs={"Y": _num2(n)})
def x_pos():      return _b("motion_xposition")
def y_pos():      return _b("motion_yposition")

# --- biến (data). Khai báo trước bằng target.declare_var(name).
def var(name):
    return _b("data_variable", fields={"VARIABLE": [name, _var_id(name)]})
def set_var(name, value):
    return _b("data_setvariableto", fields={"VARIABLE": [name, _var_id(name)]},
              inputs={"VALUE": _text2(value)})
def change_var(name, by):
    return _b("data_changevariableby", fields={"VARIABLE": [name, _var_id(name)]},
              inputs={"VALUE": _num2(by)})
def show_var(name):
    return _b("data_showvariable", fields={"VARIABLE": [name, _var_id(name)]})
def hide_var(name):
    return _b("data_hidevariable", fields={"VARIABLE": [name, _var_id(name)]})

# --- phép toán (operators)
def op_add(a, b): return _b("operator_add", inputs={"NUM1": _num2(a), "NUM2": _num2(b)})
def op_sub(a, b): return _b("operator_subtract", inputs={"NUM1": _num2(a), "NUM2": _num2(b)})
def op_mul(a, b): return _b("operator_multiply", inputs={"NUM1": _num2(a), "NUM2": _num2(b)})
def op_div(a, b): return _b("operator_divide", inputs={"NUM1": _num2(a), "NUM2": _num2(b)})
def op_mod(a, b): return _b("operator_mod", inputs={"NUM1": _num2(a), "NUM2": _num2(b)})
def op_round(a):  return _b("operator_round", inputs={"NUM": _num2(a)})
def op_random(a, b):
    return _b("operator_random", inputs={"FROM": _num2(a), "TO": _num2(b)})
def op_join(a, b):
    return _b("operator_join", inputs={"STRING1": _text2(a), "STRING2": _text2(b)})
def op_lt(a, b):  return _b("operator_lt", inputs={"OPERAND1": _num2(a), "OPERAND2": _num2(b)}, _bool=True)
def op_eq(a, b):  return _b("operator_equals", inputs={"OPERAND1": _num2(a), "OPERAND2": _num2(b)}, _bool=True)
def op_gt(a, b):  return _b("operator_gt", inputs={"OPERAND1": _num2(a), "OPERAND2": _num2(b)}, _bool=True)
def op_and(a, b): return _b("operator_and", inputs={"OPERAND1": ("bool", a), "OPERAND2": ("bool", b)}, _bool=True)
def op_or(a, b):  return _b("operator_or", inputs={"OPERAND1": ("bool", a), "OPERAND2": ("bool", b)}, _bool=True)
def op_not(a):    return _b("operator_not", inputs={"OPERAND": ("bool", a)}, _bool=True)

def _num2(v):  return v if isinstance(v, dict) else _num(v)
def _text2(v): return v if isinstance(v, dict) else _text(v)

# --- bút (pen extension)
def pen_clear():           return _b("pen_clear")
def pen_down():            return _b("pen_penDown")
def pen_up():              return _b("pen_penUp")
def set_pen_size(n):       return _b("pen_setPenSizeTo", inputs={"SIZE": _num(n)})
def set_pen_color(hexstr): return _b("pen_setPenColorToColor", inputs={"COLOR": [1, [9, hexstr]]})

# ---------------------------------------------------------------- project ---

def _wav_meta(path):
    data = path.read_bytes()
    i = data.index(b"fmt ")
    channels, rate = struct.unpack_from("<HI", data, i + 10)
    bits = struct.unpack_from("<H", data, i + 22)[0]
    j = data.index(b"data")
    size = struct.unpack_from("<I", data, j + 4)[0]
    return rate, size // (channels * bits // 8)


class _Target:
    def __init__(self, project, name, is_stage):
        self.project = project
        self.name = name
        self.is_stage = is_stage
        self.costumes = []
        self.sounds = []
        self.blocks = {}
        self.variables = {}
        self.props = {}
        self._script_y = 0

    def declare_var(self, name, value=0, monitor=False, x=8, y=8):
        """Khai báo biến trên target. monitor=True hiện thanh biến trên sân khấu."""
        vid = _var_id(name)
        self.variables[vid] = [name, value]
        if monitor:
            self.project._monitors.append({
                "id": vid, "mode": "default", "opcode": "data_variable",
                "params": {"VARIABLE": name},
                "spriteName": None if self.is_stage else self.name,
                "value": value, "width": 0, "height": 0, "x": x, "y": y,
                "visible": True, "sliderMin": 0, "sliderMax": 100, "isDiscrete": True,
            })
        return self

    def costume_(self, name, md5ext, cx=None, cy=None):
        if cx is None:
            cx, cy = (240, 180) if self.is_stage else (48, 50)
        self.costumes.append({
            "name": name, "dataFormat": md5ext.rsplit(".", 1)[1],
            "assetId": md5ext.rsplit(".", 1)[0], "md5ext": md5ext,
            "rotationCenterX": cx, "rotationCenterY": cy,
        })
        self.project._use_asset(md5ext)
        return self

    def sound_(self, name, md5ext):
        rate, count = _wav_meta(self.project.assets_dir / md5ext)
        self.sounds.append({
            "name": name, "assetId": md5ext.rsplit(".", 1)[0], "md5ext": md5ext,
            "dataFormat": "wav", "format": "", "rate": rate, "sampleCount": count,
        })
        self.project._use_asset(md5ext)
        return self

    def script(self, *blocks):
        """Một cụm khối: blocks[0] thường là hat. Tự xếp vị trí trong editor."""
        self._flatten(list(blocks), parent=None, top=True)
        self._script_y += 260
        return self

    def _new_id(self):
        return uuid.uuid4().hex[:20]

    def _flatten(self, blocks, parent, top):
        prev = None
        first = None
        for spec in blocks:
            bid = self._new_id()
            blk = {"opcode": spec["opcode"], "next": None, "parent": None,
                   "inputs": {}, "fields": spec.get("fields", {}),
                   "shadow": False, "topLevel": False}
            for key, val in spec.get("inputs", {}).items():
                if isinstance(val, tuple) and val[0] == "menu":
                    _, opcode, field, choice = val
                    mid = self._new_id()
                    self.blocks[mid] = {"opcode": opcode, "next": None, "parent": bid,
                                        "inputs": {}, "fields": {field: [choice, None]},
                                        "shadow": True, "topLevel": False}
                    blk["inputs"][key] = [1, mid]
                elif isinstance(val, tuple) and val[0] == "bool":
                    cond_id = self._flatten([val[1]], parent=bid, top=False)
                    blk["inputs"][key] = [2, cond_id]
                elif isinstance(val, dict):   # reporter/boolean lồng trong ô input
                    cid = self._flatten([val], parent=bid, top=False)
                    blk["inputs"][key] = [2, cid] if val.get("_bool") else [3, cid, [10, ""]]
                else:
                    blk["inputs"][key] = val
            if "substack" in spec and spec["substack"]:
                sub_first = self._flatten(spec["substack"], parent=bid, top=False)
                blk["inputs"]["SUBSTACK"] = [2, sub_first]
            if "substack2" in spec and spec["substack2"]:
                sub2 = self._flatten(spec["substack2"], parent=bid, top=False)
                blk["inputs"]["SUBSTACK2"] = [2, sub2]
            op = spec["opcode"]
            if op in ("event_broadcast", "event_broadcastandwait"):
                _, msg, bcid = spec["inputs"]["BROADCAST_INPUT"][1]
                self.project._broadcasts[bcid] = msg
            elif op == "event_whenbroadcastreceived":
                nm, bcid = spec["fields"]["BROADCAST_OPTION"]
                self.project._broadcasts[bcid] = nm
            self.blocks[bid] = blk
            if prev is None:
                first = bid
                if top:
                    blk["topLevel"] = True
                    blk["x"], blk["y"] = 60, 60 + self._script_y
                else:
                    blk["parent"] = parent
            else:
                self.blocks[prev]["next"] = bid
                blk["parent"] = prev
            prev = bid
        return first

    def _json(self, layer):
        d = {
            "isStage": self.is_stage, "name": self.name,
            "variables": dict(self.variables), "lists": {},
            "broadcasts": dict(self.project._broadcasts) if self.is_stage else {},
            "blocks": self.blocks, "comments": {},
            "currentCostume": 0, "costumes": self.costumes, "sounds": self.sounds,
            "volume": 100, "layerOrder": layer,
        }
        if self.is_stage:
            d.update({"tempo": 60, "videoTransparency": 50, "videoState": "on",
                      "textToSpeechLanguage": None})
        else:
            d.update({"visible": True, "x": 0, "y": 0, "size": 100, "direction": 90,
                      "draggable": False, "rotationStyle": "all around"})
            d.update(self.props)
        return d


class Project:
    def __init__(self, assets_dir):
        self.assets_dir = Path(assets_dir)
        self._assets = set()
        self._monitors = []
        self._broadcasts = {}
        self.stage = _Target(self, "Stage", True)
        self.sprites = []

    def sprite(self, name, **props):
        sp = _Target(self, name, False)
        sp.props = props
        self.sprites.append(sp)
        return sp

    def _use_asset(self, md5ext):
        p = self.assets_dir / md5ext
        assert p.exists(), f"thiếu asset {md5ext} trong {self.assets_dir}"
        assert hashlib.md5(p.read_bytes()).hexdigest() == md5ext.rsplit(".", 1)[0], \
            f"md5 sai: {md5ext}"
        self._assets.add(md5ext)

    def save(self, path):
        targets = [self.stage._json(0)] + [sp._json(i + 1) for i, sp in enumerate(self.sprites)]
        ext = []
        all_ops = [b["opcode"] for t in (self.stage, *self.sprites) for b in t.blocks.values()]
        if any(op.startswith("pen_") for op in all_ops):
            ext.append("pen")
        pj = {"targets": targets, "monitors": self._monitors, "extensions": ext,
              "meta": {"semver": "3.0.0", "vm": "1.6.0", "agent": ""}}
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("project.json", json.dumps(pj, ensure_ascii=False))
            for a in sorted(self._assets):
                z.write(self.assets_dir / a, a)
        return path


if __name__ == "__main__":
    # self-check: build sb3 tối giản với asset giả, verify cấu trúc zip + json
    import tempfile
    tmp = Path(tempfile.mkdtemp())
    svg = b"<svg xmlns='http://www.w3.org/2000/svg' width='4' height='4'/>"
    md5 = hashlib.md5(svg).hexdigest()
    (tmp / f"{md5}.svg").write_bytes(svg)
    p = Project(tmp)
    p.stage.costume_("nen", f"{md5}.svg")
    cat = p.sprite("Meo")
    cat.costume_("tp1", f"{md5}.svg")
    cat.script(when_flag(), go_to(-180, 0), repeat(3, move(10), wait(0.2)), say("meo", 2))
    # cụm bút: vòng lặp lồng + khối pen (kích hoạt extension "pen")
    cat.script(when_flag(), pen_clear(), set_pen_size(2), pen_down(),
               repeat(2, repeat(4, move(50), turn(90)), turn(180)),
               repeat_until(touching("_edge_"), move(5)))
    out = p.save(tmp / "test.sb3")
    with zipfile.ZipFile(out) as z:
        pj = json.loads(z.read("project.json"))
        assert f"{md5}.svg" in z.namelist()
    assert pj["extensions"] == ["pen"], pj["extensions"]
    blocks = pj["targets"][1]["blocks"]
    hats = [b for b in blocks.values() if b["topLevel"]]
    assert len(hats) == 2 and all(h["opcode"] == "event_whenflagclicked" for h in hats)
    rep = next(b for b in blocks.values() if b["opcode"] == "control_repeat")
    assert rep["inputs"]["SUBSTACK"][1] in blocks
    assert any(b["opcode"] == "pen_penDown" for b in blocks.values())
    # vòng lặp lồng: 1 control_repeat có SUBSTACK trỏ tới control_repeat khác
    reps = {k: b for k, b in blocks.items() if b["opcode"] == "control_repeat"}
    assert any(blocks[b["inputs"]["SUBSTACK"][1]]["opcode"] == "control_repeat"
               for b in reps.values() if "SUBSTACK" in b["inputs"]), "khong co repeat long"
    # repeat_until có CONDITION là khối boolean sensing_touchingobject
    ru = next(b for b in blocks.values() if b["opcode"] == "control_repeat_until")
    assert blocks[ru["inputs"]["CONDITION"][1]]["opcode"] == "sensing_touchingobject"
    # --- nhánh biến / if_else / operator / monitor / broadcast ---
    p.stage.declare_var("Mạng", 3, monitor=True)
    hero = p.sprite("Hero")
    hero.costume_("tp1", f"{md5}.svg")
    hero.declare_var("cham", 0)
    hero.script(
        when_flag(), set_var("Mạng", 3),
        forever(
            if_(op_and(touching("Hero"), op_lt(var("cham"), 1)),
                change_var("Mạng", -1), set_var("cham", 1),
                broadcast("WIN")),
            if_else(op_eq(var("Mạng"), 0),
                    [set_var("cham", 1)], [set_var("cham", 0)]),
            change_x(op_mul(var("cham"), 4))))
    out2 = p.save(tmp / "test2.sb3")
    pj2 = json.loads(zipfile.ZipFile(out2).read("project.json"))
    st = next(t for t in pj2["targets"] if t["isStage"])
    assert _var_id("Mạng") in st["variables"], "bien toan cuc thieu"
    assert st["variables"][_var_id("Mạng")][0] == "Mạng"
    assert "bc_WIN" in st["broadcasts"], "broadcast chua dang ky"
    assert len(pj2["monitors"]) == 1 and pj2["monitors"][0]["params"]["VARIABLE"] == "Mạng"
    hb = pj2["targets"][2]["blocks"]
    assert _var_id("cham") in pj2["targets"][2]["variables"], "bien rieng sprite thieu"
    # if_ CONDITION là operator_and (boolean -> [2,id])
    iff = next(b for b in hb.values() if b["opcode"] == "control_if")
    assert hb[iff["inputs"]["CONDITION"][1]]["opcode"] == "operator_and"
    # if_else có SUBSTACK2
    ife = next(b for b in hb.values() if b["opcode"] == "control_if_else")
    assert "SUBSTACK2" in ife["inputs"] and ife["inputs"]["SUBSTACK2"][1] in hb
    # reporter var lồng trong change_x: DX = [3, id, shadow], id trỏ operator_multiply
    cx = next(b for b in hb.values() if b["opcode"] == "motion_changexby")
    assert cx["inputs"]["DX"][0] == 3 and hb[cx["inputs"]["DX"][1]]["opcode"] == "operator_multiply"
    # var reporter bên trong operator lồng tiếp -> [3, id, shadow] trỏ data_variable
    mulblk = hb[cx["inputs"]["DX"][1]]
    assert hb[mulblk["inputs"]["NUM1"][1]]["opcode"] == "data_variable"
    # chuỗi cụm 1 vẫn đúng 4 khối
    tops = [k for k, b in blocks.items() if b["topLevel"]]
    c1 = next(k for k in tops if blocks[k]["next"] and
              blocks[blocks[k]["next"]]["opcode"] == "motion_gotoxy")
    chain_len = 0
    cur = c1
    while cur:
        chain_len += 1
        cur = blocks[cur]["next"]
    assert chain_len == 4, chain_len
    print("sb3 self-check OK:", out)
