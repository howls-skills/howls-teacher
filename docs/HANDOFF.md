# HANDOFF — howls-teacher-skills (cập nhật 2026-09-08, phiên 2)

Tài liệu bàn giao để phiên Claude Code khác (tài khoản khác) tiếp tục. Đọc file này trước, sau đó đọc `README.md` và `skills/howls-core/SKILL.md`.

## 1. Trạng thái hiện tại

- **Repo**: `/Users/howlpendragon/Documents/Day_hoc/howls-teacher-skills/` — phiên bản `0.3.0`, đã có git (branch `main`). Phiên 2 đã **đổi tên toàn bộ `calcifer` → `howls`** (skill `howls-core`, module `howls_docx.py`, config `howls.config.json` / `~/.config/howls/`, env `HOWLS_CONFIG`, plugin `howls-teacher@howls-teacher-skills`). Thư mục workspace eval vẫn tên cũ `calcifer-teacher-skills-workspace` (giữ để viewer/iteration cũ không gãy).
- **7 skill** đã hoàn chỉnh trong `skills/`: `howls-core`, `math-knowledge`, `math-mcq`, `math-essay`, `math-worksheet`, `math-lesson-plan`, `math-solver-grader`. `claude plugin validate .` pass; `npx skills add . -l` liệt kê đủ 7.
- **Cài đặt** (quyết định phiên 2): mặc định **scope project** — chạy `bash <repo>/install.sh` từ thư mục dự án (VD `~/Documents/Day_hoc/Toan`) ⇒ copy/npx vào `<dự án>/.claude/skills/` và signature ghi `<dự án>/howls.config.json`; `-g/--global` mới cài `~/.claude/skills` + `~/.config/howls/config.json`. Chạy trong thư mục repo sẽ bị chặn. Phiên 1 từng cài vào `~/.claude-work/skills/` (bản cũ tên calcifer, nên xoá: `rm -rf ~/.claude-work/skills/{calcifer-core,math-*}`). Phiên 2 dùng `~/.claude` (không đặt `CLAUDE_CONFIG_DIR`). Mỗi lần sửa skill phải chạy lại install để cập nhật bản cài.
- **Chưa nhập signature thật**: thầy tự nhập trong thư mục dự án: `python3 <repo>/skills/howls-core/scripts/config.py --init` (ghi `./howls.config.json`; thêm `--global` nếu muốn user-level). Tên GV lấy từ config (VD `GV Nguyễn Văn A`); brand tuỳ thầy, mặc định **không in** trên tài liệu.
- **Eval workspace**: `/Users/howlpendragon/Documents/Day_hoc/calcifer-teacher-skills-workspace/` (ngoài repo). Có `howls.config.json` (và bản cũ `calcifer.config.json`) tạm để chạy eval mà không đụng config thật.

## 2. Kết quả eval đến nay

| Vòng | Test | Có skill | Không skill | Ghi chú |
|---|---|---|---|---|
| 1 | phiếu tổng–tỉ / đề 15' / giáo án + phân hóa | 30/30 | 23/30 | assertion cũ |
| 2 | như trên, assertion viết lại theo feedback thầy | 36/36 | 23/36 | viewer đã xem, feedback đã nhận |
| 3 | đề 15' (eval 1) + đề 45' Toán 8 (eval 3, mới) | 21/21 (eval 1: 9/9, eval 3: 12/12) | 12/21 (6/9, 6/12) | benchmark + viewer đã tạo; thầy đã duyệt: TN ngắn 1 dòng, dòng họ tên dài hơn, thử đề 45' L6 ch.1–2 |
| 4 | eval 1 + eval 3 + đề 45' Toán 6 chương I–II (eval 4, mới) + 2 assertion bố cục | 39/39 (11/11, 14/14, 14/14) | 18/39 (5/11, 7/14, 6/14) | sau sửa feedback vòng 3 + rename howls; viewer đã mở; **thầy chưa duyệt vòng 4** |

**2b. Trigger eval (phiên 2, 2026-09-08)** — `math-worksheet`, harness skill-creator đã vá, `claude-sonnet-5`, 20 câu (12 train / 8 test), 3 lượt/câu:

| Vòng | Train (36 lượt) | Test (24 lượt) | Ghi chú |
|---|---|---|---|
| 1 (description cũ) | 31/36, recall 72%, precision 100% | 22/24 | fail: "từ ảnh đề… làm lại đề chẵn lẻ", "thêm 5 bài tương tự bài 7" |
| 2 (description mới, **đã ghi vào SKILL.md**) | 35/36, recall 94%, precision 100% | 23/24 | loop dừng sớm: all_passed |

Kết quả gốc: `evals/trigger/results/math-worksheet-2026-09-08.json`.

Grader (subagent opus) tự giải lại mọi bài: toán đúng 100% ở mọi lượt; delta đến từ kỷ luật trình bày và quy trình.

## 3. Quyết định của thầy (không được đảo ngược)

1. Engine `.docx` = **python-docx** (không Node). Thư viện `skills/howls-core/scripts/howls_docx.py` port từ `Tin_hoc/_lib/common_docx.py`.
2. Giáo án Toán **chỉ 3 phần**: I. Lý thuyết & dạng toán · II. Bài tập 3 cấp · III. Đáp án. Không timeline, không mục tiêu Bloom, không exit ticket.
3. Signature do thầy tự nhập; tên skill tiếng Anh; module tách để mở rộng môn khác.
4. Feedback vòng 1 (đã làm): phiếu chỉ **1 tiêu đề căn giữa**, không brand, không dòng họ tên (trừ đề kiểm tra); **không chừa dòng trống**; đáp án trắc nghiệm **rải đều A/B/C/D** kể cả câu mẫu (script tự hoán vị phương án, giữ nội dung); đáp án ghi **vị trí ở tài liệu gốc** (`source_ref` → "(nguồn: …)"); workflow **explore → draft → check → approval → artifact → verify**; **tin SGK tuyệt đối**, tài liệu tham khảo phải giải lại; tách skill trắc nghiệm / tự luận; kho kiến thức chia theo cấp (tiểu học/THCS/THPT/ĐH) và mạch (đại số/hình/giải tích/XSTK).
5. Feedback vòng 2 về **đề kiểm tra** (đã làm): 3 loại đề — 15' (chỉ TN, NB–TH, bài vừa học), 45' (TN 16×0,25 = 4đ + TL 6đ, 1–2 chương gần, **câu chặn điểm 10**), định kỳ (format hiện hành, cả kì/nửa kì); **ưu tiên tài liệu tham khảo**, bài tự soạn phải có preview được duyệt; mặc định **2 mã 01 (lẻ) / 02 (chẵn)**, độ khó tương đương; tự luận có **dòng chấm `……`** để làm bài và ghi điểm `Bài 1 (2đ):`; **không ghi tên chương/bài/phạm vi** trên đề; TN có dòng "Chọn chữ cái đứng trước câu trả lời đúng nhất (16 câu × 0,25 điểm = 4 điểm)".

6. Phiên 2 (2026-09-08): đổi tên toàn bộ `calcifer` → `howls`; **cài skill mặc định scope project** (`./.claude/skills`, agent claude-code), `-g` mới user-level; **config mặc định scope project** (`./howls.config.json`), `~/.config/howls/config.json` chỉ là fallback; tên GV/brand luôn lấy từ config, không hard-code.
7. Phiên 2026-09-21 (1.3.0): **thứ tự nguồn bài tập** = tài liệu thầy đưa (giữ nguyên văn) → bài SGK **thay số** → tự soạn (thay cho "ưu tiên tài liệu tham khảo" gộp chung ở mục 5); **đáp án luôn file riêng** `_DAP_AN.docx` cho cả phiếu và giáo án (mục 2: giáo án đầy đủ chỉ còn Phần I + II trong file, đáp án tách ra; mặc định vẫn là giáo án lý thuyết + phiếu riêng từ 1.2.0).

## 4. Việc đang dở / bước tiếp theo

1. **Nhận feedback vòng 4**: viewer đã mở tại http://localhost:3117 (`generate_review.py iteration-4 --previous-workspace iteration-3`). Khi thầy bấm "Submit All Reviews" ⇒ `iteration-4/feedback.json`. Đọc, sửa skill, chạy vòng 5 theo quy trình ở mục 7. Feedback vòng 3 đã xử lý hết (commit `a911f1d`, `b0d09c4`). Grader vòng 4 góp ý eval (xem `notes` trong `iteration-4/benchmark.json`): tách assertion 'cùng bộ câu'/'rải đều'; cân nhắc chấp nhận 'đổi số liệu tương đương' là mã đề hợp lệ; thêm assertion phương án dồn dính. Nếu viewer tắt: chạy lại lệnh dưới.
   ```bash
   SC=~/.claude/plugins/cache/claude-plugins-official/skill-creator/*/skills/skill-creator
   W=~/Documents/Day_hoc/calcifer-teacher-skills-workspace
   python3 $SC/eval-viewer/generate_review.py $W/iteration-4 --skill-name howls-teacher-skills \
     --benchmark $W/iteration-4/benchmark.json --previous-workspace $W/iteration-3 &
   ```
2. **Tối ưu description** `math-worksheet` — **đã xong** (mục 2b). Bộ 20 câu ở `evals/trigger/math-worksheet.json` (thầy đã duyệt, trùng `~/Downloads/eval_set.json`). Phiên 2 đã chạy — kết quả ở mục 2b. Cách chạy (từ một thư mục tạm có `.claude/` để command file tạm không rơi vào `~/.claude/commands`):
   ```bash
   SC=~/.claude/plugins/cache/claude-plugins-official/skill-creator/*/skills/skill-creator
   mkdir -p /tmp/trigger/.claude && cd /tmp/trigger
   cp -R $SC/scripts /tmp/trigger/patched/scripts && patch -d /tmp/trigger/patched -p0 < <repo>/evals/trigger/skill-creator-run_eval.patch
   PYTHONPATH=/tmp/trigger/patched python3 -m scripts.run_loop --eval-set <repo>/evals/trigger/math-worksheet.json \
     --skill-path <repo>/skills/math-worksheet --model claude-sonnet-5 \
     --max-iterations 5 --timeout 150 --num-workers 5 --results-dir /tmp/trigger/results --report none --verbose
   ```
   **Bắt buộc vá harness** (`evals/trigger/skill-creator-run_eval.patch`): `run_eval.py` gốc cho N worker dùng chung `.claude/commands/`, model gọi command của worker khác ⇒ chỉ 1/N lượt được đếm ⇒ recall giả ≈ 17% với 5 worker (đã tái hiện: 5 process cùng gọi `math-worksheet-skill-02286a1f`). Bản vá cho mỗi lượt một project root tạm riêng. **`--timeout 150`** vì máy này có 7 hook SessionStart làm `claude -p` khởi động chậm. Có thể làm tương tự cho `math-lesson-plan`, `math-solver-grader` (cần viết bộ trigger riêng, thầy duyệt câu hỏi trước).
3. **Nhập signature thật** (thầy tự làm) rồi chạy thử một lệnh thật trong Claude Code: "soạn phiếu 10 bài hiệu – tỉ lớp 5".
4. Việc thầy có thể muốn tiếp: bộ skill Tin học dùng lại `howls-core` (`skills/tin-knowledge/`, `skills/tin-worksheet/`), đề định kỳ THPT theo cấu trúc 2025 (đã có reference, chưa có eval), đóng gói `.skill` (`python -m scripts.package_skill <skill-dir>`).

## 5. Bản đồ repo

```
skills/howls-core/      SKILL.md (quy trình 6 bước) · references/{schema,quy-cach-tai-lieu,nguyen-tac-ra-de}.md, rubric-tu-cham.csv (43 tiêu chí)
                           scripts/{config,howls_docx,build_docx,check_docx,extract_text}.py · assets/samples/{worksheet,exam,exam_45p,lesson_plan}.json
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

- Một số subagent bị hook chặn tool `Write` khi ghi `report.md` ⇒ dặn dùng bash heredoc; main session có thể ghi hộ từ tin nhắn.
- **Word trên máy này**: AppleScript chỉ mở được file trong `/private/tmp`; Word đang mở tài liệu của thầy — **không** `quit Word saving no`. Không có LibreOffice. Viewer xem docx qua file `.preview.md` (text) đặt cạnh docx (`extract_text.py`).
- `build_docx.py` hành vi mặc định: tiêu đề căn giữa; `show_brand` false; `student_line` false trừ exam; `space` 0 (exam: dòng chấm theo điểm); `balance_mcq` true (hoán vị phương án, cân bằng riêng từng mã đề, tránh 3 câu liền); exam mặc định 2 mã `01/02`, chỉ xáo TN, tự luận giữ thứ tự; exam **không in `subtitle`**; nhãn "(nguồn: …)" từ `source_ref`, "(bài bổ sung)" chỉ khi có trộn bài mẫu; cảnh báo `[build]` khi lời giải TN nhắc chữ cái A/B/C/D.
- `rich()` markup: `**đậm**`, `*nghiêng*` chỉ khi không dính chữ; `\*` để in dấu sao thật (ℕ\*).
- `math_verify.py` hiểu số kiểu Việt (`12.000`, `3,5`, `:` là chia); `check` dạng `"a == b"`, `"pt ; x=nghiệm"`, `"a==b and c==d ; a=1 b=2"`.
- `check_docx.py --json` bỏ qua đếm bài với file `*_DAP_AN*`.
- Aggregate script của skill-creator lấy tokens từ `execution_metrics.output_chars` nếu `grading.json.timing` không có `total_tokens`; sau khi grade, chạy đoạn Python chèn `total_tokens` từ `timing.json` vào `grading.json` rồi sửa lại `benchmark.json` (xem cách làm ở iteration-2: `run_summary[cfg].tokens`, `runs[].result.tokens`).
- Cấu trúc workspace mỗi vòng: `iteration-N/eval-<id>-<name>/{eval_metadata.json, with_skill/, without_skill/}`, mỗi config có `eval_metadata.json` + `run-1/{outputs/, timing.json, inspect.json, grading.json}`. Subagent chạy eval nhận: skill path, `--config` trỏ `workspace/howls.config.json`, prompt kết bằng "Cứ làm luôn, không cần hỏi lại." để bỏ bước approval.
- Chương trình đã rà theo SGK KNTT: tổng–tỉ/hiệu–tỉ thuộc **lớp 5**, dấu hiệu chia hết **lớp 6**, quy tắc chuyển vế gọi tên ở **lớp 7**, lớp 3 có công thức diện tích HCN/HV. Không còn số phức trong chương trình 2018.
- **Bẫy trigger eval**: khi tài khoản chạm "session limit" (`claude -p` trả về text "You've hit your session limit · resets …"), harness `run_eval.py` đếm là *không trigger* ⇒ recall giả (0–17%), precision vẫn 100%. Dấu hiệu: Train chạy nhanh bất thường (~20s/câu) và recall thấp dù description tốt. Kiểm tra bằng `claude -p "ok" --model claude-sonnet-5` trước khi chạy loop; chờ reset rồi chạy lại từ đầu.
- Memory của phiên trước (Claude Code tài khoản này) nằm ở `~/.claude-work/projects/-Users-howlpendragon-Documents-Day-hoc/memory/` — tài khoản khác không có; nội dung chính đã gom vào mục 3 và 6 của file này.

## 7. Quy trình chạy một vòng eval (đã dùng 3 vòng)

1. Scaffold `iteration-N/eval-<id>-<name>/{with_skill,without_skill}/run-1/outputs/` + `eval_metadata.json` (ở eval dir và trong mỗi config dir) từ `evals/evals.json`; copy file mẫu (`evals/files/BT_Tong_ti.docx`) vào eval dir nếu test cần.
2. Spawn cùng lúc 2 subagent/test (general-purpose): *with_skill* nhận skill path + "pass `--config <workspace>/howls.config.json`" + prompt (kết bằng "Cứ làm luôn, không cần hỏi lại."); *without_skill* nhận prompt trần, "python-docx is installed". Yêu cầu lưu docx + JSON + `report.md` vào `outputs/`.
3. Khi mỗi subagent xong, ghi `run-1/timing.json` `{total_tokens, duration_ms, total_duration_seconds}`. Subagent có tên (`name`) không báo usage ⇒ vòng 4 tính từ transcript `~/.claude/projects/<slug>/<session>/subagents/agent-a<name>-*.jsonl`: tokens = Σ(input + output + cache_creation), thời lượng = khoảng timestamp đầu–cuối (bỏ gap > 10 phút nếu chờ session limit). Subagent bị 'session limit' ⇒ SendMessage 'tiếp tục' sau giờ reset, nó chạy tiếp từ transcript.
4. `python3 evals/inspect_outputs.py <outputs> [--sample evals/files/BT_Tong_ti.docx] > run-1/inspect.json`; tạo `.preview.md` cạnh mỗi docx bằng `extract_text.py`. `inspect.json` có thêm `mcq_tables_1x4/2x2` (bố cục TN) và `student_line`.
5. Spawn grader (opus) mỗi test: đọc `agents/grader.md` của skill-creator, chấm cả 2 run, tự giải lại đáp án, ghi `run-1/grading.json`.
6. Grader chép `timing.json` vào `grading.json.timing`; aggregate (`aggregate_benchmark.py <iteration-dir> --skill-name howls-teacher-skills`) — script vẫn lấy `output_chars` làm tokens ⇒ ghi đè `runs[].result.tokens` + `run_summary[cfg].tokens` từ `timing.json`, sửa dòng Tokens trong `benchmark.md`, thêm `notes`; mở viewer với `--previous-workspace`.
7. Thầy duyệt → `feedback.json` → sửa skill → `bash install.sh --no-deps` → vòng tiếp.

## 8. Nguồn ý tưởng đã hấp thu

- anthropics/k12-teacher-skills: rubric nhị phân CSV, "lỗi thường gặp" theo bộ ba (HS làm gì – vì sao – GV xử lý), phân hóa 3 mức cùng ngữ cảnh chỉ khác hỗ trợ, description dài "đẩy" trigger.
- googlarz/math-skill: map → phương pháp → giải → verify bằng SymPy, chẩn đoán "bước sai đầu tiên", hint ladder. Licence không rõ nên `math_verify.py` viết lại độc lập.
