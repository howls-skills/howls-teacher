# -*- coding: utf-8 -*-
"""MẪU script sản phẩm — Scratch 1.1 Bài 1 "Khám phá sân khấu Scratch".

Chép sang `<chuong>/_build/b1_sanpham.py` rồi đổi nội dung theo bài. Sinh
DAP_AN + TEMPLATE (.sb3 thật) + README.txt, đóng thành 3_SAN_PHAM.zip trong
thư mục bài, tự assert trước khi báo SAVED.

Dùng: python b1_sanpham_mau.py [<thu_muc_bai>] [<thu_muc_assets>]
      mặc định: thư mục bài = cạnh script, assets = <thu_muc_bai>/_assets
"""
import json
import sys
import tempfile
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import sb3 as sb
from fetch_assets import fetch
from zip_product import pack

TGT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent
ASSETS = Path(sys.argv[2]) if len(sys.argv) > 2 else TGT / "_assets"

CAT1 = "b7853f557e4426412e64bb3da6531a99.svg"
CAT2 = "0fb9be3e8397c983338cb71dc84d0b25.svg"
MEOW = "83c36d806dc92327b9e7049a565c6bff.wav"
POP = "83a9787d4cb6f3b7632b4ddfebf74367.wav"
WHITE_BG = "cd21514d0531fdffb22204e0ec5ed84a.svg"

NAME = "Meo_di_ngang"
NEED = [CAT1, CAT2, MEOW, POP, WHITE_BG]

missing = [a for a in NEED if not (ASSETS / a).exists()]
if missing:
    fetch(missing, ASSETS)


def build_cat(project, start_x=-200):
    """Mèo + phông trắng + 2 trang phục + tiếng Meow/Pop, trả về sprite."""
    project.stage.costume_("backdrop1", WHITE_BG)
    cat = project.sprite("Mèo", x=start_x, y=0)
    cat.costume_("costume1", CAT1)
    cat.costume_("costume2", CAT2)
    cat.sound_("Meow", MEOW)
    cat.sound_("Pop", POP)
    return cat


README = """SAN PHAM MAU - SCRATCH 1.1 / BAI 1: Kham pha san khau Scratch
============================================================

1) DAP_AN_Meo_di_ngang.sb3
   - Chuong trinh HOAN CHINH: bam co xanh, meo ve mep trai (x:-200), luot
     2 giay sang phai (x:200), noi "meo" va phat tieng Meow.
   - Dung de: GV chieu lam san pham muc tieu dau va cuoi buoi.

2) TEMPLATE_Meo_di_ngang.sb3
   - Cung nhan vat Meo + phong nen trang, nhung MOI CHI co khoi
     "khi bam co xanh" de trong - HS tu keo them cac khoi con lai.
   - Phat vao may HS truoc gio thuc hanh.

3) README.txt - file nay. Dong "Giao vien:" o dau file do zip_product.pack()
   tu chen theo config signature - khong go tay ten giao vien vao day.

CACH MO FILE .sb3
   - Cach 1: mo https://scratch.mit.edu, keo tha file .sb3 vao trang
     (hoac Tep > Tai tu may tinh cua ban).
   - Cach 2: mo Scratch Desktop, Tep > Tai tu may tinh.

CACH LUU BAI CUA HS
   - Scratch Desktop: Tep > Luu vao may tinh cua ban.
   - Tren web: Tep > Tai xuong may tinh cua ban de co file .sb3 mang ve.
   - Dat ten: B1_MeoDiNgang_<HoTen>.sb3 (vi du B1_MeoDiNgang_NguyenAn.sb3).

CAC KHOI TRONG DAP_AN (tu tren xuong)
   - khi bam co xanh           (Su kien)
   - di toi x: -200 y: 0       (Chuyen dong) - dua meo ve mep trai
   - luot 2 giay toi x:200 y:0 (Chuyen dong) - di muot sang phai
   - noi [meo] trong 1 giay    (Ngoai hinh)
   - bat dau am thanh Meow     (Am thanh)

TIEU CHI NGHIEM THU (dat 4/5 la hoan thanh)
   1. Bam co xanh chay duoc, khong bao loi.
   2. Meo xuat phat dung mep trai moi lan chay.
   3. Meo luot muot sang phai chu khong nhay coc.
   4. Co loi thoai "meo" hien ra.
   5. Luu duoc file .sb3 dat ten dung quy uoc.

NGUON ASSET: nhan vat, phong nen va am thanh lay tu thu vien Scratch 3
(scratch.mit.edu), giay phep CC BY-SA 2.0.
"""

with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    # --- DAP_AN: chuong trinh hoan chinh ---
    p = sb.Project(ASSETS)
    build_cat(p).script(sb.when_flag(), sb.go_to(-200, 0), sb.glide(2, 200, 0),
                        sb.say("meo", 1), sb.play("Meow"))
    dapan = p.save(tmp / f"DAP_AN_{NAME}.sb3")
    # --- TEMPLATE: cung meo + phong, chi 1 hat co xanh de trong ---
    p = sb.Project(ASSETS)
    build_cat(p).script(sb.when_flag())
    template = p.save(tmp / f"TEMPLATE_{NAME}.sb3")
    zpath = pack(TGT, {dapan.name: dapan, template.name: template}, README)

# --- verify: sb3 trong zip mo duoc, asset day du, TEMPLATE dung 1 hat ---
with zipfile.ZipFile(zpath) as z:
    for fn in (dapan.name, template.name):
        with zipfile.ZipFile(z.open(fn)) as inner:
            pj = json.loads(inner.read("project.json"))
            have = set(inner.namelist())
            for tgt in pj["targets"]:
                for asset in tgt["costumes"] + tgt["sounds"]:
                    assert asset["md5ext"] in have, (fn, asset["md5ext"])
            hats = [b for b in pj["targets"][1]["blocks"].values() if b.get("topLevel")]
            assert len(hats) == 1 and hats[0]["opcode"] == "event_whenflagclicked", fn

print("VERIFY OK: asset day du, moi file dung 1 hat co xanh")
