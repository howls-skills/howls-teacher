# HANDOFF — calcifer-teacher-skills (cập nhật 2026-09-08)

Tài liệu bàn giao để phiên Claude Code khác (tài khoản khác) tiếp tục. Đọc file này trước, sau đó đọc `README.md` và `skills/calcifer-core/SKILL.md`.

## 1. Trạng thái hiện tại

- **Repo**: `/Users/howlpendragon/Documents/Day_hoc/calcifer-teacher-skills/` — phiên bản `0.3.0` (chưa có git; cân nhắc `git init` trước khi làm tiếp).
- **7 skill** đã hoàn chỉnh trong `skills/`: `calcifer-core`, `math-knowledge`, `math-mcq`, `math-essay`, `math-worksheet`, `math-lesson-plan`, `math-solver-grader`. `claude plugin validate .` pass; `npx skills add . -l` liệt kê đủ 7.
- **Đã cài** vào máy này: `bash install.sh --no-deps` → copy vào `~/.claude-work/skills/` (máy này dùng `CLAUDE_CONFIG_DIR=~/.claude-work`). Mỗi lần sửa skill phải chạy lại `bash install.sh --no-deps` để cập nhật bản cài.
- **Chưa nhập signature**: `~/.config/calcifer/config.json` chưa tồn tại. Thầy muốn tự nhập: `python3 skills/calcifer-core/scripts/config.py --init` (tên GV: `GV Nguyễn Văn A`; brand `LỚP TOÁN THẦY CALCIFER` nhưng brand mặc định **không in** trên tài liệu).
- **Eval workspace**: `/Users/howlpendragon/Documents/Day_hoc/calcifer-teacher-skills-workspace/` (ngoài repo). Có `calcifer.config.json` tạm để chạy eval mà không đụng `~/.config`.

## 2. Kết quả eval đến nay

| Vòng | Test | Có skill | Không skill | Ghi chú |
|---|---|---|---|---|
| 1 | phiếu tổng–tỉ / đề 15' / giáo án + phân hóa | 30/30 | 23/30 | assertion cũ |
| 2 | như trên, assertion viết lại theo feedback thầy | 36/36 | 23/36 | viewer đã xem, feedback đã nhận |
| 3 | đề 15' (eval 1) + đề 45' Toán 8 (eval 3, mới) | 21/21 (eval 1: 9/9, eval 3: 12/12) | 12/21 (6/9, 6/12) | benchmark + viewer đã tạo; **thầy chưa duyệt vòng 3** |

Grader (subagent opus) tự giải lại mọi bài: toán đúng 100% ở mọi lượt; delta đến từ kỷ luật trình bày và quy trình.

## 3. Quyết định của thầy (không được đảo ngược)

1. Engine `.docx` = **python-docx** (không Node). Thư viện `skills/calcifer-core/scripts/calcifer_docx.py` port từ `Tin_hoc/_lib/common_docx.py`.
2. Giáo án Toán **chỉ 3 phần**: I. Lý thuyết & dạng toán · II. Bài tập 3 cấp · III. Đáp án. Không timeline, không mục tiêu Bloom, không exit ticket.
3. Signature do thầy tự nhập; tên skill tiếng Anh; module tách để mở rộng môn khác.
4. Feedback vòng 1 (đã làm): phiếu chỉ **1 tiêu đề căn giữa**, không brand, không dòng họ tên (trừ đề kiểm tra); **không chừa dòng trống**; đáp án trắc nghiệm **rải đều A/B/C/D** kể cả câu mẫu (script tự hoán vị phương án, giữ nội dung); đáp án ghi **vị trí ở tài liệu gốc** (`source_ref` → "(nguồn: …)"); workflow **explore → draft → check → approval → artifact → verify**; **tin SGK tuyệt đối**, tài liệu tham khảo phải giải lại; tách skill trắc nghiệm / tự luận; kho kiến thức chia theo cấp (tiểu học/THCS/THPT/ĐH) và mạch (đại số/hình/giải tích/XSTK).
5. Feedback vòng 2 về **đề kiểm tra** (đã làm): 3 loại đề — 15' (chỉ TN, NB–TH, bài vừa học), 45' (TN 16×0,25 = 4đ + TL 6đ, 1–2 chương gần, **câu chặn điểm 10**), định kỳ (format hiện hành, cả kì/nửa kì); **ưu tiên tài liệu tham khảo**, bài tự soạn phải có preview được duyệt; mặc định **2 mã 01 (lẻ) / 02 (chẵn)**, độ khó tương đương; tự luận có **dòng chấm `……`** để làm bài và ghi điểm `Bài 1 (2đ):`; **không ghi tên chương/bài/phạm vi** trên đề; TN có dòng "Chọn chữ cái đứng trước câu trả lời đúng nhất (16 câu × 0,25 điểm = 4 điểm)".

## 4. Việc đang dở / bước tiếp theo

1. **Nhận feedback vòng 3**: viewer đã mở tại http://localhost:3117 (`generate_review.py iteration-3 --previous-workspace iteration-2`). Khi thầy bấm "Submit All Reviews" ⇒ `iteration-3/feedback.json`. Đọc, sửa skill, chạy vòng 4 theo quy trình ở mục 7. Nếu viewer tắt: chạy lại lệnh dưới.
   ```bash
   SC=~/.claude-work/plugins/cache/claude-plugins-official/skill-creator/*/skills/skill-creator
   W=~/Documents/Day_hoc/calcifer-teacher-skills-workspace
   python3 $SC/eval-viewer/generate_review.py $W/iteration-3 --skill-name calcifer-teacher-skills \
     --benchmark $W/iteration-3/benchmark.json --previous-workspace $W/iteration-2 &
   ```
2. **Tối ưu description** (chưa chạy): bộ 20 câu ở `evals/trigger/math-worksheet.json`; trang duyệt HTML đã mở cho thầy (export ra `~/Downloads/eval_set.json`). Chạy:
   ```bash
   cd $SC && python -m scripts.run_loop --eval-set <eval_set.json> \
     --skill-path ~/Documents/Day_hoc/calcifer-teacher-skills/skills/math-worksheet \
     --model <model id của phiên> --max-iterations 5 --verbose
   ```
   Lấy `best_description` ghi vào frontmatter `skills/math-worksheet/SKILL.md`. Có thể làm tương tự cho `math-lesson-plan`, `math-solver-grader` (cần viết bộ trigger riêng).
3. **Nhập signature thật** (thầy tự làm) rồi chạy thử một lệnh thật trong Claude Code: "soạn phiếu 10 bài hiệu – tỉ lớp 5".
4. Việc thầy có thể muốn tiếp: bộ skill Tin học dùng lại `calcifer-core` (`skills/tin-knowledge/`, `skills/tin-worksheet/`), đề định kỳ THPT theo cấu trúc 2025 (đã có reference, chưa có eval), đóng gói `.skill` (`python -m scripts.package_skill <skill-dir>`).

## 5. Bản đồ repo

```
skills/calcifer-core/      SKILL.md (quy trình 6 bước) · references/{schema,quy-cach-tai-lieu,nguyen-tac-ra-de}.md, rubric-tu-cham.csv (43 tiêu chí)
                           scripts/{config,calcifer_docx,build_docx,check_docx,extract_text}.py · assets/samples/{worksheet,exam,exam_45p,lesson_plan}.json
skills/math-knowledge/     references/chuong-trinh/{tieu-hoc,thcs,thpt,dai-hoc}.md · dang-toan/{INDEX,so-hoc-dai-so,hinh-hoc,giai-tich,thong-ke-xac-suat}.md (104 dạng)
                           loi-giai/{tieu-hoc,thcs,thpt,dai-hoc}.md · ngu-canh.md · _archive/ (bản gốc trước khi tách)
skills/math-mcq/           references/trac-nghiem.md        skills/math-essay/ references/tu-luan.md
skills/math-worksheet/     references/dinh-dang-de.md (3 loại đề, nhiều mã, thang điểm)
skills/math-lesson-plan/   references/{khung-giao-an,phan-hoa}.md
skills/math-solver-grader/ references/chan-doan-loi.md · scripts/math_verify.py (arith/equiv/solve/satisfies/counterexample/check-json)
evals/evals.json (4 test) · evals/files/BT_Tong_ti.docx · evals/inspect_outputs.py · evals/trigger/math-worksheet.json
install.sh · install.js · package.json · .claude-plugin/{marketplace,plugin}.json · requirements.txt · README.md
docs/opensrc-refers/soan-bai-tap-toan.skill (skill cũ của thầy, chỉ tham khảo)
```

Quy ước tham chiếu chéo giữa skill: đường dẫn tương đối `../<skill>/...` (đúng khi cài bằng `npx skills` lẫn plugin).

## 6. Ghi chú kỹ thuật & bẫy đã gặp

- **Word trên máy này**: AppleScript chỉ mở được file trong `/private/tmp`; Word đang mở tài liệu của thầy — **không** `quit Word saving no`. Không có LibreOffice. Viewer xem docx qua file `.preview.md` (text) đặt cạnh docx (`extract_text.py`).
- `build_docx.py` hành vi mặc định: tiêu đề căn giữa; `show_brand` false; `student_line` false trừ exam; `space` 0 (exam: dòng chấm theo điểm); `balance_mcq` true (hoán vị phương án, cân bằng riêng từng mã đề, tránh 3 câu liền); exam mặc định 2 mã `01/02`, chỉ xáo TN, tự luận giữ thứ tự; exam **không in `subtitle`**; nhãn "(nguồn: …)" từ `source_ref`, "(bài bổ sung)" chỉ khi có trộn bài mẫu; cảnh báo `[build]` khi lời giải TN nhắc chữ cái A/B/C/D.
- `rich()` markup: `**đậm**`, `*nghiêng*` chỉ khi không dính chữ; `\*` để in dấu sao thật (ℕ\*).
- `math_verify.py` hiểu số kiểu Việt (`12.000`, `3,5`, `:` là chia); `check` dạng `"a == b"`, `"pt ; x=nghiệm"`, `"a==b and c==d ; a=1 b=2"`.
- `check_docx.py --json` bỏ qua đếm bài với file `*_DAP_AN*`.
- Aggregate script của skill-creator lấy tokens từ `execution_metrics.output_chars` nếu `grading.json.timing` không có `total_tokens`; sau khi grade, chạy đoạn Python chèn `total_tokens` từ `timing.json` vào `grading.json` rồi sửa lại `benchmark.json` (xem cách làm ở iteration-2: `run_summary[cfg].tokens`, `runs[].result.tokens`).
- Cấu trúc workspace mỗi vòng: `iteration-N/eval-<id>-<name>/{eval_metadata.json, with_skill/, without_skill/}`, mỗi config có `eval_metadata.json` + `run-1/{outputs/, timing.json, inspect.json, grading.json}`. Subagent chạy eval nhận: skill path, `--config` trỏ `workspace/calcifer.config.json`, prompt kết bằng "Cứ làm luôn, không cần hỏi lại." để bỏ bước approval.
- Chương trình đã rà theo SGK KNTT: tổng–tỉ/hiệu–tỉ thuộc **lớp 5**, dấu hiệu chia hết **lớp 6**, quy tắc chuyển vế gọi tên ở **lớp 7**, lớp 3 có công thức diện tích HCN/HV. Không còn số phức trong chương trình 2018.
- Memory của phiên trước (Claude Code tài khoản này) nằm ở `~/.claude-work/projects/-Users-howlpendragon-Documents-Day-hoc/memory/` — tài khoản khác không có; nội dung chính đã gom vào mục 3 và 6 của file này.

## 7. Quy trình chạy một vòng eval (đã dùng 3 vòng)

1. Scaffold `iteration-N/eval-<id>-<name>/{with_skill,without_skill}/run-1/outputs/` + `eval_metadata.json` (ở eval dir và trong mỗi config dir) từ `evals/evals.json`; copy file mẫu (`evals/files/BT_Tong_ti.docx`) vào eval dir nếu test cần.
2. Spawn cùng lúc 2 subagent/test (general-purpose): *with_skill* nhận skill path + "pass `--config <workspace>/calcifer.config.json`" + prompt (kết bằng "Cứ làm luôn, không cần hỏi lại."); *without_skill* nhận prompt trần, "python-docx is installed". Yêu cầu lưu docx + JSON + `report.md` vào `outputs/`.
3. Khi mỗi subagent xong, ghi `run-1/timing.json` `{total_tokens, duration_ms, total_duration_seconds}` từ thông báo hoàn tất (chỉ có lúc đó).
4. `python3 evals/inspect_outputs.py <outputs> [--sample evals/files/BT_Tong_ti.docx] > run-1/inspect.json`; tạo `.preview.md` cạnh mỗi docx bằng `extract_text.py`.
5. Spawn grader (opus) mỗi test: đọc `agents/grader.md` của skill-creator, chấm cả 2 run, tự giải lại đáp án, ghi `run-1/grading.json`.
6. Chèn `total_tokens` vào `grading.json.timing`; aggregate; sửa tokens trong `benchmark.json`; thêm `notes`; mở viewer với `--previous-workspace`.
7. Thầy duyệt → `feedback.json` → sửa skill → `bash install.sh --no-deps` → vòng tiếp.

## 8. Nguồn ý tưởng đã hấp thu

- anthropics/k12-teacher-skills: rubric nhị phân CSV, "lỗi thường gặp" theo bộ ba (HS làm gì – vì sao – GV xử lý), phân hóa 3 mức cùng ngữ cảnh chỉ khác hỗ trợ, description dài "đẩy" trigger.
- googlarz/math-skill: map → phương pháp → giải → verify bằng SymPy, chẩn đoán "bước sai đầu tiên", hint ladder. Licence không rõ nên `math_verify.py` viết lại độc lập.
