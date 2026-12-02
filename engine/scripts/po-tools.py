#!/usr/bin/env python3
"""Công cụ dòng lệnh của PO-Workflow (theo AWS AI-DLC). Chỉ dùng thư viện chuẩn, chạy được với Python 3.9.

<intent> là đường dẫn thư mục intent, hoặc chỉ tên thư mục trong intents/.
Danh sách stage, thư mục, template và checklist đọc từ bảng metadata của engine/stages/*.md;
thứ tự và mã stage đọc từ engine/protocol/profiles.md. Quy ước mã ở engine/standards/id-conventions.md,
quy tắc bàn giao ở engine/standards/handoff-rules.md, quyết định ở engine/standards/adr/0005-story-la-dau-vao-cua-aws.md.

Theo dõi và kiểm:
  po-tools.py status  [intents-root]
      Bảng trạng thái mọi intent và mười kiểm tra lệch giữa state.md và đĩa, gồm mã tính năng
      trùng giữa hai intent, cộng độ tươi của nguồn sống trong domain.md mục 2.
      Mặc định intents-root là <repo>/intents.
  po-tools.py next    <intent>
      Stage cần làm tiếp, dòng tiến độ, số câu hỏi còn trống và số câu chặn còn trống.
  po-tools.py check   <intent> <stage-slug> [--strict]
      Kiểm máy artifact của stage: heading bắt buộc, thẻ nguồn, [Qn] và [DECn] có thật; questions file có bảng
      Độ phủ đủ chủ đề và mọi câu đã có câu trả lời; chữ mẫu còn sót; mã có ở bản đã duyệt mà bản này không còn,
      story đổi tên hẳn so với bản đã duyệt. Với stories.md còn kiểm: bảng Danh sách story khớp các mục ## ST<n>,
      brief đủ mười mục, rule mới trích đúng nguyên văn, mã O, S lọt vào brief, phụ thuộc hai chiều, dấu hiệu
      story quá lớn T2, T3, T9. Mã thoát 0; --strict trả 1 khi có cảnh báo.
  po-tools.py trace   <intent> [--write]
      Truy vết mục tiêu O, hạng mục In scope S, story ST từ intent-statement.md, scope-document.md và stories.md;
      rule mới BR có story gốc đứng trước mọi story dùng nó. Mã thoát 0 là đạt, 1 là có GAP hoặc ORPHAN,
      2 là không đọc được. --write ghi inception/story-breakdown/traceability.md và
      verification/phase-check-inception.md.
  po-tools.py dor     <intent> [--story ST2]
      Điều kiện sẵn sàng của từng story: stories.md đã duyệt, brief đủ mười mục, không còn ❓PO, không còn
      câu hỏi chặn, rule mới trích đúng, story phụ thuộc đã đạt. Mã thoát 0 khi mọi story đạt, 1 khi có story
      chưa đạt, 2 khi chưa có stories.md, mã tính năng, hoặc bảng không khớp các brief.
  po-tools.py replay  <intent>
      In bản bàn giao intent cho PO khác: tóm tắt, dòng thời gian, quyết định, CR, review,
      số story theo trạng thái, câu chặn còn mở, nơi đăng bản đọc nếu có. Không ghi gì.

Ghi chép:
  po-tools.py feature-id [--next] [--assign <intent>] [--dry-run]
      Mã tính năng <code>-F<NNN>, code lấy từ frontmatter domain/domain.md. --next (mặc định) in mã
      kế tiếp: số lớn nhất trong feature của intents/*/intent.md cùng code, cộng một. --assign ghi
      feature vào frontmatter intent.md, ngay sau khoá intent, rồi in mã; intent đã có mã thì từ chối.
      --dry-run chỉ in.
  po-tools.py stories <intent> [--write] [--story ST2]
      Bảng story từ stories.md: mã <tính năng>-ST<n>, tên, ưu tiên, phụ thuộc, điều kiện sẵn sàng, mã issue Jira.
      --write, chỉ khi stories.md đã duyệt: ghi stories/<tính năng>-ST<n>.md cho mỗi story, là Story Brief làm
      đầu vào cho một intent AWS AI-DLC, mã đầy đủ; và stories/story-list-v<version>.csv theo mẫu import CSV của
      Jira (Project key, Project name, Project type, Issue Type, Summary, Priority, Description, Epic Link,
      2 cột Labels, Comment). So với bản CSV trước thì in story đổi, mới, bỏ.
  po-tools.py jira-sync <intent> [--remote <file>] [--overwrite <mã story>] | --record <file> --words "<lời PO>"
      Kế hoạch đẩy story lên Jira qua MCP: so với stories/jira-map.json để biết story nào tạo, cập nhật, giữ
      nguyên, gắn nhãn removed-from-stories; story chưa đạt điều kiện sẵn sàng mang nhãn not-ready. Ghi
      stories/jira-plan.json. --remote đối chiếu bản trên Jira, báo issue đã sửa tay. --record ghi kết quả
      đẩy vào jira-map.json và một DEC, cần lời PO trong 3 lượt gần nhất. Script không gọi Jira.
  po-tools.py review-start <intent> <stage-slug>
      Trước khi gọi AI Reviewer: ghi dấu artifact vào reviews/review-<slug>-NN.digest. approve so dấu này để biết
      review còn ứng với bản hiện tại không.
  po-tools.py approve <intent> <stage-slug> --words "<lời PO>" [--who <tên>] [--version X.Y] [--dry-run]
                      [--accept-warnings "<lời PO>"] [--accept-review-gap "<lời PO>"]
                      [--accept-items "<mã>,<mã>" --item-words "<lời PO nêu từng mã>"]
      Ghi một lần duyệt: version, status, approved_at ở frontmatter; chụp archive; thêm DEC;
      cập nhật state.md; in dòng tiến độ. Chỉ chạy khi stage đang [?], và khi:
      - lời PO có nguyên văn trong sổ lượt người .po/turns.jsonl, ghi sau lần sửa artifact cuối;
        PO tự gõ lệnh trong terminal thì không cần sổ;
      - không còn câu chặn chưa trả lời; ở 2.4 trace không còn GAP, ORPHAN; mã có ở bản đã duyệt
        trước không biến mất. Từng mục còn lại chỉ qua khi PO quyết riêng: --accept-items liệt kê mã,
        --item-words là lời PO có nêu từng mã;
      - kiểm máy không còn cảnh báo, hoặc PO chấp nhận bằng --accept-warnings;
      - stage bật AI Reviewer thì lần review mới nhất ứng với đúng bản hiện tại, hoặc PO chấp nhận
        bằng --accept-review-gap. Lời chấp nhận cũng phải có trong sổ và được ghi vào DEC.
      --dry-run kiểm như thật, chỉ in, không ghi.
  po-tools.py skip <intent> <stage-slug> --words "<lời PO>" --reason "<lý do>"
      Bỏ qua stage chưa làm hoặc đang làm: [S] kèm lý do, thêm DEC. Lời PO phải nằm trong 3 lượt gần nhất.
      Stage có Execution conditional mà điều kiện không xảy ra: bỏ --words, AI ghi kèm lý do.
  po-tools.py profile <intent> <M|L> --words "<lời PO>" --reason "<lý do>"
      Đổi profile: stage của profile mới chưa có thì thêm [ ], stage ngoài profile chưa làm thì thành [S].
  po-tools.py switch <intent> <reviewer|summary|learnings> <on|off> --words "<lời PO>"
      Bật, tắt nghi thức cho intent này, ghi ở dòng Switches của state.md.
  po-tools.py cr <intent> <CRn> <nhan|hoan|bac|dong> --words "<lời PO>" [--reopen <stage>[,<stage>]]
      Quyết định của PO về change request. nhan: mở lại stage đã duyệt thành [R], ghi Open CR. dong: chỉ khi
      các stage mở lại đã duyệt lại. Hook không cho AI tự đổi trạng thái CR, Open CR hay mở lại stage.
  po-tools.py reopen <intent> <stage-slug> --words "<lời PO>" --reason "<lý do>"
      Ghi nhầm Approve: đưa stage [x] về [?], thêm DEC; bản chụp archive giữ nguyên.
  po-tools.py archive <intent> <stage-slug> <artifact> [--label <nhãn>]
      Chép artifact vào archive/<slug>/<tên>-v<version>-<YYYYMMDD>.md, hoặc
      <tên>-<nhãn>-<YYYYMMDD>.md khi có --label. Từ chối ghi đè.
  po-tools.py index   [--write]
      Bảng story cho phía phát triển, mỗi story một dòng: tên, bản danh sách story, story phải merge trước,
      điều kiện sẵn sàng, mã issue Jira, file brief, tag git. --write ghi intents/INDEX.md.

Engine:
  po-tools.py doctor
      Kiểm môi trường và repo, gồm mã tính năng trùng, độ dài sprint trong domain.md và intent có danh sách
      story chưa có mã. Mã thoát 1 khi có Lỗi.
  po-tools.py manifest [--write]
      sha256 của mọi file engine. --write ghi engine/MANIFEST.txt.
  po-tools.py engine-check [--strict]
      So file engine hiện tại với engine/MANIFEST.txt. Mã thoát 1 khi có file bị sửa hoặc mất;
      --strict coi cả file mới chưa ghi vào manifest là lỗi, dùng trong CI.
  po-tools.py selftest
      Chạy các ca trong engine/tests/fixtures/*/expected.txt, mỗi fixture trên một gốc dữ liệu tạm gồm
      domain mẫu ở engine/tests/root và ngày cố định. Kiểm thêm: cấu trúc file stage, mọi lệnh đều có ca
      (trừ UNTESTED), tài liệu chỉ nhắc lệnh và đường dẫn có thật, VERSION khớp CHANGELOG và MANIFEST.
"""
import datetime
import difflib
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

SCRIPT = Path(__file__).resolve()
REPO = SCRIPT.parents[2]
# Gốc dữ liệu: domain/, intents/, memory/, .po/. Mặc định là repo; selftest đặt PO_TOOLS_ROOT sang thư mục tạm
# để mỗi fixture chạy trên domain riêng, không phụ thuộc domain đang cài.
ROOT = Path(os.environ["PO_TOOLS_ROOT"]).resolve() if os.environ.get("PO_TOOLS_ROOT") else REPO
DATA_DIRS = ("domain/", "intents/", "memory/", ".po/")
INTENTS = ROOT / "intents"
STAGES_DIR = REPO / "engine" / "stages"
PROFILES_MD = REPO / "engine" / "protocol" / "profiles.md"
DOMAIN_MD = ROOT / "domain" / "domain.md"
TURNS = ROOT / ".po" / "turns.jsonl"
TESTS = REPO / "engine" / "tests"
FIXTURES = TESTS / "fixtures"
TEST_ROOT = TESTS / "root"
TEST_TODAY = "2026-10-20"
MANIFEST = REPO / "engine" / "MANIFEST.txt"



def data_path(t):
    """Đường dẫn trong file engine: domain/, intents/, memory/ tính từ gốc dữ liệu, còn lại tính từ repo."""
    return (ROOT if str(t).startswith(DATA_DIRS) else REPO) / t


def show(p):
    """Đường dẫn để in: tương đối với gốc dữ liệu nếu nằm trong đó, không thì với repo."""
    p = Path(p)
    for base in (ROOT, REPO):
        try:
            return p.resolve().relative_to(base.resolve()).as_posix()
        except ValueError:
            continue
    return str(p)


def today():
    """Ngày hiện tại; PO_TOOLS_TODAY=YYYY-MM-DD cố định ngày khi kiểm thử."""
    v = os.environ.get("PO_TOOLS_TODAY", "")
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", v.strip())
    return datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else datetime.date.today()


def now():
    if os.environ.get("PO_TOOLS_TODAY"):
        return datetime.datetime.combine(today(), datetime.time(9, 0))
    return datetime.datetime.now()


# Dự phòng, chỉ dùng khi không đọc được engine/stages/*.md.
# (mã, slug, tên, phase, thư mục, artifact chính, file câu hỏi)
FALLBACK_STAGES = [
    ("1.1", "intent-capture", "Intent Capture & Framing", "ideation", "ideation/intent-capture", "intent-statement.md", "intent-capture-questions.md"),
    ("1.2", "market-research", "Market Research", "ideation", "ideation/market-research", "competitive-analysis.md", "market-research-questions.md"),
    ("1.4", "scope-definition", "Scope Definition", "ideation", "ideation/scope-definition", "scope-document.md", "scope-definition-questions.md"),
    ("1.7", "approval-handoff", "Approval & Handoff", "ideation", "ideation/approval-handoff", "initiative-brief.md", "approval-handoff-questions.md"),
    ("2.31", "impact-analysis", "Impact Analysis", "inception", "inception/impact-analysis", "impact-matrix.md", "impact-analysis-questions.md"),
    ("2.32", "solution-options", "Solution Options", "inception", "inception/solution-options", "solution-options.md", "solution-options-questions.md"),
    ("2.4", "story-breakdown", "Story Breakdown", "inception", "inception/story-breakdown", "stories.md", "story-breakdown-questions.md"),
]

INTERNAL = ("intent-statement", "scope-document", "impact-matrix", "solution-options", "competitive-analysis", "related-features-map")
HANDOFF = ("initiative-brief", "stories")
STALE_DAYS = 30

STAGE_LINE = re.compile(r"^- \[(.)\] (\S+) (\S+)(.*)$")
HEAD_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
SEP_CELL = re.compile(r"^\s*:?-{2,}:?\s*$")
TAG_RE = re.compile(r"\[(desc|Q\d+|\d+\.\d+\s+Q\d+|\d+\.\d+|KB-[^\]\n]+|DEC\d+|assumption|suy ra|scope)\]", re.I)
PLACEHOLDER_RE = re.compile(r"<([^\s<>][^<>\n]{1,79})>")
HTML_TAGS = {"a", "abbr", "b", "blockquote", "br", "center", "code", "del", "details", "div", "em", "figcaption",
             "figure", "font", "h1", "h2", "h3", "h4", "h5", "h6", "hr", "i", "iframe", "img", "ins", "kbd", "li",
             "mark", "ol", "p", "picture", "pre", "s", "small", "source", "span", "strong", "sub", "summary", "sup",
             "table", "tbody", "td", "th", "thead", "tr", "u", "ul", "video"}
EMPTY = ("", "-", "—", "–", "none")
NONE_VALUES = ("không có", "không", "none", "chưa có", "-", "—", "n/a", "không áp dụng")
WORD_STATE = {"-": "đang làm", "?": "chờ duyệt", "R": "đang sửa", " ": "chưa bắt đầu", "x": "đã duyệt", "S": "bỏ qua"}


# ================================================================ tiện ích chung
def read(path):
    try:
        return Path(path).read_text(encoding="utf-8")
    except (FileNotFoundError, NotADirectoryError, IsADirectoryError, UnicodeDecodeError, PermissionError):
        return None


def write(path, text):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(text, encoding="utf-8")


def rel(p, base):
    try:
        return Path(p).resolve().relative_to(Path(base).resolve()).as_posix()
    except ValueError:
        return str(p)


def clean(s):
    s = (s or "").replace("\\|", "|")
    s = re.sub(r"[`*~]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def snippet(text, n=70):
    t = clean(text)
    return '"%s"' % (t[:n] + ("..." if len(t) > n else ""))


def esc(s):
    return (s or "").replace("|", "\\|").replace("\n", " ")


def fm_bounds(lines):
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return (0, i)
    return None


def body_start(lines):
    b = fm_bounds(lines)
    return b[1] + 1 if b else 0


def frontmatter(text):
    fm = {}
    if not text:
        return fm
    lines = text.splitlines()
    b = fm_bounds(lines)
    if not b:
        return fm
    for ln in lines[1:b[1]]:
        if ":" in ln:
            k, v = ln.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm


def set_frontmatter(text, updates):
    """Đặt các khoá ở frontmatter, giữ khoá khác và thứ tự; thêm khoá thiếu vào cuối."""
    lines = text.splitlines()
    b = fm_bounds(lines)
    if not b:
        lines = ["---"] + ["%s: %s" % kv for kv in updates] + ["---"] + lines
    else:
        done = set()
        for i in range(1, b[1]):
            if ":" not in lines[i]:
                continue
            k = lines[i].split(":", 1)[0].strip()
            for uk, uv in updates:
                if k == uk and uk not in done:
                    lines[i] = "%s: %s" % (uk, uv)
                    done.add(uk)
        add = ["%s: %s" % (k, v) for k, v in updates if k not in done]
        lines = lines[:b[1]] + add + lines[b[1]:]
    return "\n".join(lines) + "\n"


def norm_body(text):
    lines = (text or "").splitlines()
    return "\n".join(ln.rstrip() for ln in lines[body_start(lines):]).strip()


def ver_tuple(v):
    v = (v or "").strip().lstrip("vV")
    m = re.match(r"(\d+(?:\.\d+)*)", v)
    return tuple(int(x) for x in m.group(1).split(".")) if m else None


def fmt_ver(t):
    return ".".join(str(x) for x in t)


def code_key(code):
    """Khoá sắp xếp mã: mã stage 2.31 đứng trước 2.4 (số sau dấu chấm so như chữ, theo cách đánh số chèn của repo);
    mã có tiền tố như S2, S10, ST3 so theo tiền tố rồi theo số."""
    m = re.match(r"\s*([A-Za-z]*)(\d+)(?:\.(\d+))?", str(code or ""))
    if not m:
        return ("~", 0, str(code or ""))
    return (m.group(1), int(m.group(2)), m.group(3) or "")


def parse_date(txt):
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", txt or "")
    try:
        if m:
            return datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        m = re.search(r"(\d{1,2})/(\d{1,2})/(\d{4})", txt or "")
        if m:
            return datetime.date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
    except ValueError:
        return None
    return None


def git(*args):
    try:
        r = subprocess.run(["git", "-c", "core.quotepath=false"] + list(args), cwd=str(REPO),
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return r.returncode, r.stdout.decode("utf-8", "replace")
    except OSError:
        return 127, ""


def git_user():
    rc, out = git("config", "--get", "user.name")
    return out.strip() if rc == 0 else ""


def md_table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    for r in rows:
        out.append("| " + " | ".join(esc(str(c)) for c in r) + " |")
    return "\n".join(out)


def parse_opts(args, flags=(), opts=()):
    pos, kv = [], {}
    i = 0
    while i < len(args):
        a = args[i]
        if "=" in a and a.split("=", 1)[0] in opts:
            k, v = a.split("=", 1)
            kv[k] = v
        elif a in opts:
            if i + 1 >= len(args):
                raise ValueError("thiếu giá trị sau %s" % a)
            kv[a] = args[i + 1]
            i += 1
        elif a in flags:
            kv[a] = True
        else:
            pos.append(a)
        i += 1
    return pos, kv


# ================================================================ bảng và heading
def split_cells(line):
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", s)]


def is_sep_row(cells):
    return bool(cells) and any(SEP_CELL.match(c) for c in cells) and all(SEP_CELL.match(c) or c == "" for c in cells)


def table_rows(text):
    rows = []
    for ln in (text or "").splitlines():
        s = ln.strip()
        if not s.startswith("|"):
            continue
        cells = split_cells(s)
        if all(SEP_CELL.match(c) or c == "" for c in cells):
            continue
        rows.append(cells)
    return rows


def parse_tables(lines, start=0, end=None):
    end = len(lines) if end is None else min(end, len(lines))
    out, i, fence = [], start, False
    while i < end:
        s = lines[i].strip()
        if s.startswith("```") or s.startswith("~~~"):
            fence = not fence
            i += 1
            continue
        if fence or not s.startswith("|"):
            i += 1
            continue
        j = i
        while j < end and lines[j].strip().startswith("|"):
            j += 1
        group = [(k, split_cells(lines[k])) for k in range(i, j)]
        if len(group) >= 2 and is_sep_row(group[1][1]):
            header, hline, data = group[0][1], group[0][0], group[2:]
        else:
            header, hline, data = [], None, group
        rows = [(c, k) for k, c in data if not is_sep_row(c)]
        out.append({"header": header, "hline": hline, "rows": rows, "start": i, "end": j})
        i = j
    return out


def col(header, *keys):
    for idx, h in enumerate(header):
        hl = clean(h).lower()
        if any(k.lower() in hl for k in keys):
            return idx
    return None


def cell(cells, idx):
    return cells[idx].strip() if idx is not None and 0 <= idx < len(cells) else ""


def headings(lines, start=0):
    out, fence = [], False
    for i in range(start, len(lines)):
        st = lines[i].strip()
        if st.startswith("```") or st.startswith("~~~"):
            fence = not fence
            continue
        if fence:
            continue
        m = HEAD_RE.match(lines[i])
        if m:
            out.append((i, len(m.group(1)), m.group(2).strip()))
    return out


def section_lines(lines, pred, start=0):
    """(đầu, cuối) của mục đầu tiên có heading thoả pred, tới heading cùng cấp hoặc cao hơn."""
    hs = headings(lines, start)
    for k, (i, lvl, txt) in enumerate(hs):
        if pred(clean(txt)):
            end = len(lines)
            for (j, l2, _) in hs[k + 1:]:
                if l2 <= lvl:
                    end = j
                    break
            return (i, end)
    return None


def section(text, heading):
    """Phần văn bản dưới heading (khớp đầu dòng, không phân biệt cấp) tới heading kế."""
    if text is None:
        return ""
    m = re.search(r"^#+\s*" + re.escape(heading) + r"\b.*$", text, re.M)
    if not m:
        return ""
    rest = text[m.end():]
    nxt = re.search(r"^#+\s", rest, re.M)
    return rest[: nxt.start()] if nxt else rest


def first_id(text, rx):
    n = clean(text)
    if not n:
        return None
    tok = n.split()[0].strip(":,;()[]").rstrip(".")
    return tok if rx.fullmatch(tok) else None


def backticks(s):
    return [t.strip() for t in re.findall(r"`([^`]+)`", s or "")]


def strip_inline_code(s):
    return re.sub(r"`[^`]*`", "", s)


# ================================================================ danh sách stage
class Stage(object):
    def __init__(self):
        self.code = ""
        self.name = ""
        self.slug = ""
        self.phase = ""
        self.dir = ""
        self.artifacts = []
        self.main = ""
        self.questions = ""
        self.templates = []
        self.checklist = []
        self.knowledge = []
        self.reviewer = ""
        self.profiles = ""
        self.aws_diff = None
        self.has_dir_row = False
        self.file = None
        self.meta = {}
        self.problems = []


class StageSet(object):
    def __init__(self, items, warnings, notes, reviewers, source):
        self.list = items
        self.by_slug = dict((s.slug, s) for s in items)
        self.by_code = dict((s.code, s) for s in items)
        self.warnings = warnings
        self.notes = notes
        self.reviewers = reviewers
        self.source = source

    def artifact_map(self):
        m = {}
        for s in self.list:
            for a in s.artifacts:
                m.setdefault(Path(a).stem, (s, "%s/%s" % (s.dir, a)))
        return m

    def name(self, slug):
        s = self.by_slug.get(slug)
        return s.name if s else slug


def parse_stage_file(path):
    text = read(path) or ""
    lines = text.splitlines()
    st = Stage()
    st.file = path
    h1 = next((l for l in lines if l.startswith("# ")), "")
    m = re.match(r"#\s+(\d+(?:\.\d+)?)\s+(.+)$", h1)
    if m:
        st.code, st.name = m.group(1), m.group(2).strip()
    stop = next((i for i, l in enumerate(lines) if l.startswith("## ")), len(lines))
    meta = {}
    for t in parse_tables(lines, 0, stop)[:1]:
        for cells, _ in [(t["header"], None)] + t["rows"]:
            if len(cells) >= 2 and clean(cells[0]):
                meta[clean(cells[0])] = cells[1].strip()
    st.meta = meta
    if not meta:
        st.problems.append("không có bảng metadata ngay dưới tiêu đề")
    m = re.match(r"(\d+(?:\.\d+)?)\s+(.+)$", clean(meta.get("Stage", "")))
    if m:
        st.code, st.name = m.group(1), m.group(2).strip()
    if not st.code:
        st.problems.append("không đọc được mã stage")
    st.slug = clean(meta.get("Slug", "")) or path.stem
    if st.slug != path.stem:
        st.problems.append("Slug '%s' khác tên file" % st.slug)
    st.phase = clean(meta.get("Phase", "")).lower()
    tokens = backticks(meta.get("Produces", ""))
    if "Thư mục" in meta:
        mm = re.search(r"[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*", clean(meta["Thư mục"]))
        if mm:
            st.dir = mm.group(0).strip("/")
            st.has_dir_row = True
    if not st.dir:
        first = next((t for t in tokens if "/" in t), None)
        if first:
            st.dir = first.rsplit("/", 1)[0]
        else:
            st.problems.append("không suy được thư mục: thiếu dòng Thư mục và Produces không có đường dẫn")
    for tok in tokens:
        name = tok
        if "/" in tok:
            parent, name = tok.rsplit("/", 1)
            if parent != st.dir:
                continue
        if name.endswith("questions.md"):
            st.questions = st.questions or name
        elif name.endswith(".md") and name not in st.artifacts:
            st.artifacts.append(name)
    override = clean(meta.get("Artifact chính", ""))
    if override:
        st.main = override.split()[0]
        if st.main not in st.artifacts:
            st.artifacts.append(st.main)
    else:
        cands = [a for a in st.artifacts if a != "traceability.md"] or st.artifacts
        st.main = cands[-1] if cands else ""
    if not st.main:
        st.problems.append("không đọc được artifact chính từ Produces")
    st.questions = st.questions or (st.slug + "-questions.md")
    st.templates = backticks(meta.get("Template", ""))
    st.checklist = backticks(meta.get("Checklist", ""))
    st.knowledge = backticks(meta.get("Knowledge", ""))
    st.reviewer = clean(meta.get("Reviewer", ""))
    st.profiles = clean(meta.get("Profiles", ""))
    st.aws_diff = meta.get("Lệch so với AWS")
    return st


def parse_profiles():
    lines = (read(PROFILES_MD) or "").splitlines()
    order, reviewers = [], {}
    rng = section_lines(lines, lambda t: t.lower().startswith("danh sách stage"))
    if rng:
        for t in parse_tables(lines, rng[0], rng[1]):
            for cells, _ in t["rows"]:
                c = clean(cell(cells, 0))
                if re.fullmatch(r"\d+(?:\.\d+)?", c) and c not in order:
                    order.append(c)
    for t in parse_tables(lines):
        pc, rc = col(t["header"], "Profile"), col(t["header"], "Reviewer")
        if pc is None or rc is None:
            continue
        for cells, _ in t["rows"]:
            p = clean(cell(cells, pc))
            if p:
                reviewers[p] = re.findall(r"\d+\.\d+", cell(cells, rc))
    return order, reviewers


def fallback_stage(row):
    code, slug, name, phase, d, main, q = row
    s = Stage()
    s.code, s.slug, s.name, s.phase, s.dir, s.main, s.questions = code, slug, name, phase, d, main, q
    s.artifacts = [main]
    return s


def load_stages():
    warnings, notes, parsed = [], [], []
    order, reviewers = parse_profiles()
    if not order:
        notes.append("Không đọc được bảng 'Danh sách stage' trong profiles.md, xếp stage theo mã.")
    for f in sorted(STAGES_DIR.glob("*.md")):
        try:
            st = parse_stage_file(f)
        except Exception as e:  # file hỏng không được làm sập công cụ
            warnings.append("%s: lỗi khi đọc (%s)" % (f.name, e))
            continue
        if not st.has_dir_row and st.dir:
            notes.append("%s chưa có dòng Thư mục, suy từ Produces: %s" % (f.name, st.dir))
        if st.code and st.slug and st.dir and st.main:
            if st.problems:
                notes.append("%s: %s" % (f.name, "; ".join(st.problems)))
            parsed.append(st)
        else:
            warnings.append("%s: %s" % (f.name, "; ".join(st.problems) or "thiếu thông tin"))
    fb = [fallback_stage(r) for r in FALLBACK_STAGES]
    if not parsed:
        warnings.append("Không đọc được file stage nào trong engine/stages, dùng danh sách dự phòng trong script.")
        return StageSet(fb, warnings, notes, reviewers, "fallback")
    have = set(s.slug for s in parsed)
    for s in fb:
        if s.slug not in have and (STAGES_DIR / (s.slug + ".md")).exists():
            warnings.append("Dùng thông tin dự phòng cho %s vì file stage không đọc được." % s.slug)
            parsed.append(s)
    parsed.sort(key=lambda s: (order.index(s.code) if s.code in order else 1000, code_key(s.code)))
    return StageSet(parsed, warnings, notes, reviewers, "stages")


_STAGES = []


def stages():
    if not _STAGES:
        S = load_stages()
        for w in S.warnings:
            sys.stderr.write("Cảnh báo: %s\n" % w)
        _STAGES.append(S)
    return _STAGES[0]


# ================================================================ intent, state, câu hỏi
def resolve_intent(arg):
    p = Path(arg)
    if p.exists():
        return p
    q = INTENTS / arg
    return q if q.exists() else p


class State(object):
    pass


def load_state(intent):
    path = Path(intent) / "state.md"
    text = read(path)
    if text is None:
        return None
    s = State()
    s.path, s.text, s.lines, s.fm = path, text, text.splitlines(), frontmatter(text)
    s.stages, phase = [], ""
    for i, ln in enumerate(s.lines):
        h = re.match(r"^###\s+(\w+)", ln)
        if h:
            phase = h.group(1).lower()
        m = STAGE_LINE.match(ln)
        if m:
            s.stages.append({"mark": m.group(1), "code": m.group(2), "slug": m.group(3), "rest": m.group(4),
                             "line": i, "phase": phase})
    s.current = {}
    rng = section_lines(s.lines, lambda t: t.lower() == "current")
    if rng:
        for t in parse_tables(s.lines, rng[0], rng[1]):
            for cells, k in [(t["header"], t["hline"])] + t["rows"]:
                if len(cells) >= 2 and clean(cells[0]):
                    s.current[clean(cells[0])] = (cells[1], k)
    s.versions, s.versions_header = {}, []
    rng = section_lines(s.lines, lambda t: t.lower() == "versions")
    if rng:
        for t in parse_tables(s.lines, rng[0], rng[1])[:1]:
            s.versions_header = t["header"]
            for cells, k in t["rows"]:
                if cells and clean(cells[0]) and clean(cells[0]) != "Artifact":
                    s.versions[clean(cells[0])] = (cells, k)
    s.log = []
    rng = section_lines(s.lines, lambda t: t.lower() == "log")
    if rng:
        s.log = [(k, s.lines[k][2:].strip()) for k in range(rng[0] + 1, rng[1]) if s.lines[k].startswith("- ")]
    return s


def entry_phase(e):
    st = stages().by_slug.get(e["slug"])
    return (st.phase if st and st.phase else e["phase"]) or "?"


def entry_label(e):
    return "%s %s" % (e["code"], stages().name(e["slug"]))


def progress_line(entries, focus, nxt):
    active = [e for e in entries if e["mark"] != "S"]
    done = sum(1 for e in active if e["mark"] == "x")
    ph = entry_phase(focus) if focus else ""
    in_ph = [e for e in active if entry_phase(e) == ph]
    dph = sum(1 for e in in_ph if e["mark"] == "x")
    return "Progress: %d/%d | %s %d/%d · Next: %s" % (done, len(active), ph.upper(), dph, len(in_ph),
                                                      entry_label(nxt) if nxt else "không còn stage nào")


def legacy_pointer(intent, rest):
    m = re.search(r"v1:\s*([^\s·,]+)", rest or "")
    return (Path(intent) / m.group(1)) if m else None


def parse_questions(text):
    """(danh sách câu, theo_định_dạng_mới). Mỗi câu: id, dòng, chặn, đã trả lời, tiêu đề."""
    if text is None:
        return [], True
    lines = text.splitlines()
    qs, cur = [], None
    for i, ln in enumerate(lines):
        if ln.startswith("## "):
            cur = None
            m = re.match(r"^##\s+(Q\d+)\b", ln)
            if m:
                cur = {"id": m.group(1), "line": i + 1, "blocking": False, "answered": False,
                       "has_answer": False, "title": ln[3:].strip()}
                qs.append(cur)
            continue
        if cur is None:
            continue
        s = ln.strip()
        if re.match(r"^Chặn:\s*có\b", s, re.I):
            cur["blocking"] = True
        a = re.match(r"^\[Answer\]:(.*)$", s)
        if a:
            cur["has_answer"] = True
            if a.group(1).strip():
                cur["answered"] = True
            else:
                for nx in lines[i + 1:]:
                    if nx.startswith("## "):
                        break
                    if nx.strip() and nx.strip() not in ("---", "***", "___"):
                        cur["answered"] = not nx.strip().lower().startswith("hiểu là")
                        break
    return qs, bool(qs) or not text.strip()


def decision_ids(intent):
    ids = set()
    for t in parse_tables((read(Path(intent) / "decisions.md") or "").splitlines()):
        for cells, _ in t["rows"]:
            c = clean(cell(cells, 0))
            if re.fullmatch(r"DEC\d+", c):
                ids.add(c)
    return ids


def latest_archive(intent, slug, stem):
    d = Path(intent) / "archive" / slug
    best = None
    if d.is_dir():
        for f in d.iterdir():
            m = re.match(re.escape(stem) + r"-v(\d+(?:\.\d+)*)-(\d{8})\.md$", f.name)
            if m:
                key = (ver_tuple(m.group(1)), m.group(2))
                if best is None or key > best[0]:
                    best = (key, f)
    return (best[1], fmt_ver(best[0][0])) if best else (None, None)


def approved_versions(intent, slug, stem):
    d = Path(intent) / "archive" / slug
    out = []
    if d.is_dir():
        for f in d.iterdir():
            m = re.match(re.escape(stem) + r"-v(\d+(?:\.\d+)*)-\d{8}\.md$", f.name)
            if m:
                out.append(ver_tuple(m.group(1)))
    return sorted(out)


def open_crs(intent, so):
    out = []
    if so is not None:
        v = clean(so.current.get("Open CR", ("", None))[0]).lower()
        if v and not v.startswith(("none", "không", "-", "—")):
            out.append("state.md: Open CR = %s" % so.current["Open CR"][0])
    for t in parse_tables((read(Path(intent) / "decisions.md") or "").splitlines()):
        sc = col(t["header"], "Trạng thái")
        if not t["header"] or clean(cell(t["header"], 0)).upper() != "CR" or sc is None:
            continue
        for cells, _ in t["rows"]:
            st = clean(cell(cells, sc)).lower()
            if clean(cell(cells, 0)) and not st.startswith(("đóng", "closed", "huỷ", "hủy", "bác", "hoãn", "rejected", "done", "xong", "chờ")):
                out.append("decisions.md: %s %s" % (clean(cell(cells, 0)), clean(cell(cells, sc))))
    return out


def live_sources():
    lines = (read(DOMAIN_MD) or "").splitlines()
    rng = section_lines(lines, lambda t: re.match(r"2\.", t) is not None)
    out = []
    if not rng:
        return out
    for t in parse_tables(lines, rng[0], rng[1]):
        h = t["header"]
        lc, dc, vc = col(h, "Loại"), col(h, "Đối chiếu"), col(h, "Phiên bản")
        if lc is None or dc is None:
            continue
        for cells, _ in t["rows"]:
            dtxt = clean(cell(cells, dc))
            out.append({"name": clean(cell(cells, 0)), "kind": clean(cell(cells, lc)).lower(), "date_txt": dtxt,
                        "date": parse_date(dtxt), "version": clean(cell(cells, vc)) if vc is not None else ""})
    return out


def stale_sources(days=STALE_DAYS):
    day0 = today()
    return [s for s in live_sources() if s["kind"] == "sống" and s["date"] and (day0 - s["date"]).days > days]


# ================================================================ trace
ID_O, ID_S, ID_ST = re.compile(r"O\d+"), re.compile(r"S\d+"), re.compile(r"ST\d+")


def objectives(text):
    """[O<n>] từ bảng mục tiêu của intent-statement: dòng có ô đầu bắt đầu bằng mã O<n>."""
    out = []
    for t in parse_tables((text or "").splitlines()):
        for cells, _ in t["rows"]:
            o = first_id(cell(cells, 0), ID_O)
            if o and o not in out:
                out.append(o)
    return out


def scope_links(text):
    """(hạng mục In scope {S<n>: [ST<n>]}, story nháp {ST<n>: {serves: [O<n>], wont}}) từ scope-document.
    Hạng mục In scope chỉ được đọc khi ô đầu là mã S<n>; story nháp đọc từ bảng có ô tiêu đề đầu là Story."""
    lines = (text or "").splitlines()
    items, drafts = {}, {}
    rng = section_lines(lines, lambda t: t.lower().startswith("in scope"))
    if rng:
        for t in parse_tables(lines, rng[0], rng[1]):
            sc = col(t["header"], "Story")
            for cells, _ in t["rows"]:
                sid = first_id(cell(cells, 0), ID_S)
                if sid:
                    items[sid] = sorted(set(re.findall(r"\bST\d+\b", cell(cells, sc) if sc is not None else "")), key=code_key)
    for t in parse_tables(lines):
        h = t["header"]
        if not h or not clean(cell(h, 0)).lower().startswith("story"):
            continue
        pc, mc = col(h, "Phục vụ", "Mục đích"), col(h, "MoSCoW")
        for cells, _ in t["rows"]:
            s = first_id(cell(cells, 0), ID_ST)
            if s and s not in drafts:
                drafts[s] = {"serves": sorted(set(re.findall(r"\bO\d+\b", cell(cells, pc) if pc is not None else "")), key=code_key),
                             "wont": mc is not None and clean(cell(cells, mc)).lower().startswith("won")}
    return items, drafts


def stage_file(intent, slug, which="main"):
    S = stages()
    st = S.by_slug.get(slug)
    if st is None:
        row = next(r for r in FALLBACK_STAGES if r[1] == slug)
        st = fallback_stage(row)
    return Path(intent) / st.dir / (st.main if which == "main" else which)


TRACE_LAST = {}


def trace_findings(intent):
    """GAP và ORPHAN của trace, không in gì. None khi trace không chạy được."""
    import contextlib
    import io
    TRACE_LAST.clear()
    with contextlib.redirect_stdout(io.StringIO()):
        code = trace(intent)
    return dict(TRACE_LAST) if code in (0, 1) else None


def ancestors(rows, n):
    """Mọi story mà story n phụ thuộc, trực tiếp hoặc qua story khác."""
    seen, stack = set(), list(rows.get(n, {}).get("deps", []))
    while stack:
        d = stack.pop()
        if d in seen:
            continue
        seen.add(d)
        stack += rows.get(d, {}).get("deps", [])
    return seen


def trace(intent, write_out=False):
    """Truy vết trong phạm vi PO, theo ADR 0005: mục tiêu O → hạng mục In scope S → story ST; rule mới BR → các story dùng."""
    intent = resolve_intent(intent)
    sto_p = stage_file(intent, "story-breakdown")
    sto = read(sto_p)
    if sto is None:
        print("Không truy vết được %s: thiếu %s." % (intent.name, rel(sto_p, intent)))
        return 2
    P = parse_stories(sto)
    live = {n: r for n, r in P["rows"].items() if not r["dropped"]}
    if not live:
        print("Không đọc được story nào ở bảng Danh sách story của %s: ô đầu mỗi dòng là ST<n>. Không kết luận Đạt." % rel(sto_p, intent))
        return 2
    ist, scope = read(stage_file(intent, "intent-capture")), read(stage_file(intent, "scope-definition"))
    objs = objectives(ist)
    items, _ = scope_links(scope)
    gaps, orphans = [], []
    obj_rows, item_rows, chain_rows, rule_rows = [], [], [], []
    for o in objs:
        sts = ["ST%d" % n for n, r in sorted(live.items()) if o in r["serves"]]
        obj_rows.append((o, ", ".join(sts) or "-", "OK" if sts else "GAP"))
        if not sts:
            gaps.append("%s chưa có story nào phục vụ (cột Phục vụ, stories.md)" % o)
    for sid in sorted(items, key=code_key):
        sts = ["ST%d" % n for n, r in sorted(live.items()) if sid in r["scope"]]
        item_rows.append((sid, ", ".join(sts) or "-", "OK" if sts else "GAP"))
        if not sts:
            gaps.append("%s chưa có story nào (cột In scope, stories.md)" % sid)
    for n, r in sorted(live.items()):
        if not r["serves"]:
            orphans.append("ST%d không phục vụ mục tiêu nào (cột Phục vụ, stories.md)" % n)
        bad = [o for o in r["serves"] if objs and o not in objs]
        if bad:
            orphans.append("ST%d phục vụ %s không có trong intent-statement.md" % (n, ", ".join(bad)))
        if not r["scope"]:
            orphans.append("ST%d không gồm hạng mục In scope nào (cột In scope, stories.md)" % n)
        bad = [s for s in r["scope"] if items and s not in items]
        if bad:
            orphans.append("ST%d ghi %s không có trong bảng In scope của scope-document.md" % (n, ", ".join(bad)))
        for d in r["deps"]:
            if d not in live:
                orphans.append("ST%d phụ thuộc ST%d không có hoặc đã bỏ" % (n, d))
    for k, reg in sorted(P["rules"].items()):
        if reg["dropped"]:
            continue
        o = reg["origin"]
        users = sorted(set(reg["users"]) - {o})
        st_ = "OK"
        if o is None or o not in live:
            st_ = "ORPHAN"
            orphans.append("BR%d chưa có story gốc trong danh sách (mục Rule mới, stories.md)" % k)
        else:
            for u in users:
                if u in live and o not in ancestors(live, u):
                    st_ = "GAP"
                    gaps.append("ST%d dùng BR%d mà không phụ thuộc story gốc ST%d: story gốc phải merge trước" % (u, k, o))
        rule_rows.append(("BR%d" % k, ("ST%d" % o) if o else "-", ", ".join("ST%d" % u for u in users) or "-", st_))
    for n, r in sorted(live.items()):
        brs = ["BR%d" % k for k, reg in sorted(P["rules"].items()) if not reg["dropped"] and (n == reg["origin"] or n in reg["users"])]
        chain_rows.append(("ST%d" % n, ", ".join(r["serves"]) or "-", ", ".join(r["scope"]) or "-", ", ".join(brs) or "-",
                           ", ".join("ST%d" % d for d in r["deps"]) or "-"))
    note = "" if scope is not None else "chưa có scope-document.md"
    TRACE_LAST.update(gaps=list(gaps), orphans=list(orphans))
    day0 = today().isoformat()
    result = "Đạt" if not gaps and not orphans else "Không đạt"
    body = [
        "# Traceability: %s" % intent.name,
        "",
        "Kiểm ngày %s bằng po-tools.py. Trạng thái: OK có đích · GAP chưa có · ORPHAN không truy về đâu." % day0,
        "",
        "Chuỗi trong phạm vi PO: mục tiêu O → hạng mục In scope S → story ST; rule mới BR → các story dùng rule. Từ story trở đi, truy vết theo mã story đầy đủ trong intent AWS AI-DLC.",
        "",
        "## Chuỗi theo story",
        md_table(["Story", "Mục tiêu", "In scope", "Rule mới", "Phụ thuộc"], chain_rows),
        "",
        "## Mục tiêu sang story",
        md_table(["Mục tiêu", "Story", "Trạng thái"], obj_rows) if obj_rows else "_intent-statement.md chưa có mục tiêu O<n>_",
        "",
        "## Hạng mục In scope sang story",
        md_table(["In scope", "Story", "Trạng thái"], item_rows) if item_rows else "_%s_" % (note or "scope-document.md chưa có hạng mục S<n>"),
        "",
        "## Rule mới sang story",
        md_table(["Rule", "Story gốc", "Story dùng", "Trạng thái"], rule_rows) if rule_rows else "_Không có rule mới_",
        "",
        "## Kết luận",
        "%s. GAP: %d. ORPHAN: %d." % (result, len(gaps), len(orphans)),
    ]
    body += ["- GAP: " + p for p in gaps] + ["- ORPHAN: " + p for p in orphans]
    text = "\n".join(body) + "\n"
    print(text)
    if write_out:
        out = sto_p.parent / "traceability.md"
        write(out, "---\nintent: %s\nartifact: traceability\nchecked: %s\n---\n" % (intent.name, day0) + text)
        pc = intent / "verification/phase-check-inception.md"
        pc_rows = [
            ("1", "Mọi mục tiêu có story phục vụ", "Không đạt" if [g for g in gaps if g.startswith("O")] else ("Chưa kiểm" if not objs else "Đạt")),
            ("2", "Mọi hạng mục In scope có story", "Không đạt" if [g for g in gaps if re.match(r"S\d", g)] else ("Chưa kiểm" if not items else "Đạt")),
            ("3", "Mọi story truy về mục tiêu và hạng mục In scope có thật", "Không đạt" if [o for o in orphans if o.startswith("ST")] else "Đạt"),
            ("4", "Rule mới có story gốc đứng trước mọi story dùng nó", "Không đạt" if [x for x in gaps + orphans if "BR" in x] else "Đạt"),
        ]
        write(pc, "---\nintent: %s\nphase: inception\ndate: %s\nresult: %s\n---\n# Phase check: INCEPTION · %s\n\nSinh bởi po-tools.py trace. "
              "Điều kiện ngữ nghĩa (conflict có DEC, câu chặn đã đóng, số story so với số sprint) AI kiểm thêm theo template phase-check.md.\n\n%s\n\n## Kết luận\n%s. GAP: %d. ORPHAN: %d. Chi tiết trong %s.\n"
              % (intent.name, day0, result, intent.name, md_table(["#", "Điều kiện", "Kết quả"], pc_rows), result, len(gaps), len(orphans), rel(out, intent)))
        print("Đã ghi:", out, "và", pc)
    return 0 if result == "Đạt" else 1


# ================================================================ check
class Warns(object):
    KINDS = [("heading", "Mục bắt buộc"), ("tag", "Thẻ nguồn"), ("ref", "Thẻ trỏ sai"),
             ("handoff", "Artifact bàn giao"), ("story", "Danh sách story và Story Brief"), ("split", "Cỡ story"), ("diagram", "Sơ đồ"),
             ("scope", "Phạm vi và story nháp"), ("idgone", "Mã có ở bản đã duyệt, bản này không còn"), ("id", "Mã đổi nghĩa"),
             ("question", "Câu hỏi và độ phủ"), ("qblock", "Câu chặn chưa trả lời")]
    # loại approve xét riêng từng mục, không tính vào số cảnh báo chấp nhận chung
    GATE_ONLY = ("idgone", "qblock")

    def __init__(self):
        self.items, self.info, self.seen = [], [], set()

    def add(self, kind, f, line, msg, once=False):
        if once:
            if (kind, f, msg) in self.seen:
                return
            self.seen.add((kind, f, msg))
        self.items.append((kind, f, line, msg))


def norm_heading(t):
    t = re.sub(r"<!--.*?-->", "", t or "")
    t = re.sub(r"<[^<>]*>", "", t)
    t = re.sub(r"[\s:]+$", "", clean(unicodedata.normalize("NFC", t))).lower()
    t = re.sub(r"^\d+(?:\.\d+)*\.?\s+", "", t)
    return re.sub(r"\s+", " ", t).strip()


def is_optional_heading(t):
    t = unicodedata.normalize("NFC", t or "")
    return bool(re.search(r"<!--\s*(tuỳ|tùy|tuy)\s+chọn\s*-->\s*$", t.strip(), re.I))


def is_assumption_heading(t):
    t = clean(t).lower()
    return "assumptions & open questions" in t or "assumptions and open questions" in t or t.endswith("assumptions")


def is_exempt_heading(t):
    t = clean(t).lower()
    return any(k in t for k in ("sources read", "nguồn đã đọc", "nguồn đã tra", "phụ lục nguồn", "document version", "change log"))


def is_none_value(text):
    t = re.sub(r"^\**[^:*]{1,60}\**:\s*\**", "", clean(text)).strip().strip(".;").lower()
    return t in NONE_VALUES


def is_html_tag(inner):
    s = inner.strip()
    if s.startswith("!--") or "://" in s or s.lower().startswith("mailto:"):
        return True
    m = re.match(r"^/?([A-Za-z][A-Za-z0-9]*)(\s[^<>]*)?/?$", s)
    return bool(m and m.group(1).lower() in HTML_TAGS)


def iter_blocks(lines, start):
    out, stack, cur = [], [], []
    state = {"fence": False, "comment": False}

    def flush():
        if cur:
            out.append({"line": cur[0], "kind": cur[1], "text": " ".join(cur[2]), "stack": [t for _, t in stack]})
            del cur[:]

    i = start
    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if state["comment"]:
            if "-->" in s:
                state["comment"] = False
            i += 1
            continue
        if s.startswith("```") or s.startswith("~~~"):
            flush()
            state["fence"] = not state["fence"]
            i += 1
            continue
        if state["fence"]:
            i += 1
            continue
        if s.startswith("<!--"):
            flush()
            state["comment"] = "-->" not in s
            i += 1
            continue
        m = HEAD_RE.match(ln)
        if m:
            flush()
            lvl = len(m.group(1))
            while stack and stack[-1][0] >= lvl:
                stack.pop()
            stack.append((lvl, m.group(2).strip()))
            i += 1
            continue
        if not s or re.fullmatch(r"(-{3,}|\*{3,}|_{3,})", s):
            flush()
            i += 1
            continue
        if s.startswith("|"):
            flush()
            j = i
            while j < len(lines) and lines[j].strip().startswith("|"):
                j += 1
            group = [(k, split_cells(lines[k])) for k in range(i, j)]
            has_header = len(group) >= 2 and is_sep_row(group[1][1])
            header = group[0][1] if has_header else []
            for k, cells in (group[2:] if has_header else group):
                if not is_sep_row(cells):
                    out.append({"line": k, "kind": "row", "cells": cells, "header": header,
                                "text": " ".join(cells), "stack": [t for _, t in stack]})
            i = j
            continue
        lm = re.match(r"^\s*([-*+]|\d+[.)])\s+(.*)$", ln)
        if lm:
            flush()
            cur.extend([i, "item", [lm.group(2)]])
        elif cur:
            cur[2].append(s)
        else:
            cur.extend([i, "para", [s.lstrip("> ")]])
        i += 1
    flush()
    return out


def line_flags(lines, start, pred):
    """Cờ cho từng dòng: dòng có nằm dưới heading thoả pred không."""
    flags, stack, fence = [False] * len(lines), [], False
    for i in range(start, len(lines)):
        st = lines[i].strip()
        if st.startswith("```") or st.startswith("~~~"):
            fence = not fence
        m = None if fence else HEAD_RE.match(lines[i])
        if m:
            lvl = len(m.group(1))
            while stack and stack[-1][0] >= lvl:
                stack.pop()
            stack.append((lvl, m.group(2)))
        flags[i] = any(pred(t) for _, t in stack)
    return flags


class CheckCtx(object):
    def __init__(self, intent, stage):
        self.intent, self.stage = intent, stage
        self.decs = decision_ids(intent)
        self.qcache = {}

    def questions(self, st):
        p = Path(self.intent) / st.dir / st.questions
        if p not in self.qcache:
            text = read(p)
            qs, v2 = parse_questions(text)
            self.qcache[p] = (p, text is not None, dict((q["id"], q) for q in qs), v2)
        return self.qcache[p]


def template_lines(path):
    return (read(path) or "").splitlines()

# ================================================================ sơ đồ, theo engine/standards/diagrams.md
NODE_DEF = re.compile(r'\b([A-Za-z][A-Za-z0-9_]*)\s*(\(\(|\(\[|\[\[|\[\(|\(|\[|\{)\s*"?([^"()\[\]{}]*?)"?\s*(\)\)|\]\)|\]\]|\)\]|\)|\]|\})')
EDGE_RE = re.compile(r'([A-Za-z][A-Za-z0-9_]*)\s*(?:--\s*([^-|>][^|>]*?)\s*-->|-->|==>|-\.->)\s*(?:\|([^|]*)\|\s*)?([A-Za-z][A-Za-z0-9_]*)')


def mermaid_blocks(lines, start=0, end=None):
    """[(dòng mở khối, [dòng trong khối])] của mọi khối ```mermaid."""
    end = len(lines) if end is None else end
    out, i = [], start
    while i < end:
        if re.match(r"^\s*```\s*mermaid\b", lines[i]):
            j = i + 1
            while j < end and not lines[j].strip().startswith("```"):
                j += 1
            out.append((i, lines[i + 1:j]))
            i = j + 1
        else:
            i += 1
    return out


def norm_state(t):
    t = clean(re.sub(r"<[^<>]*>", " ", t or "")).strip().strip("*_`\"'")
    return re.sub(r"\s+", " ", t).lower()


STATE_DEF = re.compile(r'^\s*state\s+"([^"]+)"\s+as\s+([A-Za-z][A-Za-z0-9_]*)')
STATE_EDGE = re.compile(r'^\s*(\[\*\]|[A-Za-z][A-Za-z0-9_]*)\s*-->\s*(\[\*\]|[A-Za-z][A-Za-z0-9_]*)\s*(?::\s*(.*\S))?\s*$')


def parse_state(block):
    """(nhãn nút {mã: (nhãn, là [*]?)}, mũi tên [(mã đầu, sự kiện, mã cuối)]) của một sơ đồ stateDiagram-v2.
    [*] ở đầu mũi tên là trạng thái bắt đầu, ở cuối là trạng thái kết thúc."""
    nodes, edges = {"[*]": ("[*]", True)}, []
    for ln in block:
        m = STATE_DEF.match(ln)
        if m:
            nodes[m.group(2)] = (m.group(1).strip(), False)
            continue
        m = STATE_EDGE.match(ln)
        if m:
            edges.append((m.group(1), (m.group(3) or "").strip(), m.group(2)))
    for a, _, b in edges:
        for x in (a, b):
            nodes.setdefault(x, (x, False))
    return nodes, edges


def parse_flow(block):
    """(nhãn nút {mã: (nhãn, tròn?)}, mũi tên [(mã đầu, nhãn mũi tên, mã cuối)]) của một sơ đồ flowchart."""
    nodes, edges = {}, []
    for ln in block:
        if re.match(r"^\s*(%%|style|classDef|class|linkStyle|click|flowchart|graph|subgraph|end\b|direction)", ln.strip()):
            continue
        for m in NODE_DEF.finditer(ln):
            nodes.setdefault(m.group(1), (m.group(3).strip(), m.group(2) in ("((",)))
        bare = NODE_DEF.sub(lambda m: m.group(1), ln)
        pos = 0
        while True:
            m = EDGE_RE.search(bare, pos)
            if not m:
                break
            lab = (m.group(2) or m.group(3) or "").strip()
            edges.append((m.group(1), lab, m.group(4)))
            pos = m.start(4)
    for a, _, b in edges:
        for x in (a, b):
            nodes.setdefault(x, (x, False))
    return nodes, edges


def check_lifecycle(W, f, lines, b0):
    """Vòng đời trạng thái: bảng là nguồn, sơ đồ khớp từng chuyển trạng thái; mọi trạng thái tới được và không cụt."""
    rng = section_lines(lines, lambda t: "vòng đời trạng thái" in t.lower(), b0)
    if not rng:
        return
    lo, hi = rng
    table, tline = set(), {}
    for t in parse_tables(lines, lo, hi):
        h = [clean(x).lower() for x in t["header"]]
        if not any("sự kiện" in x for x in h) or not any(x.endswith("sau") for x in h):
            continue
        fi = next((k for k, x in enumerate(h) if "hiện tại" in x), 0)
        ei = next(k for k, x in enumerate(h) if "sự kiện" in x)
        ti = next(k for k, x in enumerate(h) if x.endswith("sau"))
        for cells, k in t["rows"]:
            a, e, b = (norm_state(cell(cells, x)) for x in (fi, ei, ti))
            if not a or not b or "<" in cell(cells, fi) or clean(cell(cells, fi)).startswith("*"):
                continue
            table.add((a, e, b))
            tline.setdefault((a, e, b), k + 1)
    blocks = mermaid_blocks(lines, lo, hi)
    if table and not blocks:
        W.add("diagram", f, lo + 1, "Vòng đời trạng thái có bảng nhưng chưa có sơ đồ: vẽ stateDiagram-v2 từ bảng, theo engine/standards/diagrams.md mục 3")
        return
    if not blocks:
        return
    diag, starts, ends, states, dline = set(), set(), set(), set(), {}
    for bl, block in blocks:
        head = next((x.strip() for x in block if x.strip()), "")
        nodes, edges = parse_state(block) if head.startswith("stateDiagram") else parse_flow(block)
        for a, lab, b in edges:
            la, ca = nodes[a]
            lb, cb = nodes[b]
            if ca and not cb:
                starts.add(norm_state(lb))
            elif cb and not ca:
                ends.add(norm_state(la))
            elif not ca and not cb:
                key = (norm_state(la), norm_state(lab), norm_state(lb))
                diag.add(key)
                dline.setdefault(key, bl + 1)
        states |= {norm_state(l) for l, c in nodes.values() if not c and "<" not in l}
    if not table:
        W.add("diagram", f, lo + 1, "Vòng đời trạng thái có sơ đồ nhưng chưa có bảng chuyển trạng thái; bảng là nguồn chính")
        return
    for k in sorted(table - diag):
        W.add("diagram", f, tline[k], "Vòng đời trạng thái: chuyển '%s' sang '%s' bằng '%s' có trong bảng, không có trong sơ đồ" % (k[0], k[2], k[1]))
    for k in sorted(diag - table):
        W.add("diagram", f, dline[k], "Vòng đời trạng thái: chuyển '%s' sang '%s' bằng '%s' có trong sơ đồ, không có trong bảng" % (k[0], k[2], k[1]))
    states |= {x for a, _, b in table for x in (a, b)}
    if not starts:
        W.add("diagram", f, lo + 1, "Vòng đời trạng thái: sơ đồ chưa có [*] --> <trạng thái đầu>")
    else:
        seen, todo = set(starts), list(starts)
        while todo:
            x = todo.pop()
            for a, _, b in diag | table:
                if a == x and b not in seen:
                    seen.add(b)
                    todo.append(b)
        for x in sorted(states - seen):
            W.add("diagram", f, lo + 1, "Vòng đời trạng thái: trạng thái '%s' không đi tới được từ trạng thái bắt đầu" % x)
    outs = {a for a, _, _ in diag | table}
    for x in sorted(states - outs - ends):
        W.add("diagram", f, lo + 1, "Vòng đời trạng thái: trạng thái '%s' không có đường ra; nếu là trạng thái cuối thì thêm '%s --> [*]'" % (x, x))


# Kiểm cú pháp tĩnh: mỗi quy tắc ứng với một lỗi đã thử trên Mermaid 11.12; theo engine/standards/diagrams.md mục 6
MERMAID_TYPES = ("flowchart", "graph", "stateDiagram-v2", "sequenceDiagram", "erDiagram")
MERMAID_MAX_NODES = 20
FLOW_OPEN = re.compile(r'(?<![\w-])([A-Za-z_](?:[\w-]*\w)?)(\(\(\(|\(\(|\(\[|\[\(|\[\[|\[/|\[\\|\{\{|\[|\(|\{|>)')
FLOW_CLOSE = {"(((": ")))", "((": "))", "([": "])", "[(": ")]", "[[": "]]", "{{": "}}", "[": "]", "(": ")", "{": "}", ">": "]"}
FLOW_BAD = re.compile(r'[()\[\]{}|"@]')
FLOW_ARROW = r'(?:<?-->|<?==>|<?-\.->|---|===|-\.-|--[ox]|&)'
SEQ_ARROW = re.compile(r'(-->>|->>|-->|->|--x|-x|--\)|-\))')
SEQ_KEYS = re.compile(r'^(participant|actor|note|alt|else|opt|loop|par|and|critical|option|break|rect|box|end|autonumber|activate|deactivate|title|create|destroy|links?)\b', re.I)


def lint_mermaid(block):
    """[(chỉ số dòng trong khối, lời báo)] cho lỗi làm sơ đồ không hiển thị và chỗ lệch chuẩn của engine."""
    out = []
    body = [(k, re.sub(r"%%(?!\{).*$", "", ln).rstrip()) for k, ln in enumerate(block)]
    body = [(k, ln) for k, ln in body if ln.strip()]
    if not body:
        return [(0, "Khối mermaid rỗng")]
    k0, head = body[0]
    if head.strip().startswith("%%{"):
        out.append((k0, "Không dùng khối %%{init}%%: màu và giao diện do nơi hiển thị quyết định"))
        body = body[1:]
        if not body:
            return out
        k0, head = body[0]
    words = head.split()
    kind = words[0]
    if kind not in MERMAID_TYPES:
        return out + [(k0, "Dòng đầu khối là '%s'; chuẩn chỉ dùng %s" % (kind, ", ".join(MERMAID_TYPES)))]
    if kind in ("flowchart", "graph") and (len(words) > 2 or (len(words) == 2 and words[1] not in ("TB", "TD", "BT", "RL", "LR"))):
        out.append((k0, "Dòng đầu chỉ ghi loại sơ đồ và hướng, như 'flowchart TD'; nút và mũi tên viết từ dòng sau"))
    rest = body[1:]
    for k, ln in rest:
        s = ln.strip()
        m = re.match(r"(classDef|style)\s+(\S+)\s+(.*)$", s)
        if m and "fill" in m.group(3) and "color" not in m.group(3).replace("fill", ""):
            out.append((k, "%s %s có fill mà thiếu color: chữ khó đọc ở nền tối; thêm color:#000 hoặc màu chữ tương phản" % (m.group(1), m.group(2))))
        if re.match(r"click\s", s):
            out.append((k, "Không dùng click: GitHub và hầu hết nơi hiển thị bỏ qua liên kết trong sơ đồ"))
    if kind in ("flowchart", "graph"):
        out += _lint_flow(rest)
    elif kind == "stateDiagram-v2":
        out += _lint_state(rest)
    elif kind == "sequenceDiagram":
        out += _lint_seq(rest)
    else:
        out += _lint_er(rest)
    return out


def _flow_nodes(s, k, out, ids):
    pos = 0
    while True:
        m = FLOW_OPEN.search(s, pos)
        if not m:
            return
        nid, op = m.group(1), m.group(2)
        ids.add(nid)
        if nid == "end":
            out.append((k, "Mã nút 'end' trùng từ khoá đóng subgraph; đổi thành 'END' hoặc 'KET_THUC'"))
        start = m.end()
        if op in ("[/", "[\\"):
            close = min([i for i in (s.find("/]", start), s.find("\\]", start)) if i >= 0] or [-1])
            nxt = s.find("]", start)
            if close < 0 or (nxt >= 0 and nxt < close):
                out.append((k, "Nhãn của nút %s bắt đầu bằng / hoặc \\ nên bị đọc thành hình thang; đặt nhãn trong ngoặc kép" % nid))
                pos = (nxt + 1) if nxt >= 0 else len(s)
                continue
            lab, pos = s[start:close], close + 2
        else:
            close = s.find(FLOW_CLOSE[op], start)
            if close < 0:
                out.append((k, "Nút %s mở '%s' mà không có '%s' đóng" % (nid, op, FLOW_CLOSE[op])))
                return
            lab, pos = s[start:close], close + len(FLOW_CLOSE[op])
        lab = lab.strip()
        if not lab.startswith('"') and FLOW_BAD.search(lab):
            out.append((k, "Nhãn của nút %s có ký tự ( ) [ ] { } | \" hoặc @ mà không đặt trong ngoặc kép: %s[\"%s\"]" % (nid, nid, lab.replace('"', "'"))))


def _lint_flow(rest):
    out, ids, depth = [], set(), 0
    for k, ln in rest:
        s = re.sub(r'"[^"]*"', '"…"', ln.strip())
        if re.match(r"(classDef|class|style|linkStyle|click|direction)\b", s):
            continue
        if s == "end":
            depth -= 1
            if depth < 0:
                out.append((k, "'end' thừa: không có subgraph nào đang mở"))
                depth = 0
            continue
        m = re.match(r"subgraph\s+(.*)$", s)
        if m:
            depth += 1
            t = m.group(1)
            mt = re.match(r"([\w-]+)\s*\[(.*)\]\s*$", t)
            if mt and not mt.group(2).strip().startswith('"') and FLOW_BAD.search(mt.group(2)):
                out.append((k, "Tên subgraph %s có ký tự đặc biệt mà không đặt trong ngoặc kép" % mt.group(1)))
            continue
        for lab in re.findall(r"\|([^|]*)\|", s):
            if not lab.strip().startswith('"') and FLOW_BAD.search(lab):
                out.append((k, "Nhãn mũi tên |%s| có ký tự ( ) [ ] { } \" hoặc @ mà không đặt trong ngoặc kép: |\"%s\"|" % (lab, lab.replace('"', "'"))))
        s = re.sub(r"\|[^|]*\|", " ", s)
        if re.search(r"(?:^|%s)\s*end\s*(?:$|%s)" % (FLOW_ARROW, FLOW_ARROW), s) and s != "end":
            out.append((k, "Mã nút 'end' trùng từ khoá đóng subgraph; đổi thành 'END' hoặc 'KET_THUC'"))
        _flow_nodes(s, k, out, ids)
        for t in re.split(FLOW_ARROW + r"|--\s[^-]*?\s-->", s):
            t = t.strip()
            if re.fullmatch(r"[A-Za-z_][\w-]*", t):
                ids.add(t)
    if depth > 0:
        out.append((rest[-1][0] if rest else 0, "Còn %d subgraph chưa có dòng 'end'" % depth))
    if len(ids) > MERMAID_MAX_NODES:
        out.append((0, "Sơ đồ có %d nút, quá %d: tách thành nhiều sơ đồ, mỗi sơ đồ một luồng hoặc một nhóm" % (len(ids), MERMAID_MAX_NODES)))
    return out


def _lint_state(rest):
    out, ids = [], set()
    for k, ln in rest:
        s = ln.strip()
        if re.match(r"(class|style)\s", s) and "[*]" in s:
            out.append((k, "Không gắn class hoặc style cho [*]"))
            continue
        m = re.match(r'state\s+"([^"]*)"\s+as\s+(\w+)\s*\{?$', s)
        if s.startswith('state "') and not m:
            out.append((k, "Khai báo trạng thái sai dạng state \"<tên>\" as <MÃ>; tên trạng thái không chứa dấu ngoặc kép"))
            continue
        if m:
            ids.add(m.group(2))
            continue
        m = re.match(r"(\[\*\]|[\w]+)\s*-->\s*(\[\*\]|[\w]+)\s*(?::(.*))?$", s)
        if m:
            ids |= {x for x in m.group(1, 2) if x != "[*]"}
            if m.group(3) and ":" in m.group(3):
                out.append((k, "Nhãn sự kiện '%s' có dấu hai chấm; bỏ dấu hai chấm hoặc thay bằng dấu phẩy" % m.group(3).strip()))
    if len(ids) > MERMAID_MAX_NODES:
        out.append((0, "Sơ đồ có %d trạng thái, quá %d: tách theo nhóm trạng thái hoặc dùng state lồng" % (len(ids), MERMAID_MAX_NODES)))
    return out


def _lint_seq(rest):
    out, depth = [], 0
    for k, ln in rest:
        s = ln.strip()
        if re.match(r"(participant|actor)\s+end\b", s):
            out.append((k, "Tên participant 'end' trùng từ khoá đóng khối; đổi tên"))
        if re.match(r"(alt|opt|loop|par|critical|break|rect|box)\b", s):
            depth += 1
        elif s == "end":
            depth -= 1
            if depth < 0:
                out.append((k, "'end' thừa: không có khối alt, opt, loop, par nào đang mở"))
                depth = 0
        if re.match(r"note\b", s, re.I):
            if ";" in re.sub(r"#\w+;", "", s):
                out.append((k, "Dấu chấm phẩy trong Note làm vỡ sơ đồ; thay bằng dấu phẩy"))
            continue
        if SEQ_KEYS.match(s) or not SEQ_ARROW.search(s):
            continue
        if ":" not in s:
            out.append((k, "Thông điệp thiếu dấu hai chấm trước nội dung: A->>B: nội dung"))
        elif ";" in re.sub(r"#\w+;", "", s.split(":", 1)[1]):
            out.append((k, "Dấu chấm phẩy trong thông điệp làm vỡ sơ đồ; thay bằng dấu phẩy"))
    if depth > 0:
        out.append((rest[-1][0] if rest else 0, "Còn %d khối alt, opt, loop, par chưa có dòng 'end'" % depth))
    return out


def _lint_er(rest):
    out, inside = [], False
    for k, ln in rest:
        s = ln.strip()
        m = re.match(r"\S+\s+[|}o]{1,2}(?:--|\.\.)[|{o]{1,2}\s+\S+\s*:\s*(.+)$", s)
        if m and not m.group(1).startswith('"') and re.search(r'[()\[\]{}"@:;|]', m.group(1)):
            out.append((k, "Nhãn quan hệ '%s' có ký tự đặc biệt mà không đặt trong ngoặc kép" % m.group(1)))
        parts = []
        if "{" in s:
            inside = True
            parts.append(s.split("{", 1)[1])
        elif inside:
            parts.append(s)
        for p in parts:
            if "}" in p:
                p, inside = p.split("}", 1)[0], False
            w = p.split()
            if w and w[0].upper() in ("PK", "FK", "UK"):
                out.append((k, "Thuộc tính viết sai thứ tự: loại dữ liệu, tên, sau đó mới tới PK, FK, UK"))
    return out


def check_artifact(ctx, W, st, path):
    intent = ctx.intent
    text = read(path) or ""
    lines = text.splitlines()
    b0 = body_start(lines)
    f = rel(path, intent)
    stem = path.stem
    tpls = [data_path(t) for t in st.templates if Path(t).stem == stem]
    if not tpls and (REPO / "engine/templates" / (stem + ".md")).exists():
        tpls = [REPO / "engine/templates" / (stem + ".md")]
    eng = [t for t in tpls if t.exists() and "engine/templates" in t.as_posix()]
    fm = frontmatter(text)
    W.info.append("%s: version %s, status %s" % (f, fm.get("version", "?"), fm.get("status", "?")))

    # 1. heading bắt buộc của template engine
    if eng:
        tl = template_lines(eng[0])
        have = set(norm_heading(t) for _, _, t in headings(lines, b0))
        for _, lvl, t in headings(tl, body_start(tl)):
            if lvl != 2 or is_optional_heading(t) or ST_HEAD.match("## " + clean(t)):
                continue  # mục ## ST<n> của stories.md là brief, kiểm riêng
            if norm_heading(t) not in have:
                W.add("heading", f, None, "Thiếu mục bắt buộc của template %s: '## %s'" % (rel(eng[0], REPO), clean(re.sub(r"<!--.*?-->", "", t))))
    elif tpls:
        W.info.append("%s: template là của công ty (%s), không kiểm heading" % (f, ", ".join(show(t) for t in tpls)))

    # sơ đồ: vòng đời trạng thái khớp bảng, theo engine/standards/diagrams.md
    check_lifecycle(W, f, lines, b0)
    # sơ đồ: cú pháp mọi khối mermaid, theo engine/standards/diagrams.md mục 6
    for bl, block in mermaid_blocks(lines, b0):
        for k, msg in lint_mermaid(block):
            W.add("diagram", f, bl + 2 + k, "Sơ đồ: " + msg)
    # mã ổn định so với bản duyệt gần nhất: BABOK 3.4, ISO 29148 mục 5.2.8.2, permanent traceability keys của AWS
    chg = id_changes(intent, st.slug, path)
    if chg:
        over, gone, renamed = chg
        if gone:
            W.add("idgone", f, None, "%s có ở bản v%s, bản này không còn. Mã đã cấp không xoá: giữ dòng và ghi 'bỏ', 'gộp vào' "
                  "theo id-conventions.md; approve chặn cho tới khi xử lý hoặc PO quyết từng mã" % (", ".join(gone), over))
        for n, a, b_, moved in renamed:
            W.add("id", f, None, "ST%d ở bản v%s là %s, bản này là %s%s. Story khác thì nhận mã mới, không dùng lại mã cũ"
                  % (n, over, snippet(a, 40), snippet(b_, 40), (": tên cũ nay nằm ở " + ", ".join("ST%d" % m for m in moved) + ", có dấu hiệu đánh lại mã") if moved else ""))

    # 2. artifact nội bộ: Assumptions & Open Questions và thẻ nguồn
    if stem in INTERNAL:
        if not any(is_assumption_heading(t) for _, _, t in headings(lines, b0)):
            W.add("heading", f, None, "Thiếu mục 'Assumptions & Open Questions' (bắt buộc với artifact nội bộ, không có gì thì ghi None)")
        for b in iter_blocks(lines, b0):
            hs = [clean(t).lower() for t in b["stack"]]
            if any(is_assumption_heading(t) or is_exempt_heading(t) for t in hs):
                continue
            if b["kind"] == "row":
                if all(clean(c).lower() in EMPTY for c in b["cells"][1:]):
                    continue
            elif is_none_value(b["text"]) or re.fullmatch(r"!\[[^\]]*\]\([^)]*\)", clean(b["text"])):
                continue
            elif b["kind"] == "para" and clean(b["text"]).endswith(":") and len(clean(b["text"])) <= 80:
                continue  # câu dẫn vào danh sách ngay dưới, thẻ nằm ở các mục của danh sách
            if not TAG_RE.search(b["text"]):
                W.add("tag", f, b["line"] + 1, "Khối khẳng định chưa có thẻ nguồn: %s" % snippet(b["text"]))
        in_assump = line_flags(lines, b0, is_assumption_heading)
        fence = False
        for i in range(b0, len(lines)):
            s = lines[i].strip()
            if s.startswith("```") or s.startswith("~~~"):
                fence = not fence
            if fence:
                continue
            for m in TAG_RE.finditer(lines[i]):
                tag = m.group(1)
                q = re.fullmatch(r"(?:(\d+\.\d+)\s+)?(Q\d+)", tag, re.I)
                if q:
                    tst = st if not q.group(1) else stages().by_code.get(q.group(1))
                    if tst is None:
                        W.add("ref", f, i + 1, "[%s] trỏ tới stage %s không có trong engine/stages" % (tag, q.group(1)))
                        continue
                    p, exists, qmap, v2 = ctx.questions(tst)
                    qf = rel(p, intent)
                    qid = q.group(2).upper()
                    if not exists:
                        W.add("ref", f, None, "Có thẻ [Qn] của %s nhưng chưa có %s" % (tst.code, qf), once=True)
                    elif not v2:
                        W.add("ref", f, None, "%s theo định dạng cũ (không có khối ## Q<n>), không kiểm được thẻ [Qn]" % qf, once=True)
                    elif qid not in qmap:
                        W.add("ref", f, i + 1, "[%s] không có câu %s trong %s" % (tag, qid, qf))
                    elif not qmap[qid]["answered"]:
                        W.add("ref", f, i + 1, "[%s] trỏ tới câu chưa có [Answer] trong %s" % (tag, qf))
                elif re.fullmatch(r"DEC\d+", tag, re.I):
                    if tag.upper() not in ctx.decs:
                        W.add("ref", f, i + 1, "[%s] không có trong decisions.md" % tag)
                elif tag.lower() == "assumption" and not in_assump[i]:
                    W.add("ref", f, i + 1, "[assumption] nằm ngoài mục Assumptions & Open Questions: chưa xác nhận thì đưa vào mục đó")

    # 3. artifact bàn giao: không thẻ nguồn, không chữ mẫu
    if stem in HANDOFF:
        guide = set()
        for t in tpls:
            for ln in template_lines(t):
                s = ln.strip()
                if re.fullmatch(r"<[^<>]+>", s) or re.fullmatch(r"\*[^*\s][^*]*[^*\s]\*", s):
                    guide.add(s)
        fence = comment = False
        for i in range(b0, len(lines)):
            raw = lines[i]
            s = raw.strip()
            if comment:
                comment = "-->" not in s
                continue
            if s.startswith("```") or s.startswith("~~~"):
                fence = not fence
                continue
            if fence:
                continue
            if s.startswith("<!--"):
                comment = "-->" not in s
                continue
            plain = strip_inline_code(raw)
            for m in TAG_RE.finditer(plain):
                W.add("handoff", f, i + 1, "Artifact bàn giao không ghi thẻ nguồn: [%s]" % m.group(1))
            for m in PLACEHOLDER_RE.finditer(re.sub(r"<!--.*?-->", "", plain)):
                if not is_html_tag(m.group(1)):
                    W.add("handoff", f, i + 1, "Chữ mẫu của template còn sót: <%s>" % m.group(1))
            if s in guide:
                W.add("handoff", f, i + 1, "Dòng hướng dẫn của template còn nguyên: %s" % snippet(s))

    # 4. riêng từng artifact
    if stem == "stories":
        check_stories(intent, W, f, text)
    if stem == "scope-document":
        items, drafts = scope_links(text)
        insc = section_lines(lines, lambda t: t.lower().startswith("in scope"))
        has_rows = insc and any(t["rows"] for t in parse_tables(lines, insc[0], insc[1]))
        if has_rows and not items:
            W.add("scope", f, None, "Bảng In scope chưa có mã S<n> ở ô đầu và cột Story: trace không nối được phạm vi với story")
        for sid, sts in sorted(items.items(), key=lambda x: code_key(x[0])):
            if not sts:
                W.add("scope", f, None, "%s chưa ghi story nháp ở cột Story" % sid)
            for s in sts:
                if s not in drafts:
                    W.add("scope", f, None, "%s ghi %s không có trong bảng story nháp" % (sid, s))
        objs = objectives(read(stage_file(intent, "intent-capture")))
        for s, v in sorted(drafts.items(), key=lambda x: code_key(x[0])):
            if items and not v["serves"]:
                W.add("scope", f, None, "%s chưa ghi mục tiêu O<n> ở cột Phục vụ" % s)
            for o in v["serves"]:
                if objs and o not in objs:
                    W.add("scope", f, None, "%s phục vụ %s không có trong intent-statement.md" % (s, o))
        if items:
            for o in objs:
                if not any(o in v["serves"] for v in drafts.values()):
                    W.add("scope", f, None, "%s chưa có story nháp nào phục vụ" % o)


def count_words(lines):
    n, fence = 0, False
    for ln in lines:
        s = ln.strip()
        if s.startswith("```") or s.startswith("~~~"):
            fence = not fence
            continue
        if fence or HEAD_RE.match(ln) or s.startswith("<!--"):
            continue
        if s.startswith("|") and is_sep_row(split_cells(s)):
            continue
        n += sum(1 for tok in s.split() if re.search(r"\w", tok))
    return n


def exact_col(header, name):
    for idx, h in enumerate(header):
        if clean(h).strip().lower() == name.lower():
            return idx
    return None


def question_checks(intent, st, W):
    """Questions file của stage theo AWS: mọi câu có câu trả lời; bảng Độ phủ có mọi chủ đề, mỗi chủ đề có nguồn
    đã trả lời hoặc câu hỏi. Câu chặn còn trống là loại qblock, approve xét riêng."""
    p = Path(intent) / st.dir / st.questions
    text = read(p)
    if text is None:
        return
    qs, v2 = parse_questions(text)
    if not v2 or not qs:
        return
    f = rel(p, intent)
    ids = set(q["id"] for q in qs)
    for q in qs:
        if not q["answered"]:
            if q["blocking"]:
                W.add("qblock", f, q["line"], "%s là câu chặn, chưa có câu trả lời" % q["id"])
            else:
                W.add("question", f, q["line"], "%s chưa có câu trả lời; không viết artifact khi còn câu trống" % q["id"])
    lines = text.splitlines()
    rng = section_lines(lines, lambda t: clean(t).lower().startswith("độ phủ"))
    if not rng:
        W.add("question", f, None, "Chưa có bảng Độ phủ: mỗi chủ đề trong mục Ask của stage cần có nguồn đã trả lời hoặc câu hỏi")
        return
    for t in parse_tables(lines, rng[0], rng[1]):
        sc, qc = col(t["header"], "Đã có"), col(t["header"], "Câu hỏi")
        if sc is None or qc is None:
            continue
        for cells, k in t["rows"]:
            topic = clean(cell(cells, 0))
            if not topic or "<" in topic:
                continue
            src, qref = clean(cell(cells, sc)), clean(cell(cells, qc))
            if src.lower() in EMPTY and qref.lower() in EMPTY:
                W.add("question", f, k + 1, "Chủ đề '%s' chưa có nguồn đã trả lời và chưa có câu hỏi" % topic)
            for qq in re.findall(r"\bQ\d+\b", qref):
                if qq not in ids:
                    W.add("question", f, k + 1, "Bảng Độ phủ trỏ tới %s nhưng file không có câu này" % qq)


def check(intent, slug, strict=False):
    intent = resolve_intent(intent)
    S = stages()
    st = S.by_slug.get(slug)
    if st is None:
        print("Không có stage '%s'. Stage hợp lệ: %s" % (slug, ", ".join(s.slug for s in S.list)))
        return 2
    if not intent.is_dir():
        print("Không thấy thư mục intent:", intent)
        return 2
    d = intent / st.dir
    files = [d / a for a in st.artifacts if (d / a).exists()]
    if not files:
        print("Chưa có artifact của %s %s trong %s, chưa có gì để kiểm." % (st.code, st.name, rel(d, intent)))
        so = load_state(intent)
        e = next((x for x in (so.stages if so else []) if x["slug"] == slug), None)
        lp = legacy_pointer(intent, e["rest"]) if e else None
        if lp:
            print("state.md trỏ stage này tới artifact của luồng cũ: %s. Lệnh check chỉ kiểm artifact theo template mới." % rel(lp, intent))
        return 2
    ctx = CheckCtx(intent, st)
    W = Warns()
    for p in files:
        check_artifact(ctx, W, st, p)
    question_checks(intent, st, W)
    print("# Kiểm máy: %s · %s %s\n" % (intent.name, st.code, st.name))
    for x in W.info:
        print("- " + x)
    print("")
    if not W.items:
        print("Không có cảnh báo.")
        return 0
    cap = 40
    for kind, title in Warns.KINDS:
        its = [w for w in W.items if w[0] == kind]
        if not its:
            continue
        print("## %s (%d)" % (title, len(its)))
        for _, fpath, line, msg in its[:cap]:
            print("- %s%s %s" % (fpath, (":%d" % line) if line else "", msg))
        if len(its) > cap:
            print("- ... còn %d cảnh báo loại này" % (len(its) - cap))
        print("")
    print("Kết luận: %d cảnh báo." % len(W.items))
    return 1 if strict else 0


# ================================================================ archive
def archive_dst(intent, slug, src, tag, day=None):
    day = day or today().strftime("%Y%m%d")
    return Path(intent) / "archive" / slug / ("%s-%s-%s.md" % (Path(src).stem, tag, day))


def archive(intent, slug, artifact, label=None):
    intent = resolve_intent(intent)
    src = Path(artifact)
    if not src.is_absolute() and not src.exists():
        src = intent / artifact
    st = stages().by_slug.get(slug)
    if not src.exists() and st and (intent / st.dir / artifact).exists():
        src = intent / st.dir / artifact
    if not src.exists():
        print("Không thấy artifact:", src)
        return 2
    fm = frontmatter(read(src))
    dst = archive_dst(intent, slug, src, label or ("v" + fm.get("version", "0")))
    if dst.exists():
        print("Đã có, không ghi đè: %s. Dùng --label để đặt tên khác." % dst)
        return 2
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(str(src), str(dst))
    print("Đã chụp:", dst)
    return 0


# ================================================================ approve
def table_line(cells):
    return "| " + " | ".join(esc(c) for c in cells) + " |"


def next_entry(entries, idx):
    """Stage kế theo thứ tự: stage đầu tiên sau idx chưa duyệt và không bỏ qua, kể cả stage đang làm dở."""
    e = next((x for x in entries[idx + 1:] if x["mark"] not in "xS"), None)
    return e or next((x for x in entries if x["mark"] not in "xS"), None)


def set_current(lines, key, value):
    rng = section_lines(lines, lambda t: t.lower() == "current")
    if not rng:
        return False
    for t in parse_tables(lines, rng[0], rng[1]):
        for cells, k in [(t["header"], t["hline"])] + t["rows"]:
            if k is not None and len(cells) >= 2 and clean(cells[0]) == key:
                lines[k] = table_line([cells[0], value] + cells[2:])
                return True
        lines.insert(t["end"], table_line([key, value]))
        return True
    return False


def published_ref(fm):
    """Nơi đăng bản đọc ngoài repo, nếu domain có đăng: khoá published, nhận cả khoá lark của bản cũ."""
    return (fm.get("published") or fm.get("lark") or "").strip()


def upsert_version(lines, stem, ver, day):
    rng = section_lines(lines, lambda t: t.lower() == "versions")
    if not rng:
        at = next((i for i, l in enumerate(lines) if re.match(r"^##\s+Log\b", l)), len(lines))
        lines[at:at] = ["## Versions", "| Artifact | Version | Status | Approved | Bản đăng |", "|---|---|---|---|---|",
                        table_line([stem, "v" + ver, "approved", day, "-"]), ""]
        return "thêm mục Versions"
    tabs = parse_tables(lines, rng[0], rng[1])
    if not tabs:
        lines.insert(rng[0] + 1, table_line([stem, "v" + ver, "approved", day, "-"]))
        return "thêm dòng"
    t = tabs[0]
    h = t["header"] or ["Artifact", "Version", "Status", "Approved", "Bản đăng"]
    vc, sc, ac = col(h, "Version"), col(h, "Status"), col(h, "Approved")
    vc, sc, ac = 1 if vc is None else vc, 2 if sc is None else sc, 3 if ac is None else ac
    for cells, k in t["rows"]:
        if clean(cell(cells, 0)) == stem:
            cells = cells + [""] * (len(h) - len(cells))
            old = clean(cells[ac])
            cells[vc], cells[sc] = "v" + ver, "approved"
            cells[ac] = ("v%s: %s · %s" % (ver, day, cells[ac].strip())) if re.search(r"v\d", old) else day
            lines[k] = table_line(cells)
            return "sửa dòng"
    row = [""] * len(h)
    row[0], row[vc], row[sc], row[ac] = stem, "v" + ver, "approved", day
    if len(h) > 4:
        row[col(h, "Bản đăng", "Lark") or 4] = "-"
    lines.insert(t["end"], table_line(row))
    return "thêm dòng"


def append_log(lines, entry):
    rng = section_lines(lines, lambda t: t.lower() == "log")
    if not rng:
        lines.extend(["", "## Log", entry])
        return
    last = rng[0]
    for k in range(rng[0] + 1, rng[1]):
        if lines[k].strip():
            last = k
    lines.insert(last + 1, entry)


def add_decision(text, row_vals):
    lines = (text or "").splitlines()
    target = None
    for t in parse_tables(lines):
        if t["header"] and clean(t["header"][0]).upper() == "DEC" and col(t["header"], "Quyết định") is not None:
            target = t
            break
    if target is None:
        hdr = ["DEC", "Ngày", "Stage", "Quyết định", "Nguyên văn", "Người quyết", "Read when"]
        lines += ["", table_line(hdr), "|" + "---|" * len(hdr), table_line([row_vals.get(k, "") for k in hdr])]
        return "\n".join(lines) + "\n", table_line([row_vals.get(k, "") for k in hdr])
    h = target["header"]
    row = []
    for name in h:
        key = clean(name)
        row.append(next((v for k, v in row_vals.items() if k.lower() == key.lower()), ""))
    line = table_line(row)
    lines.insert(target["end"], line)
    return "\n".join(lines) + "\n", line


def next_dec(text):
    nums = [int(m) for t in parse_tables((text or "").splitlines()) for cells, _ in t["rows"]
            for m in re.findall(r"^DEC(\d+)$", clean(cell(cells, 0)))]
    return "DEC%d" % ((max(nums) if nums else 0) + 1)


def norm_words(t):
    t = unicodedata.normalize("NFC", t or "").casefold()
    t = re.sub(r"[\"“”'‘’`]", "", t)
    return re.sub(r"\s+", " ", t).strip()


def human_turns():
    """Lượt người thật do engine/scripts/po-hook.py ghi vào .po/turns.jsonl: [(thời điểm, nội dung)]. None khi chưa có sổ."""
    text = read(TURNS)
    if text is None:
        return None
    out = []
    for ln in text.splitlines():
        try:
            d = json.loads(ln)
            ts = datetime.datetime.strptime(str(d["ts"])[:19], "%Y-%m-%dT%H:%M:%S")
        except (ValueError, KeyError, TypeError):
            continue
        out.append((ts, str(d.get("text") or "")))
    return out


NEGATION = ("chưa", "không", "ko", "đừng", "khoan", "chẳng", "chớ", "no", "not", "dont", "don't", "never")


def said(w, t):
    """Lời w có trong lượt t: khớp nguyên từ, và ba từ ngay trước không có từ phủ định như "chưa duyệt", "không ok"."""
    for m in re.finditer(r"(?<!\w)%s(?!\w)" % re.escape(w), t):
        before = re.findall(r"\w+(?:'\w+)?", t[:m.start()])[-3:]
        if not any(x in NEGATION for x in before):
            return True
    return False


NO_TURNS = ("không thấy sổ lượt người %s. Lời %s phải do PO nói. Hook ghi sổ chỉ chạy khi Claude Code mở đúng thư mục gốc "
            "của repo này: VS Code mở folder repo, hoặc chạy claude trong thư mục repo; mở ở thư mục cha hay thêm repo như "
            "thư mục phụ thì hook trong .claude/settings.json không chạy. Không mở lại được thì PO tự chạy lệnh này trong terminal.")


def presence(words, since, label):
    """Lời PO phải có nguyên văn trong một lượt người ghi sau mốc since, như HUMAN_TURN của AWS AI-DLC.
    Trả None khi đạt, câu lý do khi không. PO tự gõ lệnh trong terminal thì coi là có mặt."""
    if sys.stdin.isatty() and sys.stdout.isatty():
        return None
    turns = human_turns()
    if turns is None:
        return NO_TURNS % (show(TURNS), label)
    w = norm_words(words)
    if len(w) < 2:
        return "lời %s quá ngắn để đối chiếu với lời PO." % label
    since = since.replace(microsecond=0)  # sổ ghi tới giây
    for ts, text in turns:
        if ts >= since and said(w, norm_words(text)):
            return None
    return ("không thấy lời %s \"%s\" trong lượt nào của PO từ %s, lúc artifact được sửa lần cuối. Trình gate, chờ PO trả lời, "
            "sau đó chép đúng lời PO vào tham số." % (label, (words or "").strip(), since.strftime("%H:%M %d/%m/%Y")))


def stage_artifacts(intent, st, fallback=None):
    d = Path(intent) / st.dir
    arts = [d / a for a in st.artifacts if (d / a).exists()]
    return arts or ([fallback] if fallback is not None and Path(fallback).exists() else [])


def machine_warnings(intent, st):
    """Số cảnh báo của po-tools.py check cho stage, trừ mã biến mất vì approve xét riêng; 0 khi chưa có artifact."""
    files = [p for p in stage_artifacts(intent, st)]
    if not files:
        return 0
    ctx, W = CheckCtx(intent, st), Warns()
    for p in files:
        check_artifact(ctx, W, st, p)
    question_checks(intent, st, W)
    return len([w for w in W.items if w[0] not in Warns.GATE_ONLY])


def art_digest(intent, arts):
    h = hashlib.sha256()
    for p in sorted(arts):
        h.update(rel(p, intent).encode("utf-8") + b"\0" + norm_body(read(p)).encode("utf-8") + b"\0")
    return h.hexdigest()


def review_files(intent, slug):
    d = Path(intent) / "reviews"
    out = []
    if d.is_dir():
        for p in d.glob("review-%s-*.md" % slug):
            m = re.fullmatch(r"review-%s-(\d+)\.md" % re.escape(slug), p.name)
            if m:
                out.append((int(m.group(1)), p))
    return sorted(out)


def reviewer_needed(so, st):
    """Stage có bật AI Reviewer với profile của intent, và state.md không tắt reviewer."""
    if switch_value(so.text, "reviewer") == "off":
        return False
    prof = clean(so.fm.get("profile", "")).upper()[:1]
    return st.code in stages().reviewers.get(prof, [])


def review_gap(intent, st, arts):
    """None khi lần review mới nhất có Verdict và ứng với đúng bản artifact hiện tại; không thì câu lý do."""
    revs = review_files(intent, st.slug)
    if not revs:
        return "%s %s bật AI Reviewer nhưng reviews/ chưa có file review nào của stage này." % (st.code, st.name)
    n, rp = revs[-1]
    if not re.search(r"Verdict\W*\s*(READY|NOT-READY)", read(rp) or ""):
        return "%s chưa có dòng Verdict." % rel(rp, intent)
    dg = read(rp.with_suffix(".digest"))
    m = re.search(r"sha256 ([0-9a-f]{64})", dg or "")
    if not m:
        return ("%s không có bản ghi artifact lúc review, nên không biết review ứng với bản nào. Trước khi gọi reviewer, chạy "
                "po-tools.py review-start." % rel(rp, intent))
    if m.group(1) != art_digest(intent, arts):
        return "artifact đã đổi sau review lần %02d; theo review-protocol phải review lại trước khi trình gate." % n
    return None


def review_start(intent, slug):
    """Ghi dấu artifact trước khi gọi AI Reviewer: reviews/review-<slug>-NN.digest, để approve biết review ứng với bản nào."""
    intent = resolve_intent(intent)
    st = stages().by_slug.get(slug)
    if st is None:
        print("Không có stage '%s'." % slug)
        return 2
    arts = stage_artifacts(intent, st)
    if not arts:
        print("Chưa có artifact của %s %s trong %s, chưa có gì để review." % (st.code, st.name, rel(intent / st.dir, intent)))
        return 2
    revs = review_files(intent, slug)
    n = (revs[-1][0] + 1) if revs else 1
    dst = intent / "reviews" / ("review-%s-%02d.digest" % (slug, n))
    dst.parent.mkdir(parents=True, exist_ok=True)
    write(dst, "sha256 %s\nartifacts: %s\ncreated: %s\n" % (art_digest(intent, arts), ", ".join(rel(a, intent) for a in arts),
                                                         now().strftime("%Y-%m-%d %H:%M")))
    print("Review lần %02d của %s %s. Đã ghi %s." % (n, st.code, st.name, rel(dst, intent)))
    print("Reviewer ghi kết quả vào reviews/review-%s-%02d.md. Artifact đổi sau mốc này thì approve đòi review lại." % (slug, n))
    return 0


def gate_items(intent, st, path):
    """Mục approve không cho qua bằng một lời chấp nhận chung: (mã, loại, nội dung).
    Câu chặn chưa trả lời, theo bước 4 của stage protocol AWS; GAP và ORPHAN của trace ở 2.4: mục tiêu, phạm vi, story,
    rule mới; mã có ở bản đã duyệt mà bản này không còn."""
    out = []
    qs, v2 = parse_questions(read(Path(intent) / st.dir / st.questions))
    for q in qs:
        if q["blocking"] and not q["answered"]:
            out.append((q["id"], "câu chặn chưa trả lời", snippet(q["title"], 60)))
    if st.slug == "story-breakdown":
        tr = trace_findings(intent)
        if tr is not None:
            for kind in ("gaps", "orphans"):
                for x in tr[kind]:
                    m = re.match(r"(ST\d+|BR\d+|O\d+|S\d+)\b", x)
                    if m:
                        out.append((m.group(1), "GAP" if kind == "gaps" else "ORPHAN", x))
    chg = id_changes(intent, st.slug, path)
    if chg:
        for g in chg[1]:
            out.append((g, "mã biến mất", "có ở bản v%s, bản này không còn" % chg[0]))
    return out


def approve(intent, slug, words, who=None, version=None, dry=False, accept_warnings=None, accept_review_gap=None,
            accept_items=None, item_words=None):
    intent = resolve_intent(intent)
    S = stages()
    st = S.by_slug.get(slug)
    if st is None:
        print("Không có stage '%s'. Stage hợp lệ: %s" % (slug, ", ".join(s.slug for s in S.list)))
        return 2
    so = load_state(intent)
    if so is None:
        print("Không thấy state.md trong", intent)
        return 2
    idx = next((k for k, e in enumerate(so.stages) if e["slug"] == slug), None)
    if idx is None:
        print("state.md không có dòng của stage %s. Thêm stage vào state.md trước khi duyệt." % slug)
        return 2
    e = so.stages[idx]
    if e["mark"] != "?":
        why = {" ": "chưa làm", "-": "đang làm, chưa trình gate", "R": "đang sửa sau Request Changes, phải trình lại gate trước",
               "x": "đã duyệt rồi", "S": "đang bỏ qua"}.get(e["mark"], "không ở trạng thái chờ duyệt")
        print("Không ghi duyệt: %s %s đang [%s], %s. Chỉ duyệt được stage đang [?] chờ duyệt." % (e["code"], st.name, e["mark"], why))
        return 2
    if not (words or "").strip():
        print("Thiếu --words: cần lời duyệt nguyên văn của PO.")
        return 2
    lp = legacy_pointer(intent, e["rest"])
    path = lp if lp is not None and lp.exists() else intent / st.dir / st.main
    text = read(path)
    if text is None:
        print("Không thấy artifact để duyệt:", rel(path, intent))
        return 2
    arts = stage_artifacts(intent, st, path)
    since = datetime.datetime.fromtimestamp(max(p.stat().st_mtime for p in arts))
    msg = presence(words, since, "duyệt")
    if msg:
        print("Không ghi duyệt: " + msg)
        return 2
    notes, said = [], [words.strip()]
    items = gate_items(intent, st, path)
    acc = set(x.strip().upper() for x in re.split(r"[,\s]+", accept_items or "") if x.strip())
    left = [it for it in items if it[0].upper() not in acc]
    if left:
        ids = []
        for it in left:
            if it[0] not in ids:
                ids.append(it[0])
        print("Không ghi duyệt: còn %d mục phải sửa, hoặc PO quyết từng mục:" % len(left))
        for i_, kind, txt in left:
            print("- %s, %s: %s" % (i_, kind, txt))
        print("Sửa artifact hoặc trả lời câu hỏi. PO quyết giữ nguyên từng mục, như hoãn câu chặn hay nhận GAP, thì thêm "
              "--accept-items \"%s\" --item-words \"<lời PO có nêu từng mã>\"." % ",".join(ids))
        return 2
    used = []
    for it in items:
        if it[0] not in used:
            used.append(it[0])
    if used:
        msg = presence(item_words, since, "quyết từng mục") if (item_words or "").strip() else "thiếu --item-words, lời PO quyết từng mục."
        if msg:
            print("Không ghi duyệt: " + msg)
            return 2
        nw = norm_words(item_words)
        miss = [x for x in used if not re.search(r"(?<!\w)%s(?!\w)" % re.escape(x.lower()), nw)]
        if miss:
            print("Không ghi duyệt: lời PO ở --item-words phải nêu từng mã được quyết; thiếu %s." % ", ".join(miss))
            return 2
        notes.append("quyết từng mục: %s" % ", ".join(used))
        said.append(item_words.strip())
    nwarn = machine_warnings(intent, st)
    if nwarn:
        if not (accept_warnings or "").strip():
            print("Không ghi duyệt: kiểm máy còn %d cảnh báo. Xem bằng python3 engine/scripts/po-tools.py check intents/%s %s. "
                  "Sửa, hoặc trình cho PO; PO chấp nhận thì thêm --accept-warnings \"<lời PO>\"." % (nwarn, intent.name, slug))
            return 2
        msg = presence(accept_warnings, since, "chấp nhận cảnh báo")
        if msg:
            print("Không ghi duyệt: " + msg)
            return 2
        notes.append("chấp nhận %d cảnh báo kiểm máy" % nwarn)
        said.append(accept_warnings.strip())
    if reviewer_needed(so, st):
        gap = review_gap(intent, st, arts)
        if gap:
            if not (accept_review_gap or "").strip():
                print("Không ghi duyệt: %s PO quyết duyệt không review lại thì thêm --accept-review-gap \"<lời PO>\"." % gap)
                return 2
            msg = presence(accept_review_gap, since, "duyệt không review lại")
            if msg:
                print("Không ghi duyệt: " + msg)
                return 2
            notes.append("duyệt khi review không ứng với bản hiện tại")
            said.append(accept_review_gap.strip())
    stem = path.stem
    cur = frontmatter(text).get("version", "")
    if version:
        if not re.fullmatch(r"\d+\.\d+", version):
            print("--version phải có dạng X.Y, ví dụ 1.0")
            return 2
        newv = version
    else:
        prev = approved_versions(intent, slug, stem)
        if not prev:
            newv = "1.0"
        else:
            last, c = prev[-1], ver_tuple(cur)
            newv = fmt_ver(c) if c and c > last else "%d.%d" % (last[0], (last[1] if len(last) > 1 else 0) + 1)
    t_now = now()
    stamp, day = t_now.strftime("%Y-%m-%d %H:%M"), t_now.strftime("%Y-%m-%d")
    approved_at = t_now.strftime("%Y-%m-%dT%H:%M")
    dst = archive_dst(intent, slug, path, "v" + newv, t_now.strftime("%Y%m%d"))
    if dst.exists():
        print("Không ghi duyệt: bản chụp %s đã có, script không ghi đè. Kiểm lại version, hoặc dùng --version." % rel(dst, intent))
        return 2
    who = (who or git_user() or "PO").strip()
    fm_up = [("version", newv), ("status", "approved"), ("approved_at", approved_at)]
    bumps = input_bumps(intent, text, since)
    if bumps:
        inp = frontmatter(text).get("inputs", "")
        for a, b in bumps:
            inp = re.sub(r"(?<![A-Za-z0-9_.-])%s(?![\d.])" % re.escape(a).replace("@", "@v?"), b, inp, count=1)
        fm_up.append(("inputs", inp))
    new_art = set_frontmatter(text, fm_up)

    dec_text = read(intent / "decisions.md") or "# Decisions: %s\n" % intent.name
    dec_id = next_dec(dec_text)
    quoted = " · ".join(w if (w[:1] in "\"“" and w[-1:] in "\"”" and len(w) > 1) else '"%s"' % w for w in said)
    new_dec, dec_line = add_decision(dec_text, {"DEC": dec_id, "Ngày": stamp, "Stage": e["code"],
                                                "Quyết định": "Approve %s, %s v%s%s" % (st.name, path.name, newv, "".join("; " + x for x in notes)),
                                                "Nguyên văn": quoted, "Người quyết": who, "Read when": slug})

    lines = so.text.splitlines()
    lines[e["line"]] = lines[e["line"]].replace("- [?]", "- [x]", 1)
    entries = [dict(x) for x in so.stages]
    entries[idx]["mark"] = "x"
    nxt = next_entry(entries, idx)
    if nxt:
        cur_stage = "%s %s" % (nxt["code"], nxt["slug"])
        action = ("Làm tiếp %s" if nxt["mark"] in "-R" else ("Trình gate %s" if nxt["mark"] == "?" else "Bắt đầu %s")) % entry_label(nxt)
    else:
        cur_stage, action = "Mọi stage của profile đã duyệt", "Chạy /po-stories để sinh brief và đẩy story lên Jira"
    set_current(lines, "Stage", cur_stage)
    set_current(lines, "Next action", action)
    vchange = upsert_version(lines, stem, newv, day)
    log = "- %s %s approved v%s bởi %s" % (stamp, e["code"], newv, who)
    append_log(lines, log)
    new_state = "\n".join(lines) + "\n"
    prog = progress_line(entries, entries[idx], nxt)

    print(("Chạy thử, chưa ghi gì. Các thay đổi sẽ là:" if dry else "Đã duyệt %s %s: %s v%s." % (e["code"], st.name, path.name, newv)))
    print("- %s: version %s (trước là %s), status approved, approved_at %s" % (rel(path, intent), newv, cur or "chưa có", approved_at))
    for a, b in bumps:
        print("- %s: inputs: %s thành %s, vì %s duyệt sau lần sửa cuối của artifact này" % (rel(path, intent), a, b, b.split("@")[0]))
    print("- Chụp archive: %s" % rel(dst, intent))
    print("- decisions.md thêm %s:\n  %s" % (dec_id, dec_line))
    print("- state.md: %s [?] thành [x]; Versions %s %s v%s approved %s" % (e["code"], vchange, stem, newv, day))
    print("- state.md Log: %s" % log)
    print("- state.md Current: Stage = %s; Next action = %s" % (cur_stage, action))
    if not dry:
        write(path, new_art)
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(str(path), str(dst))
        write(intent / "decisions.md", new_dec)
        write(so.path, new_state)
    print(prog)
    if slug == "story-breakdown":
        tag = "%s/%s-v%s" % (intent.name, stem, newv)
        print("Gợi ý tag git cho bản bàn giao: %s" % tag)
        print('Sau khi commit: git tag -a %s -m "%s v%s đã duyệt" && git push origin %s' % (tag, stem, newv, tag))
    return 0


# ================================================================ quyết định của PO ngoài gate
# Theo ENGINE_OWNED_STATE_TRANSITIONS của AWS AI-DLC: bỏ qua stage, đổi profile, tắt nghi thức, nhận change request,
# mở lại stage đã duyệt là chuyển trạng thái do engine làm, cần lượt người thật. Hook chặn AI sửa tay các dòng này.
RECENT_TURNS = 3
SWITCH_KEYS = {"reviewer": "reviewer", "summary": "summary confirmation", "learnings": "learnings"}
CR_ACTIONS = {"nhan": "Nhận", "hoan": "Hoãn", "bac": "Bác", "dong": "Đóng"}
GUARD_ROWS = ("Profile", "Switches", "Open CR")


def presence_recent(words, label):
    """Lời PO cho một quyết định ngoài gate: có nguyên văn trong một trong RECENT_TURNS lượt người gần nhất."""
    if sys.stdin.isatty() and sys.stdout.isatty():
        return None
    turns = human_turns()
    if turns is None:
        return NO_TURNS % (show(TURNS), label)
    w = norm_words(words)
    if len(w) < 2:
        return "lời %s quá ngắn để đối chiếu với lời PO." % label
    for _, text in turns[-RECENT_TURNS:]:
        if said(w, norm_words(text)):
            return None
    return ("không thấy lời %s \"%s\" trong %d lượt gần nhất của PO. Hỏi PO, chờ PO trả lời, sau đó chép đúng lời PO vào --words."
            % (label, (words or "").strip(), RECENT_TURNS))


def state_view(text):
    """Phần state.md do engine giữ: dấu của từng stage, profile, các dòng Profile, Switches, Open CR."""
    lines = (text or "").splitlines()
    marks, rows = {}, {}
    for ln in lines:
        m = STAGE_LINE.match(ln)
        if m:
            marks[m.group(3)] = m.group(1)
        r = re.match(r"^\|\s*(%s)\s*\|(.*)\|\s*$" % "|".join(re.escape(x) for x in GUARD_ROWS), ln)
        if r:
            rows[r.group(1)] = clean(r.group(2))
    return {"marks": marks, "profile": clean(frontmatter(text).get("profile", "")), "rows": rows}


def state_guard(old, new):
    """Câu lý do khi lần sửa tay state.md đổi phần do engine giữ; None khi được phép."""
    a, b = state_view(old), state_view(new)
    for slug, m in a["marks"].items():
        n = b["marks"].get(slug)
        if n == m:
            continue
        if n is None:
            return ("Không xoá dòng stage %s khỏi state.md. Bỏ qua stage thì PO quyết và chạy po-tools.py skip; "
                    "đổi profile thì chạy po-tools.py profile." % slug)
        if n == "x":
            return ("Chỉ python3 engine/scripts/po-tools.py approve được đánh dấu stage đã duyệt [x], sau khi PO duyệt ở gate. "
                    "Đánh [?] khi trình gate, chờ PO trả lời, sau đó chạy approve với lời PO.")
        if m == "x":
            return ("Stage %s đã duyệt. Mở lại phải do PO quyết: change request thì chạy po-tools.py cr <intent> CR<n> nhan "
                    "--reopen %s --words \"<lời PO>\"; ghi nhầm Approve thì chạy po-tools.py reopen." % (slug, slug))
        if n == "S":
            return ("Bỏ qua stage %s phải do PO quyết: hỏi PO, sau đó chạy python3 engine/scripts/po-tools.py skip <intent> %s "
                    "--words \"<lời PO>\" --reason \"<lý do>\"." % (slug, slug))
    for slug, n in b["marks"].items():
        if slug not in a["marks"] and n not in " -":
            return "Dòng stage mới %s chỉ thêm ở trạng thái [ ]; các trạng thái khác do lệnh của po-tools.py ghi." % slug
    if a["profile"] != b["profile"] or a["rows"].get("Profile") != b["rows"].get("Profile"):
        return ("Đổi profile phải do PO quyết: hỏi PO, sau đó chạy python3 engine/scripts/po-tools.py profile <intent> <M|L> "
                "--words \"<lời PO>\" --reason \"<lý do>\".")
    if a["rows"].get("Switches") != b["rows"].get("Switches"):
        return ("Bật, tắt nghi thức phải do PO quyết: chạy python3 engine/scripts/po-tools.py switch <intent> "
                "<reviewer|summary|learnings> <on|off> --words \"<lời PO>\".")
    if a["rows"].get("Open CR") != b["rows"].get("Open CR"):
        return ("Dòng Open CR do po-tools.py cr ghi khi PO quyết Nhận hoặc Đóng một change request. "
                "Ghi CR mới vào decisions.md với trạng thái Chờ quyết, trình PO, sau đó chạy lệnh cr.")
    return None


def cr_rows(text):
    """{mã CR: trạng thái} từ bảng Change requests của decisions.md."""
    out = {}
    for t in parse_tables((text or "").splitlines()):
        sc = col(t["header"], "Trạng thái")
        if not t["header"] or clean(cell(t["header"], 0)).upper() != "CR" or sc is None:
            continue
        for cells, k in t["rows"]:
            cid = clean(cell(cells, 0))
            if re.fullmatch(r"CR-?\d+", cid):
                out[cid] = (clean(cell(cells, sc)), k, sc)
    return out


def cr_guard(old, new):
    """Câu lý do khi lần sửa tay decisions.md đổi trạng thái CR; None khi được phép."""
    a, b = cr_rows(old), cr_rows(new)
    for cid, (s, _, _) in a.items():
        if cid not in b:
            return "Không xoá dòng %s khỏi bảng Change requests." % cid
        if b[cid][0] != s:
            return ("Trạng thái của %s do PO quyết: chạy python3 engine/scripts/po-tools.py cr <intent> %s <nhan|hoan|bac|dong> "
                    "--words \"<lời PO>\"." % (cid, cid))
    for cid, (s, _, _) in b.items():
        if cid not in a and s.lower() not in EMPTY and not s.lower().startswith(("chờ", "đề xuất")):
            return "CR mới ghi trạng thái Chờ quyết; Nhận, Hoãn, Bác do lệnh po-tools.py cr ghi sau khi PO quyết."
    return None


def switch_value(text, key):
    row = state_view(text)["rows"].get("Switches", "")
    m = re.search(r"%s:\s*(on|off)" % re.escape(SWITCH_KEYS.get(key, key)), row, re.I)
    return m.group(1).lower() if m else None


def profile_stages():
    """{profile: [mã stage]} từ cột Stage của bảng Ba profile trong profiles.md."""
    out = {}
    for t in parse_tables((read(PROFILES_MD) or "").splitlines()):
        pc, sc = col(t["header"], "Profile"), col(t["header"], "Stage")
        if pc is None or sc is None:
            continue
        for cells, _ in t["rows"]:
            p = clean(cell(cells, pc)).strip("*")
            if p:
                out[p] = re.findall(r"\d+\.\d+", cell(cells, sc))
    return out


def po_decision(intent, so, lines, code, slug, what, words, who, log):
    """Ghi state.md đã sửa và một DEC cho quyết định ngoài gate. Trả mã DEC."""
    t_now = now()
    stamp = t_now.strftime("%Y-%m-%d %H:%M")
    dec_text = read(intent / "decisions.md") or "# Decisions: %s\n" % intent.name
    dec_id = next_dec(dec_text)
    new_dec, _ = add_decision(dec_text, {"DEC": dec_id, "Ngày": stamp, "Stage": code, "Quyết định": what,
                                         "Nguyên văn": "-" if words == "-" else '"%s"' % words.strip().strip('"“”'),
                                         "Người quyết": who, "Read when": slug})
    append_log(lines, "- %s %s bởi %s, %s" % (stamp, log, who, dec_id))
    write(so.path, "\n".join(lines) + "\n")
    write(intent / "decisions.md", new_dec)
    return dec_id


def decision_prelude(intent, words, label):
    intent = resolve_intent(intent)
    so = load_state(intent)
    if so is None:
        print("Không thấy state.md trong", intent)
        return None, None
    if not (words or "").strip():
        print("Thiếu --words: cần lời của PO, nguyên văn.")
        return None, None
    msg = presence_recent(words, label)
    if msg:
        print("Không ghi: " + msg)
        return None, None
    return intent, so


def find_entry(so, slug):
    S = stages()
    st = S.by_slug.get(slug)
    if st is None:
        print("Không có stage '%s'. Stage hợp lệ: %s" % (slug, ", ".join(s.slug for s in S.list)))
        return None, None
    idx = next((k for k, e in enumerate(so.stages) if e["slug"] == slug), None)
    if idx is None:
        print("state.md không có dòng của stage %s." % slug)
        return None, None
    return st, idx


def skip_cmd(intent, slug, words, reason, who=None):
    """Bỏ qua một stage chưa làm hoặc đang làm, khi PO quyết. Stage có Execution conditional mà điều kiện không xảy ra
    thì AI ghi được không cần lời PO, theo stage-protocol.md; vẫn có DEC và Log."""
    if not (reason or "").strip():
        print("Thiếu --reason: lý do bỏ qua, ghi vào state.md.")
        return 2
    st0 = stages().by_slug.get(slug)
    cond = st0 is not None and clean(st0.meta.get("Execution", "")).lower().startswith("conditional")
    if cond and not (words or "").strip():
        intent = resolve_intent(intent)
        so = load_state(intent)
        if so is None:
            print("Không thấy state.md trong", intent)
            return 2
        words, who = "-", "AI, theo điều kiện của stage"
    else:
        if not (words or "").strip() and st0 is not None:
            print("Thiếu --words. %s %s luôn chạy với profile này; bỏ qua phải do PO quyết." % (st0.code, st0.name))
            return 2
        intent, so = decision_prelude(intent, words, "bỏ qua stage")
        if so is None:
            return 2
    st, idx = find_entry(so, slug)
    if st is None:
        return 2
    e = so.stages[idx]
    if e["mark"] not in " -":
        print("Không bỏ qua được: %s %s đang [%s]. Chỉ bỏ qua stage chưa làm [ ] hoặc đang làm [-]." % (e["code"], st.name, e["mark"]))
        return 2
    lines = so.text.splitlines()
    lines[e["line"]] = "- [S] %s %s · %s" % (e["code"], e["slug"], reason.strip())
    entries = [dict(x) for x in so.stages]
    entries[idx]["mark"] = "S"
    cur = clean(so.current.get("Stage", ("", None))[0])
    if cur.startswith(e["code"] + " ") or cur == e["code"]:
        nxt = next_entry(entries, idx)
        set_current(lines, "Stage", "%s %s" % (nxt["code"], nxt["slug"]) if nxt else "Mọi stage của profile đã xong")
        set_current(lines, "Next action", ("Bắt đầu %s" % entry_label(nxt)) if nxt else "Không còn stage nào")
    who = (who or git_user() or "PO").strip()
    dec = po_decision(intent, so, lines, e["code"], slug, "Bỏ qua %s %s: %s%s" % (e["code"], st.name, reason.strip(),
                      ", điều kiện chạy không xảy ra" if words == "-" else ""), words, who, "%s skipped" % e["code"])
    print("Đã bỏ qua %s %s, ghi %s." % (e["code"], st.name, dec))
    print(progress_line(entries, entries[idx], next_entry(entries, idx)))
    return 0


def profile_cmd(intent, prof, words, reason, who=None):
    """Đổi profile khi PO quyết: stage của profile mới chưa có thì thêm [ ], stage ngoài profile chưa làm thì thành [S]."""
    prof = (prof or "").strip().upper()
    plist = profile_stages()
    if prof not in plist:
        print("Profile phải là một trong %s." % ", ".join(sorted(plist)))
        return 2
    if not (reason or "").strip():
        print("Thiếu --reason: lý do đổi profile.")
        return 2
    intent, so = decision_prelude(intent, words, "đổi profile")
    if so is None:
        return 2
    old = clean(so.fm.get("profile", "")).upper()[:1]
    if old == prof:
        print("Intent đang ở profile %s, không đổi gì." % prof)
        return 2
    want = plist[prof]
    S = stages()
    order = [x.code for x in S.list]
    lines = so.text.splitlines()
    changes = []
    have = set(e["code"] for e in so.stages)
    for e in so.stages:
        if e["code"] not in want and e["mark"] in " -":
            lines[e["line"]] = "- [S] %s %s · ngoài profile %s" % (e["code"], e["slug"], prof)
            changes.append("%s thành [S]" % e["code"])
        elif e["code"] in want and e["mark"] == "S" and "ngoài profile" in e["rest"]:
            lines[e["line"]] = "- [ ] %s %s" % (e["code"], e["slug"])
            changes.append("%s thành [ ]" % e["code"])
    for c in [x for x in order if x in want and x not in have]:
        st = S.by_code.get(c)
        if st is None:
            continue
        same = []
        for i, ln in enumerate(lines):
            m = STAGE_LINE.match(ln)
            if m and m.group(2) in order and order.index(m.group(2)) < order.index(c) and S.by_code[m.group(2)].phase == st.phase:
                same.append(i)
        if same:
            at = max(same) + 1
        else:
            hd = next((i for i, ln in enumerate(lines) if re.match(r"^###\s+%s\b" % re.escape(st.phase.upper()), ln)), None)
            if hd is None:
                hd = next((i for i, ln in enumerate(lines) if re.match(r"^##\s+Current\b", ln)), len(lines))
                lines[hd:hd] = ["### %s" % st.phase.upper()]
            at = hd + 1
        lines.insert(at, "- [ ] %s %s" % (st.code, st.slug))
        changes.append("thêm %s" % c)
    lines = set_frontmatter("\n".join(lines), [("profile", prof)]).splitlines()
    for i, ln in enumerate(lines):
        if re.match(r"^\|\s*Profile\s*\|", ln):
            lines[i] = table_line(["Profile", "%s, lý do: %s" % (prof, reason.strip())])
    who = (who or git_user() or "PO").strip()
    dec = po_decision(intent, so, lines, "-", "profile", "Đổi profile %s thành %s: %s. %s" % (old or "?", prof, reason.strip(),
                      "; ".join(changes) or "không đổi stage"), words, who, "profile %s thành %s" % (old or "?", prof))
    print("Đã đổi profile %s thành %s, ghi %s. %s." % (old or "?", prof, dec, "; ".join(changes) or "Không đổi stage nào"))
    return 0


def switch_cmd(intent, key, val, words, who=None):
    """Bật, tắt summary confirmation, reviewer, learnings cho intent này khi PO quyết."""
    key, val = (key or "").strip().lower(), (val or "").strip().lower()
    if key not in SWITCH_KEYS or val not in ("on", "off"):
        print("Cú pháp: switch <intent> <%s> <on|off> --words \"<lời PO>\"." % "|".join(SWITCH_KEYS))
        return 2
    intent, so = decision_prelude(intent, words, "đổi nghi thức")
    if so is None:
        return 2
    name = SWITCH_KEYS[key]
    lines = so.text.splitlines()
    k = next((i for i, ln in enumerate(lines) if re.match(r"^\|\s*Switches\s*\|", ln)), None)
    if k is None:
        at = next((i + 1 for i, ln in enumerate(lines) if re.match(r"^\|\s*Profile\s*\|", ln)), None)
        if at is None:
            print("state.md không có bảng đầu với dòng Profile để thêm dòng Switches.")
            return 2
        lines.insert(at, table_line(["Switches", "%s: %s" % (name, val)]))
    else:
        cells = split_cells(lines[k])
        v = cell(cells, 1)
        if re.search(r"%s:\s*(on|off)" % re.escape(name), v, re.I):
            if re.search(r"%s:\s*%s\b" % (re.escape(name), val), v, re.I):
                print("%s đang %s, không đổi gì." % (name, val))
                return 2
            v = re.sub(r"(%s:\s*)(on|off)" % re.escape(name), r"\g<1>" + val, v, flags=re.I)
        else:
            v = (v.strip() + " · " if v.strip() else "") + "%s: %s" % (name, val)
        lines[k] = table_line(["Switches", v.strip()] + cells[2:])
    who = (who or git_user() or "PO").strip()
    dec = po_decision(intent, so, lines, "-", "switch", "Đặt %s: %s cho intent này" % (name, val), words, who, "%s %s" % (name, val))
    print("Đã đặt %s: %s, ghi %s." % (name, val, dec))
    return 0


def cr_cmd(intent, cid, action, words, reopen=None, who=None):
    """Ghi quyết định của PO về một change request: Nhận kèm mở lại stage, Hoãn, Bác, Đóng."""
    action = (action or "").strip().lower()
    if action not in CR_ACTIONS:
        print("Quyết định phải là một trong: %s." % ", ".join(CR_ACTIONS))
        return 2
    intent, so = decision_prelude(intent, words, "quyết change request")
    if so is None:
        return 2
    dtext = read(intent / "decisions.md") or ""
    rows = cr_rows(dtext)
    cid = (cid or "").strip().upper()
    if cid not in rows:
        print("decisions.md chưa có %s trong bảng Change requests. Thêm dòng CR với trạng thái Chờ quyết trước." % cid)
        return 2
    status, k, sc = rows[cid]
    lines = so.text.splitlines()
    open_now = [x for x in re.split(r"[,\s]+", clean(so.current.get("Open CR", ("", None))[0])) if re.fullmatch(r"CR-?\d+", x, re.I)]
    reopened = []
    if action == "nhan":
        slugs = [x for x in re.split(r"[,\s]+", reopen or "") if x]
        if not slugs:
            print("Nhận CR phải kèm --reopen <stage-slug>[,<stage-slug>]: các stage mở lại để sửa, theo change-request.md mục 2.")
            return 2
        for slug in slugs:
            st, idx = find_entry(so, slug)
            if st is None:
                return 2
            e = so.stages[idx]
            if e["mark"] != "x":
                print("%s %s đang [%s], chưa duyệt nên sửa được không cần mở lại." % (e["code"], st.name, e["mark"]))
                return 2
            lines[e["line"]] = "- [R] %s %s%s · mở lại theo %s" % (e["code"], e["slug"], e["rest"], cid)
            reopened.append(e)
        first = min(reopened, key=lambda e: code_key(e["code"]))
        set_current(lines, "Stage", "%s %s" % (first["code"], first["slug"]))
        set_current(lines, "Next action", "Sửa %s theo %s, trình lại gate" % (entry_label(first), cid))
        set_current(lines, "Open CR", ", ".join(open_now + [cid]) if cid not in open_now else ", ".join(open_now))
    elif action == "dong":
        if not status.lower().startswith("nhận"):
            print("Chỉ đóng CR đã Nhận; %s đang '%s'." % (cid, status or "trống"))
            return 2
        left = [e for e in so.stages if e["mark"] in "R?-" and cid in e["rest"]]
        if left:
            print("Không đóng được %s: stage mở lại theo CR này chưa duyệt lại: %s." % (cid, ", ".join(entry_label(e) for e in left)))
            return 2
        rest = [x for x in open_now if x.upper() != cid]
        set_current(lines, "Open CR", ", ".join(rest) if rest else "none")
    elif status and not status.lower().startswith("chờ"):
        print("%s đang '%s'; Hoãn, Bác chỉ ghi cho CR đang Chờ quyết." % (cid, status))
        return 2
    label = CR_ACTIONS[action]
    dl = dtext.splitlines()
    cells = split_cells(dl[k])
    cells = cells + [""] * (sc + 1 - len(cells))
    cells[sc] = label
    dl[k] = table_line(cells)
    write(intent / "decisions.md", "\n".join(dl) + "\n")
    who = (who or git_user() or "PO").strip()
    what = "%s %s%s" % (cid, label, (", mở lại " + ", ".join(entry_label(e) for e in reopened)) if reopened else "")
    dec = po_decision(intent, so, lines, reopened[0]["code"] if reopened else "-", "change-request", what, words, who, what)
    print("Đã ghi %s, %s." % (what, dec))
    if reopened:
        print("Chụp bản trước khi sửa: python3 engine/scripts/po-tools.py archive intents/%s <stage-slug> <artifact> --label pre-%s" % (intent.name, cid))
    return 0


def reopen_cmd(intent, slug, words, reason, who=None):
    """Đưa stage đã duyệt về [?] khi PO nói đã ghi nhầm Approve; bản chụp archive giữ nguyên."""
    if not (reason or "").strip():
        print("Thiếu --reason.")
        return 2
    intent, so = decision_prelude(intent, words, "mở lại gate")
    if so is None:
        return 2
    st, idx = find_entry(so, slug)
    if st is None:
        return 2
    e = so.stages[idx]
    if e["mark"] != "x":
        print("%s %s đang [%s], không phải stage đã duyệt." % (e["code"], st.name, e["mark"]))
        return 2
    lines = so.text.splitlines()
    lines[e["line"]] = "- [?] %s %s%s" % (e["code"], e["slug"], e["rest"])
    set_current(lines, "Stage", "%s %s" % (e["code"], e["slug"]))
    set_current(lines, "Next action", "Trình lại gate %s" % entry_label(e))
    who = (who or git_user() or "PO").strip()
    dec = po_decision(intent, so, lines, e["code"], slug, "Mở lại gate %s: %s" % (entry_label(e), reason.strip()), words, who,
                      "%s reopened" % e["code"])
    print("Đã đưa %s về [?], ghi %s. Bản chụp trong archive/ giữ nguyên; lần duyệt sau lên số phụ mới." % (entry_label(e), dec))
    return 0


# ================================================================ mã ổn định
# Mã PO cấp theo loại artifact: story và rule mới ở stories.md; hạng mục In scope và story nháp ở scope-document;
# mục tiêu ở intent-statement. Mã tiêu chí cỡ T1, S3 trong bảng Kiểm cỡ không phải mã cấp, không xét.
STABLE_IDS = {"stories": re.compile(r"(?<![\w-])(ST\d+|BR-?\d+)(?![\w.\-])"),
              "scope-document": re.compile(r"(?<![\w-])(S\d+|ST\d+)\b"),
              "intent-statement": re.compile(r"(?<![\w-])(O\d+)\b")}


def id_set(text, stem):
    rx = STABLE_IDS.get(stem)
    if rx is None:
        return set()
    lines = (text or "").splitlines()
    out = set()
    skip = line_flags(lines, 0, lambda t: norm_heading(t).startswith("kiểm cỡ"))
    for i, ln in enumerate(lines[body_start(lines):], body_start(lines)):
        if skip[i]:
            continue
        for m in rx.finditer(ln):
            out.add(m.group(1).replace("-", ""))
    return out


def story_titles(text):
    out = {}
    for ln in (text or "").splitlines():
        m = ST_HEAD.match(ln)
        if m and int(m.group(1)) not in out:
            out[int(m.group(1))] = clean(m.group(2))
    return out


def similar(a, b):
    return difflib.SequenceMatcher(None, norm_words(a), norm_words(b)).ratio()


def id_key(x):
    m = re.match(r"([A-Z]+)(\d+)(?:\.(\d+))?", x)
    return (m.group(1), int(m.group(2)), int(m.group(3) or 0)) if m else (x, 0, 0)


def id_changes(intent, slug, path):
    """So mã với bản duyệt gần nhất trong archive/: (version cũ, mã biến mất, story đổi tên). None khi chưa có bản duyệt."""
    stem = Path(path).stem
    arc, ver = latest_archive(intent, slug, stem)
    if arc is None:
        return None
    old, new = read(arc), read(path)
    gone = sorted(id_set(old, stem) - id_set(new, stem), key=id_key)
    renamed = []
    ot, nt = story_titles(old), story_titles(new)
    for n in sorted(set(ot) & set(nt)):
        if similar(ot[n], nt[n]) < 0.5:
            moved = [m for m in sorted(nt) if m != n and similar(ot[n], nt[m]) >= 0.8]
            renamed.append((n, ot[n], nt[n], moved))
    return ver, gone, renamed


# ================================================================ next
def next_cmd(intent):
    intent = resolve_intent(intent)
    so = load_state(intent)
    if so is None:
        print("Không thấy state.md trong", intent)
        return 2
    ents = so.stages
    if not ents:
        print("state.md không có dòng stage nào dạng '- [ ] 2.4 story-breakdown'.")
        return 2
    target = next((e for e in ents if e["mark"] == "?"), None)
    if target:
        action = "Trình lại gate cho PO duyệt, không làm lại artifact."
    else:
        target = next((e for e in ents if e["mark"] in "-R"), None)
        if target:
            action = "Làm tiếp: đọc file câu hỏi, tiếp từ câu còn trống hoặc bước đang dở." if target["mark"] == "-" else "Sửa theo phản hồi của PO rồi trình lại gate."
        else:
            target = next((e for e in ents if e["mark"] == " "), None)
            action = "Bắt đầu stage này."
    print("# Việc kế tiếp: %s\n" % intent.name)
    if target is None:
        print("Mọi stage của profile đã duyệt hoặc bỏ qua.")
        print(progress_line(ents, ents[-1], None))
        nx = so.current.get("Next action")
        if nx:
            print("state.md ghi Next action: %s" % clean(nx[0]))
        return 0
    st = stages().by_slug.get(target["slug"])
    print("Stage: %s (%s), đang [%s] %s." % (entry_label(target), target["slug"], target["mark"], WORD_STATE.get(target["mark"], "")))
    print("Việc: %s" % action)
    print(progress_line(ents, target, target))
    if st is None:
        print("Slug %s không có trong engine/stages, không tìm được file câu hỏi." % target["slug"])
        return 0
    qp = intent / st.dir / st.questions
    text = read(qp)
    if text is None:
        print("Câu hỏi: chưa có %s." % rel(qp, intent))
        return 0
    qs, v2 = parse_questions(text)
    if not v2:
        bq = clean(so.current.get("Blocking questions open", ("?", None))[0])
        print("Câu hỏi: %s theo định dạng cũ (không có khối ## Q<n> và [Answer]:), script không đếm được. state.md ghi Blocking questions open: %s." % (rel(qp, intent), bq))
        return 0
    open_q = [q for q in qs if not q["answered"]]
    open_b = [q for q in open_q if q["blocking"]]
    print("Câu hỏi (%s): %d/%d câu còn trống, %d câu chặn còn trống%s." % (
        rel(qp, intent), len(open_q), len(qs), len(open_b), (": " + ", ".join(q["id"] for q in open_b)) if open_b else ""))
    return 0


# ================================================================ status
INPUT_REF = r"([A-Za-z0-9_.-]+)@v?(\d+(?:\.\d+)*)"


def input_kept(dec_text, stem, nm, cur_v):
    """PO đã quyết giữ nguyên artifact <stem> dù đầu vào <nm> đã lên cur_v: một DEC có cụm
    "giữ nguyên <stem> với <nm>@<cur_v>" ở cột Quyết định. Đầu vào lên bản sau nữa thì DEC không còn che."""
    pat = re.compile(r"giữ nguyên\s+`?%s`?\s+với\s+`?%s@v?%s(?![\d.])" % (re.escape(stem), re.escape(nm), re.escape(cur_v)), re.I)
    for t in parse_tables((dec_text or "").splitlines()):
        qc = col(t["header"], "Quyết định")
        if qc is None or clean(cell(t["header"], 0)).upper() != "DEC":
            continue
        if any(pat.search(cell(cells, qc)) for cells, _ in t["rows"]):
            return True
    return False


def input_bumps(intent, text, since):
    """Đầu vào ghi ở inputs: cũ hơn bản đã duyệt hiện tại, mà bản đó duyệt sau lần sửa cuối của artifact đang duyệt:
    hai artifact sửa cùng lượt, như cùng một change request hay gate chung của profile M, nên lúc sửa chưa biết số bản.
    Trả [(cũ, mới)]. Đầu vào duyệt trước lần sửa cuối thì giữ nguyên để status còn báo."""
    amap = stages().artifact_map()
    out = []
    for nm, ver in re.findall(INPUT_REF, frontmatter(text).get("inputs", "")):
        if nm not in amap:
            continue
        ifm = frontmatter(read(Path(intent) / amap[nm][1]) or "")
        cur_v, at = ifm.get("version", ""), clean(ifm.get("approved_at", ""))
        if clean(ifm.get("status", "")).lower() != "approved" or not (ver_tuple(cur_v) and ver_tuple(cur_v) > ver_tuple(ver)):
            continue
        try:
            t_at = datetime.datetime.strptime(at[:16], "%Y-%m-%dT%H:%M")
        except ValueError:
            continue
        if t_at >= since.replace(second=0, microsecond=0):
            out.append(("%s@%s" % (nm, ver), "%s@%s" % (nm, cur_v)))
    return out


def status(root):
    root = Path(root)
    if not root.exists():
        print("Không thấy thư mục", root)
        return 2
    S = stages()
    amap = S.artifact_map()
    intents = sorted(p for p in root.iterdir() if p.is_dir() and (p / "state.md").exists())
    day0 = today()
    rows, findings = [], []
    for it in intents:
        so = load_state(it)
        fm = so.fm
        ents = so.stages
        cur = dict((k, v[0]) for k, v in so.current.items())
        vers = dict((k, v[0]) for k, v in so.versions.items())
        active = next((e for e in ents if e["mark"] in "-?R"), None) or next((e for e in ents if e["mark"] == " "), None)
        if active is None:
            stage_txt, state_txt = "-", "xong"
        else:
            stage_txt, state_txt = "%s %s" % (active["code"], active["slug"]), WORD_STATE.get(active["mark"], active["mark"])
        if fm.get("status", "").lower() in ("archived", "rejected", "parked", "done"):
            state_txt = fm["status"]
        pub = " · ".join("%s %s" % (k, v[4]) for k, v in vers.items() if len(v) > 4 and clean(v[4]) not in EMPTY)
        rows.append((it.name, fm.get("profile", "?"), stage_txt, state_txt, cur.get("Next action", ""),
                     cur.get("Blocking questions open", ""), cur.get("Open CR", ""), pub or "-"))

        dec = read(it / "decisions.md") or ""
        dec_stages = [c[2] for c in table_rows(dec) if len(c) > 2 and re.fullmatch(r"DEC\d+", clean(c[0]))]
        crs = open_crs(it, so)
        for k, e in enumerate(ents):
            m, n, slug, rest = e["mark"], e["code"], e["slug"], e["rest"]
            stg = S.by_slug.get(slug)
            if stg is None:
                findings.append((it.name, "1. %s %s: slug không có trong engine/stages" % (n, slug), "Intent tạo trước engine 3.0.0 hoặc slug sai: làm theo mục Nâng cấp của CHANGELOG bản 3.0.0, hoặc sửa state.md theo tên file stage"))
                continue
            d = it / stg.dir
            main = d / stg.main
            approved_file = main
            lp = legacy_pointer(it, rest)
            if lp is not None:
                # artifact kế thừa từ luồng v1: kiểm file được trỏ tới, không đòi archive theo slug
                if not lp.exists():
                    findings.append((it.name, "1. %s %s trỏ v1: %s nhưng file không có" % (n, slug, rel(lp, it)), "Sửa đường dẫn trong state.md"))
                approved_file = lp if lp.exists() else None
                main = None
            if m == "x" and main is not None:
                if not main.exists():
                    findings.append((it.name, "1. %s %s đã [x] nhưng thiếu %s" % (n, slug, rel(main, it)), "Kiểm lại state hoặc artifact"))
                arch = it / "archive" / slug
                if not arch.exists() or not any(arch.glob("*.md")):
                    findings.append((it.name, "1. %s %s đã [x] nhưng archive/%s/ trống" % (n, slug, slug), "Chụp bản duyệt: po-tools.py archive"))
            if m == "x" and not any((clean(ds).split() or [""])[0] == n or slug in ds for ds in dec_stages):
                findings.append((it.name, "4. %s %s đã [x] nhưng decisions.md không có DEC của stage" % (n, slug), "Ghi DEC nguyên văn lời duyệt"))
            if m == " " and main is not None and main.exists():
                findings.append((it.name, "2. %s có trên đĩa nhưng %s %s còn [ ]" % (rel(main, it), n, slug), "Cập nhật state.md"))
            if m in "?xR":
                qs, v2 = parse_questions(read(d / stg.questions))
                for q in qs:
                    if q["blocking"] and q["has_answer"] and not q["answered"]:
                        findings.append((it.name, "5. %s %s: %s chặn chưa trả lời nhưng stage đã [%s]" % (n, slug, q["id"], m), "Trả lời hoặc hạ cờ chặn"))
            if m in "?-":
                age = (day0 - datetime.date.fromtimestamp((it / "state.md").stat().st_mtime)).days
                if age > 7:
                    findings.append((it.name, "6. %s %s ở [%s] đã %d ngày không đổi" % (n, slug, m, age), "Nhắc PO, hoặc park"))
            if m == "x" and approved_file is not None and approved_file.exists():
                arch, av = latest_archive(it, slug, approved_file.stem)
                if arch is not None and not crs and norm_body(read(approved_file)) != norm_body(read(arch)):
                    findings.append((it.name, "9. %s %s: %s khác bản đã duyệt %s, không có CR mở" % (n, slug, rel(approved_file, it), rel(arch, it)),
                                     "Artifact đã duyệt bị sửa ngoài CR: mở CR, hoặc trả về đúng bản archive"))
        for name, cells in vers.items():
            if name not in amap:
                continue
            f = it / amap[name][1]
            if not f.exists():
                continue
            ffm = frontmatter(read(f))
            v_state, v_file = cell(cells, 1).lstrip("v"), ffm.get("version", "")
            if ver_tuple(v_state) and ver_tuple(v_file) and ver_tuple(v_state) != ver_tuple(v_file):
                findings.append((it.name, "3. %s: state ghi v%s, file ghi v%s" % (name, v_state, v_file), "Đồng bộ state.md"))
            pub_cell = cell(cells, 4)
            mv = re.search(r"v(\d+\.\d+)", pub_cell)
            if mv and ver_tuple(v_file) and ver_tuple(mv.group(1)) != ver_tuple(v_file):
                findings.append((it.name, "7. %s: bản đăng đang v%s, file đang v%s" % (name, mv.group(1), v_file), "Đăng lại, hoặc ghi chú vì sao chưa"))
            tok_state = re.search(r"\b[A-Za-z0-9]{20,}\b", pub_cell)
            tok_file = published_ref(ffm)
            if tok_state and re.fullmatch(r"[A-Za-z0-9]{20,}", tok_file) and tok_state.group(0) != tok_file:
                findings.append((it.name, "7. %s: state.md ghi bản đăng %s, frontmatter ghi %s" % (name, tok_state.group(0), tok_file), "Sửa khoá published ở frontmatter theo bản đang dùng"))
        order = [e["slug"] for e in ents]
        for stem, (stg, relp) in amap.items():
            f = it / relp
            if not f.exists():
                continue
            for nm, ver in re.findall(INPUT_REF, frontmatter(read(f)).get("inputs", "")):
                if nm not in amap:
                    continue
                cur_v = frontmatter(read(it / amap[nm][1])).get("version", "")
                if ver_tuple(cur_v) and ver_tuple(cur_v) > ver_tuple(ver) and not input_kept(dec, stem, nm, cur_v):
                    pos = order.index(stg.slug) if stg.slug in order else 0
                    hit = [x for x in ents[pos:] if x["mark"] in "x?-R"] if stg.slug in order else []
                    names = ", ".join("%s %s" % (x["code"], x["slug"]) for x in hit) or "%s %s" % (stg.code, stg.slug)
                    findings.append((it.name, "9. %s dựng từ %s@%s, nay %s đã v%s. Stage bị ảnh hưởng: %s" % (f.name, nm, ver, nm, cur_v, names),
                                     "Xem lại các stage này qua CR; PO quyết giữ nguyên thì ghi DEC có cụm \"giữ nguyên %s với %s@%s\" ở cột Quyết định" % (stem, nm, cur_v)))
        im = read(it / "intent.md") or ""
        for c in table_rows(section(im, "Related intents")):
            ref = c[0].strip("`").strip()
            if not ref or ref.startswith("<") or ref.lower().startswith("intent"):
                continue
            if not (root / ref).exists():
                findings.append((it.name, "8. Related intents trỏ tới '%s' không tồn tại" % ref, "Sửa intent.md"))
    for fid, its in duplicate_features([root]):
        findings.append((", ".join(i.name for i in its), "10. Mã tính năng %s trùng ở %d intent" % (fid, len(its)),
                         "PO đến sau đổi số bằng feature-id --next, sửa feature trong intent.md và stories.md"))
    for s in stale_sources():
        findings.append(("domain.md", "Nguồn sống '%s' đối chiếu lần cuối %s, đã %d ngày" % (s["name"], s["date_txt"], (day0 - s["date"]).days),
                         "Đọc lại nguồn, sửa KB và ngày đối chiếu"))

    print("## Intent\n")
    if rows:
        print(md_table(["Intent", "Profile", "Stage", "Trạng thái", "Việc kế tiếp", "Câu chặn", "CR mở", "Bản đăng"], rows))
    else:
        print("_Chưa có intent nào trong %s_" % root)
    print("\n## Kiểm tra lệch\n")
    if findings:
        print(md_table(["Intent", "Lệch", "Gợi ý xử lý"], findings))
    else:
        print("state khớp với đĩa")
    return 1 if findings else 0


# ================================================================ replay
def replay(intent):
    intent = resolve_intent(intent)
    so = load_state(intent)
    if so is None:
        print("Không thấy state.md trong", intent)
        return 2
    imd = read(intent / "intent.md") or ""
    ifm = frontmatter(imd)
    h1 = next((l[2:].strip() for l in imd.splitlines() if l.startswith("# ")), "")
    title = ifm.get("title") or h1 or intent.name
    cur = dict((k, clean(v[0])) for k, v in so.current.items())
    out = ["# Bàn giao intent: %s" % title, "",
           "In bởi po-tools.py replay ngày %s, chỉ đọc, không sửa gì." % today().isoformat(), "",
           md_table(["", ""], [("Intent", intent.name), ("Profile", so.fm.get("profile", "?")), ("Trạng thái", so.fm.get("status", "?")),
                               ("Stage hiện tại", cur.get("Stage", "-")), ("Việc kế tiếp", cur.get("Next action", "-")),
                               ("Câu chặn", cur.get("Blocking questions open", "-")), ("CR mở", cur.get("Open CR", "-"))]),
           "", "## Stage"]
    for e in so.stages:
        note = clean(e["rest"]).lstrip("· ").strip()
        out.append("- [%s] %s%s" % (e["mark"], entry_label(e), (": " + note[:160] + ("..." if len(note) > 160 else "")) if note else ""))
    nxt = next((e for e in so.stages if e["mark"] in "?-R"), None) or next((e for e in so.stages if e["mark"] == " "), None)
    out += ["", progress_line(so.stages, nxt or (so.stages[-1] if so.stages else None), nxt) if so.stages else "", "", "## Dòng thời gian"]
    out += ["- " + t for _, t in so.log] or ["_state.md chưa có Log_"]
    dec_lines = (read(intent / "decisions.md") or "").splitlines()
    drows, crs = [], []
    for t in parse_tables(dec_lines):
        h = t["header"]
        if h and clean(h[0]).upper() == "DEC" and col(h, "Quyết định") is not None:
            dc, sc, qc, wc = col(h, "Ngày"), col(h, "Stage"), col(h, "Quyết định"), col(h, "Người quyết")
            for cells, _ in t["rows"]:
                q = clean(cell(cells, qc))
                drows.append((clean(cell(cells, 0)), clean(cell(cells, dc)), clean(cell(cells, sc)), q[:160] + ("..." if len(q) > 160 else ""), clean(cell(cells, wc))))
        elif h and clean(h[0]).upper() == "CR":
            sc = col(h, "Trạng thái")
            nc = col(h, "Nội dung")
            for cells, _ in t["rows"]:
                stx = clean(cell(cells, sc))
                crs.append((clean(cell(cells, 0)), clean(cell(cells, nc))[:120], stx[:120] + ("..." if len(stx) > 120 else "")))
    out += ["", "## Quyết định (%d)" % len(drows)]
    out.append(md_table(["DEC", "Ngày", "Stage", "Quyết định", "Người quyết"], drows) if drows else "_Chưa có DEC_")
    out += ["", "## Change request"]
    out.append(md_table(["CR", "Nội dung", "Trạng thái"], crs) if crs else "_Không có CR trong decisions.md_")
    oc = open_crs(intent, so)
    out.append("CR đang mở: %s" % ("; ".join(oc) if oc else "không có"))
    out += ["", "## Review"]
    revs = sorted((intent / "reviews").glob("*.md")) if (intent / "reviews").is_dir() else []
    rrows = []
    for r in revs:
        rl = (read(r) or "").splitlines()
        verdict = next((clean(l) for l in rl if "verdict" in l.lower()), "-")
        who = next((clean(l) for l in rl if "reviewer" in l.lower() and "verdict" not in l.lower()), "")
        rrows.append((rel(r, intent), verdict, who))
    out.append(md_table(["File", "Verdict", "Reviewer, ngày"], rrows) if rrows else "_Chưa có review_")
    if stage_file(intent, "story-breakdown").exists():
        meta, sts = story_handoff(intent)
        if meta is not None:
            out += ["", "## Story sẵn sàng"]
            csvs = sorted((intent / "stories").glob("story-list-v*.csv"), key=csv_version) if (intent / "stories").is_dir() else []
            out.append("%d story từ danh sách story v%s, %d đạt điều kiện sẵn sàng. Story List: %s. Chi tiết: po-tools.py dor %s"
                       % (len(sts), meta["ver"], sum(1 for x in sts if not x["reasons"]), ", ".join(p.name for p in csvs) or "chưa sinh", intent.name))
    out += ["", "## Câu chặn còn mở"]
    qlines = []
    for e in so.stages:
        st = stages().by_slug.get(e["slug"])
        if st is None:
            continue
        qp = intent / st.dir / st.questions
        text = read(qp)
        if text is None:
            continue
        qs, v2 = parse_questions(text)
        if not v2:
            qlines.append("- %s: %s theo định dạng cũ, script không đọc được câu chặn; mở file để xem" % (entry_label(e), rel(qp, intent)))
            continue
        for q in qs:
            if q["blocking"] and not q["answered"]:
                qlines.append("- %s %s: %s (%s:%d)" % (entry_label(e), q["id"], clean(q["title"]), rel(qp, intent), q["line"]))
    out += qlines or ["Không có câu chặn nào còn trống."]
    out += ["", "## Bản đăng"]
    llines = []
    for k, (cells, _) in so.versions.items():
        if clean(cell(cells, 4)) not in EMPTY:
            llines.append("- state.md Versions, %s: %s" % (k, clean(cell(cells, 4))))
    for stem, (stg, relp) in stages().artifact_map().items():
        fmx = frontmatter(read(intent / relp))
        ref = published_ref(fmx)
        if ref and clean(ref).lower() not in EMPTY:
            llines.append("- %s frontmatter published: %s" % (relp, ref))
    il = imd.splitlines()
    rng = section_lines(il, lambda t: t.lower() in ("bản đăng", "lark"))
    if rng:
        for t in parse_tables(il, rng[0], rng[1]):
            for cells, _ in t["rows"]:
                if clean(cell(cells, 0)) and clean(cell(cells, 1)) not in EMPTY:
                    llines.append("- intent.md, %s: %s" % (clean(cell(cells, 0)), clean(cell(cells, 1))))
    out += llines or ["Chưa đăng ra ngoài repo."]
    print("\n".join(out))
    return 0


# ================================================================ index
def index(write_out=False):
    """Bảng story cho phía phát triển: mỗi story một dòng, kèm file brief làm đầu vào cho intent AWS AI-DLC."""
    rows = []
    for it in sorted(p for p in INTENTS.iterdir() if p.is_dir()) if INTENTS.is_dir() else []:
        if not stage_file(it, "story-breakdown").exists():
            continue
        meta, sts = story_handoff(it)
        if meta is None:
            rows.append(("-", it.name, "-", "-", "-", "-", "-", "chưa lập được: " + snippet(sts, 80)))
            continue
        jm = load_jira_map(it)
        for s in sts:
            bp = brief_path(meta, s)
            rows.append((s["sid"], s["title"], "v%s %s" % (meta["ver"], meta["status"] or "-"),
                         ", ".join(story_code(meta["feat"], k) for k in s["deps"]) or "-",
                         "đạt" if not s["reasons"] else "chưa đạt", (jm.get(s["sid"]) or {}).get("key") or "-",
                         show(bp) if bp.exists() else "chưa sinh, chạy stories --write", meta["tag"]))
    out = ["# Story index", "",
           "Sinh bởi `python3 engine/scripts/po-tools.py index --write` ngày %s. Không sửa tay, chạy lại lệnh khi danh sách story đổi." % today().isoformat(),
           "",
           "Mỗi story là một intent AWS AI-DLC chạy trong một sprint. Mở intent bằng plan bỏ Ideation như classic và nêu tên file brief, "
           "lấy theo tag ở bảng dưới. Story có cột Bắt đầu sau thì mở intent khi story đó đã merge.",
           ""]
    out.append(md_table(["Story", "Tên", "Danh sách story", "Bắt đầu sau", "Sẵn sàng", "Jira", "Brief", "Tag git"], rows)
               if rows else "_Chưa có intent nào có danh sách story._")
    text = "\n".join(out) + "\n"
    if write_out:
        write(INTENTS / "INDEX.md", text)
        print("Đã ghi:", INTENTS / "INDEX.md")
    else:
        print(text)
    return 0


# ================================================================ mã tính năng
FEATURE_FULL = re.compile(r"[A-Z][A-Z0-9]*-F\d{3,}")


def domain_code():
    return clean(frontmatter(read(DOMAIN_MD)).get("code", ""))


def valid_feature(v):
    v = clean(v)
    return v if FEATURE_FULL.fullmatch(v) else ""


def intent_feature(intent):
    return valid_feature(frontmatter(read(Path(intent) / "intent.md")).get("feature", ""))


def feature_map(roots):
    """{mã tính năng: [thư mục intent]} của mọi thư mục có intent.md ngay dưới các gốc."""
    out, seen = {}, set()
    for root in roots:
        root = Path(root)
        if not root.is_dir():
            continue
        for it in sorted(p for p in root.iterdir() if p.is_dir() and (p / "intent.md").exists()):
            key = it.resolve()
            if key in seen:
                continue
            seen.add(key)
            f = intent_feature(it)
            if f:
                out.setdefault(f, []).append(it)
    return out


def duplicate_features(roots):
    return [(f, its) for f, its in sorted(feature_map(roots).items()) if len(its) > 1]


def next_feature(code, roots):
    nums = []
    for f in feature_map(roots):
        m = re.fullmatch(re.escape(code) + r"-F(\d+)", f)
        if m:
            nums.append(int(m.group(1)))
    return "%s-F%03d" % (code, (max(nums) if nums else 0) + 1)


def insert_feature(text, fid):
    """Ghi feature vào frontmatter: thay giá trị mẫu nếu có khoá, không thì chèn ngay sau khoá intent."""
    lines = text.splitlines()
    b = fm_bounds(lines)
    line = "feature: %s" % fid
    if not b:
        lines = ["---", line, "---"] + lines
    else:
        keys = [(i, lines[i].split(":", 1)[0].strip()) for i in range(1, b[1]) if ":" in lines[i]]
        cur = next((i for i, k in keys if k == "feature"), None)
        if cur is not None:
            lines[cur] = line
        else:
            at = next((i for i, k in keys if k == "intent"), None)
            lines.insert(at + 1 if at is not None else b[1], line)
    return "\n".join(lines) + "\n"


def feature_id(root=None, assign=None, dry=False):
    code = domain_code()
    if not code:
        print("domain/domain.md chưa có khoá code ở frontmatter nên chưa cấp được mã tính năng. Thêm code: <mã sản phẩm> theo DOMAIN-SETUP.md.")
        return 2
    if not assign:
        print(next_feature(code, [root] if root else [INTENTS]))
        return 0
    base = Path(root) if root else None
    it = base / assign if base is not None and (base / assign).exists() else resolve_intent(assign)
    imd = Path(it) / "intent.md"
    text = read(imd)
    if text is None:
        print("Không thấy intent.md trong %s." % it)
        return 2
    raw = clean(frontmatter(text).get("feature", ""))
    if raw and not raw.startswith("<"):
        print("%s đã có feature: %s, không cấp mã mới. Mã đã cấp không đổi. Nếu mã này trùng với intent khác thì PO đến sau đổi số: chạy feature-id --next rồi sửa feature trong intent.md và stories.md." % (show(imd), raw))
        return 2
    fid = next_feature(code, [base] if base is not None else [INTENTS, Path(it).parent])
    print(fid)
    if dry:
        print("Chạy thử, chưa ghi gì. Sẽ ghi feature: %s vào %s." % (fid, show(imd)))
        return 0
    write(imd, insert_feature(text, fid))
    print("Đã ghi feature: %s vào %s. Ở 2.4, ghi cùng mã này ở khoá feature của stories.md." % (fid, show(imd)))
    return 0


# ================================================================ danh sách story và Story Brief
# Theo ADR 0005: mỗi story là một intent AWS AI-DLC chạy trong một sprint; Story Brief là đầu vào của intent đó.
BRIEF_SECTIONS = ("Bối cảnh", "Vai và mục tiêu", "Vị trí trong yêu cầu", "Trong phạm vi", "Ngoài phạm vi",
                  "Luồng nghiệp vụ", "Business rule", "Không được thay đổi", "Điều kiện nghiệm thu", "Câu hỏi còn mở")
ST_HEAD = re.compile(r"^##\s+`?ST(\d+)`?(?:\s*[.:\-–]\s*|\s+|$)(.*?)\s*$")
ST_REF = re.compile(r"(?<![A-Za-z0-9])ST(\d+)\b")  # đọc ô bảng; nhận cả mã đầy đủ <tính năng>-ST<n>
FULL_CODE = re.compile(r"\b[A-Z][A-Z0-9]*-F\d{3,}-ST\d+\b|\bBR-[A-Z][A-Z0-9]*-F\d{3,}-\d+\b")
SHORT_ST = re.compile(r"(?<!\w)ST(\d+)\b")
SHORT_BR = re.compile(r"(?<!\w)BR-?(\d+)(?!\w|\.\d)")  # không bắt mã KB BR-AUTH-03 hay mã AWS BR1.1
BR_ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+[`*_]*BR-?(\d+)[`*_]*\s*(?:\(([^)]*)\))?\s*:\s*(.+?)\s*$")
CODE_O_S = re.compile(r"(?<![\w-])([OS]\d+)\b")
CRIT_RE = r"(?<![A-Za-z0-9])%s(?!\d)"  # mã tiêu chí T2, T3, T9 đứng riêng, không khớp nhầm vào ST2
DROPPED_CELL = re.compile(r"^\s*(bỏ\s*([,;:.(].*)?|gộp vào\s*`?ST\d+.*)$", re.I)  # "bỏ", "bỏ, theo CR2", "gộp vào ST2"; không bắt "Bỏ theo dõi"
PRIORITY_RE = re.compile(r"\b(Must|Should|Could|Won[’']?t)\b", re.I)
PRIORITY_JIRA = {"must": "Highest", "should": "High", "could": "Medium", "wont": "Low"}
FLOW_STEP = re.compile(r"^\s*\d+[.)]\s+\S")
STORY_FLOW_MAX = 7
BLOCK_MARK = re.compile(r"\(\s*chặn\s*\)|chặn\s*:\s*có", re.I)  # câu hỏi còn mở ghi "(chặn)" hoặc "Chặn: có"
KB_MIN = ("00-index.md", "glossary.md", "concept-model.md", "data-model.md", "permissions.md", "product-direction.md", "corner-checklist.md")


def story_code(feat, n):
    return "%s-ST%d" % (feat, n)


def to_full(text, feat):
    """Đổi mã ngắn ST<n>, BR<n> sang mã đầy đủ, kể cả ở cuối câu và trong khoảng mã như ST1-ST2;
    mã KB như BR-AUTH-03, mã AWS như BR1.1 và mã đầy đủ đã có giữ nguyên."""
    out, last = [], 0
    for m in FULL_CODE.finditer(text):
        out.append(text[last:m.start()])
        out.append(m.group(0))
        last = m.end()
    out.append(text[last:])
    for k in range(0, len(out), 2):
        s = SHORT_BR.sub(lambda m: "BR-%s-%d" % (feat, int(m.group(1))), out[k])
        out[k] = SHORT_ST.sub(lambda m: story_code(feat, int(m.group(1))), s)
    return "".join(out)


def h2_section(lines, name, start=0):
    """(đầu, cuối) của mục ## có tên bắt đầu bằng name, tới mục ## kế tiếp; bỏ qua H1 trùng tên."""
    for i in range(start, len(lines)):
        if lines[i].startswith("## ") and norm_heading(lines[i][3:]).startswith(name):
            end = next((j for j in range(i + 1, len(lines)) if lines[j].startswith("## ") or lines[j].startswith("# ")), len(lines))
            return (i, end)
    return None


def has_crit(text, code):
    return bool(re.search(CRIT_RE % code, text or ""))


def dep_cycles(rows):
    """Các vòng phụ thuộc giữa story còn hiệu lực, mỗi vòng một lần, bắt đầu từ mã nhỏ nhất."""
    seen, out = set(), []

    def walk(n, path):
        for d in rows.get(n, {}).get("deps", []):
            if d not in rows:
                continue
            if d in path:
                cyc = path[path.index(d):]
                k = cyc.index(min(cyc))
                cyc = tuple(cyc[k:] + cyc[:k])
                if cyc not in seen:
                    seen.add(cyc)
                    out.append(list(cyc))
            elif len(path) < 50:
                walk(d, path + [d])
    for n in sorted(rows):
        walk(n, [n])
    return out


def norm_rule(t):
    t = clean(re.sub(r"<!--.*?-->", "", t or "")).strip(" \"'“”`.;")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", t)).lower()


def real_lines(lines):
    """Dòng có nội dung, bỏ dòng trống, comment HTML, chữ mẫu một dòng của template."""
    out, comment = [], False
    for ln in lines:
        s = ln.strip()
        if comment:
            comment = "-->" not in s
            continue
        if s.startswith("<!--"):
            comment = "-->" not in s
            continue
        if not s or re.fullmatch(r"<[^<>]+>", s):
            continue
        out.append(ln)
    return out


def priority_of(text):
    m = PRIORITY_RE.search(clean(text or ""))
    if not m:
        return "", ""
    k = re.sub(r"[’']", "", m.group(1).lower())
    return m.group(1).capitalize().replace("’", "'"), PRIORITY_JIRA.get(k, "")


def parse_stories(text):
    """Đọc stories.md: bảng Danh sách story, bảng Kiểm cỡ, bảng Rule mới, các mục ## ST<n> là Story Brief."""
    lines = (text or "").splitlines()
    b0 = body_start(lines)
    out = {"fm": frontmatter(text or ""), "lines": lines, "rows": {}, "briefs": {}, "rules": {}, "sizes": {}}
    rng = h2_section(lines, "danh sách story", b0)
    for t in (parse_tables(lines, rng[0], rng[1]) if rng else []):
        h = t["header"]
        if not h or not clean(cell(h, 0)).lower().startswith("story"):
            continue
        ci = dict(name=col(h, "tên"), role=col(h, "vai"), serves=col(h, "phục vụ"), scope=col(h, "in scope", "hạng mục"),
                  prio=col(h, "ưu tiên", "moscow"), deps=col(h, "phụ thuộc"), task=col(h, "việc của người dùng", "việc"))
        for cells, k in t["rows"]:
            m = re.match(r"ST(\d+)\b", clean(cell(cells, 0)))
            if not m:
                continue
            n = int(m.group(1))

            def g(key):
                return cell(cells, ci[key]) if ci[key] is not None else ""
            role = clean(g("role"))
            prio, jprio = priority_of(g("prio"))
            out["rows"].setdefault(n, {
                "num": n, "line": k, "name": clean(g("name")), "role": role,
                "roles": len([x for x in re.split(r",|;|/|\bvà\b|\bhoặc\b", role) if clean(x) and "<" not in x]),
                "serves": sorted(set(re.findall(r"\bO\d+\b", g("serves"))), key=code_key),
                "scope": sorted(set(re.findall(r"(?<![\w-])S\d+\b", g("scope"))), key=code_key),
                "prio": prio, "jprio": jprio,
                "deps": sorted({int(x) for x in ST_REF.findall(g("deps"))} - {n}),
                "task": clean(g("task")),
                "dropped": bool(DROPPED_CELL.match(clean(g("name")) if ci["name"] is not None else clean(cell(cells, 1))))})
    rng = h2_section(lines, "kiểm cỡ", b0)
    for t in (parse_tables(lines, rng[0], rng[1]) if rng else []):
        for cells, k in t["rows"]:
            m = re.match(r"ST(\d+)\b", clean(cell(cells, 0)))
            if m:
                out["sizes"][int(m.group(1))] = " ".join(clean(c) for c in cells[1:])
                out.setdefault("size_lines", {})[int(m.group(1))] = k
    rng = h2_section(lines, "rule mới", b0)
    for t in (parse_tables(lines, rng[0], rng[1]) if rng else []):
        h = t["header"]
        tc, oc, uc = col(h, "nội dung"), col(h, "story gốc", "gốc"), col(h, "story dùng", "dùng")
        for cells, k in t["rows"]:
            m = re.match(r"BR-?(\d+)\b", clean(cell(cells, 0)))
            if not m:
                continue
            txt = cell(cells, tc) if tc is not None else cell(cells, 1)
            om = ST_REF.search(cell(cells, oc)) if oc is not None else None
            out["rules"].setdefault(int(m.group(1)), {
                "num": int(m.group(1)), "line": k, "text": clean(txt), "origin": int(om.group(1)) if om else None,
                "users": sorted({int(x) for x in ST_REF.findall(cell(cells, uc))}) if uc is not None else [],
                "dropped": bool(DROPPED_CELL.match(clean(txt)))})
    cur = None
    for i in range(b0, len(lines)):
        ln = lines[i]
        if ln.startswith("## "):
            if cur is not None:
                cur["end"] = i
                cur = None
            m = ST_HEAD.match(ln)
            if m and int(m.group(1)) not in out["briefs"]:
                cur = {"num": int(m.group(1)), "title": clean(m.group(2)), "start": i, "end": len(lines), "secs": []}
                out["briefs"][cur["num"]] = cur
            continue
        if cur is not None and ln.startswith("### "):
            cur["secs"].append({"head": clean(ln[4:]), "line": i, "lines": []})
        elif cur is not None and cur["secs"]:
            cur["secs"][-1]["lines"].append(ln)
    return out


def brief_section(b, label):
    """Mục của brief có heading bắt đầu bằng label, hoặc None."""
    key = label.lower()
    return next((s for s in b["secs"] if norm_heading(s["head"]).startswith(key)), None)


def brief_rules(b):
    """[(số rule mới, ghi chú trong ngoặc, nội dung, dòng)] ở mục Business rule của brief."""
    sec = brief_section(b, "Business rule")
    out = []
    for k, ln in enumerate(sec["lines"] if sec else []):
        m = BR_ITEM.match(ln)
        if m:
            out.append((int(m.group(1)), m.group(2) or "", m.group(3), sec["line"] + 2 + k))
    return out


def brief_missing(b):
    """(mục thiếu, mục để trống) của một brief."""
    miss, empty = [], []
    for lab in BRIEF_SECTIONS:
        s = brief_section(b, lab)
        if s is None:
            miss.append(lab)
        elif not real_lines(s["lines"]):
            empty.append(lab)
    return miss, empty


def check_stories(intent, W, f, text):
    """Kiểm stories.md theo engine/standards/story-splitting.md và template: bảng khớp brief, brief đủ mười mục,
    rule mới trích đúng nguyên văn, không mã O, S trong brief, phụ thuộc một chiều, dấu hiệu story quá lớn."""
    P = parse_stories(text)
    rows, briefs, rules, sizes = P["rows"], P["briefs"], P["rules"], P["sizes"]
    if not rows:
        W.add("story", f, None, "Chưa đọc được bảng Danh sách story: mục 1, ô tiêu đề đầu là Story, ô đầu mỗi dòng là ST<n>")
    live = {n: r for n, r in rows.items() if not r["dropped"]}
    for n, r in sorted(live.items()):
        at = r["line"] + 1
        if n not in briefs:
            W.add("story", f, at, "ST%d có ở bảng Danh sách story nhưng chưa có mục ## ST%d" % (n, n))
        if not r["serves"]:
            W.add("story", f, at, "ST%d chưa ghi mục tiêu O<n> ở cột Phục vụ" % n)
        if not r["scope"]:
            W.add("story", f, at, "ST%d chưa ghi hạng mục S<n> ở cột In scope" % n)
        if not r["prio"]:
            W.add("story", f, at, "ST%d chưa ghi ưu tiên Must, Should, Could: Story List sẽ để trống cột Priority" % n)
        if r["task"].lower() in EMPTY or "<" in r["task"]:
            W.add("story", f, at, "ST%d chưa ghi Việc của người dùng mà story hoàn thành hay làm một phần" % n)
        for d in r["deps"]:
            if d not in rows:
                W.add("story", f, at, "ST%d phụ thuộc ST%d không có trong bảng Danh sách story" % (n, d))
            elif rows[d]["dropped"]:
                W.add("story", f, at, "ST%d phụ thuộc ST%d đã bỏ hoặc gộp: ghi story nhận phần việc đó" % (n, d))
        held = sizes.get(n, "")
        if n not in sizes:
            W.add("story", f, at, "ST%d chưa có dòng ở bảng Kiểm cỡ" % n)
        if r["roles"] >= 2 and not has_crit(held, "T3"):
            W.add("split", f, at, "ST%d có %d vai ở cột Vai: xem tiêu chí T3; giữ chung thì ghi T3 kèm lý do ở bảng Kiểm cỡ" % (n, r["roles"]))
        if re.search(r"(?<!\w)và(?!\w)", r["name"]) and not has_crit(held, "T2"):
            W.add("split", f, at, "Tên ST%d có chữ 'và': xem có phải hai năng lực dùng được riêng không, theo tiêu chí T2" % n)
    for cyc in dep_cycles(live):
        W.add("split", f, live[cyc[0]]["line"] + 1, "Phụ thuộc vòng: %s. Phụ thuộc phải một chiều: gộp lại, hoặc tách khái niệm chung thành story đứng trước, theo tiêu chí S5"
              % ", ".join("ST%d" % x for x in cyc))
    for n in sorted(sizes):
        if n not in live:
            W.add("story", f, P.get("size_lines", {}).get(n, -1) + 1 or None, "ST%d ở bảng Kiểm cỡ không có trong bảng Danh sách story, hoặc đã bỏ" % n)
    for n, b in sorted(briefs.items()):
        at = b["start"] + 1
        if n not in rows:
            W.add("story", f, at, "## ST%d không có dòng ở bảng Danh sách story" % n)
        elif rows[n]["dropped"]:
            W.add("story", f, at, "ST%d ghi bỏ hoặc gộp ở bảng Danh sách story nhưng vẫn còn mục ## ST%d" % (n, n))
        miss, empty = brief_missing(b)
        if miss:
            W.add("story", f, at, "Brief ST%d thiếu mục: %s" % (n, ", ".join(miss)))
        if empty:
            W.add("story", f, at, "Brief ST%d để trống mục: %s. Không có gì thì ghi \"không có\"" % (n, ", ".join(empty)))
        seen = set()
        for s in b["secs"]:
            fence = False
            for k, ln in enumerate(s["lines"]):
                if ln.strip().startswith(("```", "~~~")):
                    fence = not fence
                    continue
                if fence:
                    continue
                for m in CODE_O_S.finditer(strip_inline_code(ln)):
                    if m.group(1) not in seen:
                        seen.add(m.group(1))
                        W.add("story", f, s["line"] + 2 + k, "Brief ST%d dùng mã %s ở mục %s: brief viết nội dung mục tiêu và phạm vi bằng lời, "
                              "vì mã O, S không đi ra ngoài repo PO" % (n, m.group(1), clean(s["head"])))
        flow = brief_section(b, "Luồng nghiệp vụ")
        steps = sum(1 for ln in (flow["lines"] if flow else []) if FLOW_STEP.match(ln))
        if steps > STORY_FLOW_MAX and not has_crit(sizes.get(n, ""), "T9"):
            W.add("split", f, at, "Luồng nghiệp vụ của ST%d có %d bước, quá %d: xem tiêu chí T9" % (n, steps, STORY_FLOW_MAX))
        for k, note, content, ln_ in brief_rules(b):
            reg = rules.get(k)
            if reg is None:
                W.add("story", f, ln_, "Brief ST%d dùng BR%d không có ở mục Rule mới" % (n, k))
                continue
            if reg["dropped"]:
                W.add("story", f, ln_, "Brief ST%d dùng BR%d mà mục Rule mới ghi bỏ" % (n, k))
                continue
            if norm_rule(content) != norm_rule(reg["text"]):
                W.add("story", f, ln_, "Brief ST%d trích BR%d khác nguyên văn ở mục Rule mới" % (n, k))
            if n != reg["origin"] and n not in reg["users"]:
                W.add("story", f, ln_, "Brief ST%d dùng BR%d nhưng cột Story dùng của mục Rule mới không ghi ST%d" % (n, k, n))
    for k, reg in sorted(rules.items()):
        if reg["dropped"]:
            continue
        if reg["origin"] is None or reg["origin"] not in live:
            W.add("story", f, reg["line"] + 1, "BR%d chưa ghi story gốc có trong bảng Danh sách story" % k)
        for u in sorted(set(reg["users"]) | ({reg["origin"]} if reg["origin"] else set())):
            if u in briefs and k not in [x[0] for x in brief_rules(briefs[u])]:
                W.add("story", f, reg["line"] + 1, "BR%d ghi ST%d dùng nhưng brief ST%d không trích rule này" % (k, u, u))
    pf = clean(P["fm"].get("feature", ""))
    if not pf or "<" in pf:
        W.add("story", f, None, "Frontmatter thiếu feature: ghi mã tính năng của intent.md, chưa có thì cấp bằng po-tools.py feature-id --assign")
    elif not valid_feature(pf):
        W.add("story", f, None, "feature '%s' ở frontmatter sai dạng <mã sản phẩm>-F<NNN>" % pf)
    elif intent_feature(intent) and intent_feature(intent) != pf:
        W.add("story", f, None, "feature ở frontmatter là %s, intent.md ghi %s" % (pf, intent_feature(intent)))
    qpo = sum(len(re.findall(r"❓\s*`?PO", ln)) for b in briefs.values() for ln in P["lines"][b["start"]:b["end"]])
    W.info.append("%s: %d story, %d story bỏ hoặc gộp, %d rule mới, %d chỗ ❓PO trong brief" % (
        f, len(live), len(rows) - len(live), len([r for r in rules.values() if not r["dropped"]]), qpo))


def decision_by(intent, code):
    """(người quyết, ngày) của lần Approve gần nhất ở stage code, đọc từ decisions.md."""
    who, day = "", ""
    for t in parse_tables((read(Path(intent) / "decisions.md") or "").splitlines()):
        h = t["header"]
        if not h or clean(h[0]).upper() != "DEC":
            continue
        sc, qc, wc, dc = col(h, "Stage"), col(h, "Quyết định"), col(h, "Người quyết"), col(h, "Ngày")
        for cells, _ in t["rows"]:
            if sc is not None and clean(cell(cells, sc)) == code and qc is not None and clean(cell(cells, qc)).lower().startswith("approve"):
                who = clean(cell(cells, wc)) if wc is not None else ""
                day = clean(cell(cells, dc)) if dc is not None else ""
    return who, day


def story_handoff(intent):
    """Đọc stories.md và trả mọi thứ cần để bàn giao: (meta, [story]) hoặc (None, thông báo lỗi)."""
    intent = resolve_intent(intent)
    imd = read(intent / "intent.md")
    if imd is None:
        return None, "Không thấy intent.md trong %s." % intent
    sp = stage_file(intent, "story-breakdown")
    text = read(sp)
    if text is None:
        return None, "Chưa có %s, chưa lập được danh sách story." % rel(sp, intent)
    fm = frontmatter(text)
    ifeat, sfeat = intent_feature(intent), valid_feature(fm.get("feature", ""))
    feat = ifeat or sfeat
    if not feat:
        return None, ("Intent %s chưa có mã tính năng: intent.md và frontmatter stories.md đều thiếu feature. PO cấp mã trước: "
                      "python3 engine/scripts/po-tools.py feature-id --assign %s" % (intent.name, show(intent)))
    P = parse_stories(text)
    rows, briefs, rules = P["rows"], P["briefs"], P["rules"]
    live = {n: r for n, r in rows.items() if not r["dropped"]}
    if not live:
        return None, "Không đọc được story nào ở bảng Danh sách story của %s." % rel(sp, intent)
    errs = ["ST%d chưa có mục ## ST%d" % (n, n) for n in sorted(live) if n not in briefs]
    errs += ["## ST%d không có dòng ở bảng hoặc đã ghi bỏ" % n for n in sorted(briefs) if n not in live]
    if errs:
        return None, "Bảng Danh sách story chưa khớp các mục ## ST<n> của %s: %s. Mỗi story có đúng một brief." % (rel(sp, intent), "; ".join(errs))
    ifm = frontmatter(imd)
    iname = clean(ifm.get("intent", ""))
    iname = iname if iname and "<" not in iname else intent.name
    ver = clean(fm.get("version", "")) or "0"
    status = clean(fm.get("status", "")).lower()
    h1 = next((l for l in P["lines"] if l.startswith("# ")), "")
    title = clean(re.sub(r"^#\s*(danh sách story\s*:)?", "", h1, flags=re.I)) or clean(ifm.get("title", "")) or intent.name
    approved_at = clean(fm.get("approved_at", ""))
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", approved_at)
    approved_at = "%s/%s/%s" % (m.group(3), m.group(2), m.group(1)) if m else approved_at
    who, _ = decision_by(intent, "2.4")
    epic = jira_epics(imd)[0]
    meta = {"intent": intent, "iname": iname, "feat": feat, "ifeat": ifeat, "sfeat": sfeat, "ver": ver, "status": status,
            "approved": status == "approved", "approved_at": approved_at, "approver": who, "tag": "%s/stories-v%s" % (iname, ver),
            "title": title, "path": show(sp), "epic": epic, "epics": jira_epics(imd)[1]}
    lines = P["lines"]
    stories = []
    for n, r in sorted(live.items()):
        b = briefs[n]
        reasons = []
        if not meta["approved"]:
            reasons.append("danh sách story chưa duyệt (status %s)" % (status or "trống"))
        miss, empty = brief_missing(b)
        if miss or empty:
            reasons.append("brief thiếu hoặc để trống mục: %s" % ", ".join(miss + empty))
        btxt = "\n".join(lines[b["start"]:b["end"]])
        if re.search(r"❓\s*`?PO", btxt):
            reasons.append("còn ❓PO")
        qsec = brief_section(b, "Câu hỏi còn mở")
        if qsec and any(BLOCK_MARK.search(l) for l in real_lines(qsec["lines"])):
            reasons.append("câu hỏi còn mở có câu chặn")
        badr = [k for k, _, content, _ in brief_rules(b) if k not in rules or norm_rule(content) != norm_rule(rules[k]["text"])]
        if badr:
            reasons.append("trích lệch mục Rule mới: %s" % ", ".join("BR%d" % k for k in badr))
        sid = story_code(feat, n)
        body = []
        for s in b["secs"]:
            body += ["## " + s["head"], ""] + [to_full(re.sub(r"<!--.*?-->", "", l).rstrip(), feat) for l in s["lines"]]
        body = tidy(body)
        name = r["name"] or b["title"]
        ref = "Danh sách story %s v%s%s%s, %s · tag %s" % (
            title, ver, (", %s duyệt" % who) if who else "", (" ngày " + approved_at) if approved_at else "", meta["path"], meta["tag"])
        gone = [d for d in r["deps"] if d not in live]
        if gone:
            reasons.append("phụ thuộc %s không có hoặc đã bỏ" % ", ".join(story_code(feat, d) for d in gone))
        stories.append({"num": n, "sid": sid, "title": name, "prio": r["prio"], "jprio": r["jprio"], "deps": [d for d in r["deps"] if d in live],
                        "task": r["task"], "reasons": reasons, "body": body, "ref": ref,
                        "md": "\n".join(body) + "\n\n## Tham chiếu\n\n" + ref + "\n",
                        "desc": jira_wiki(body, ref), "body_hash": hashlib.sha256("\n".join(body).encode("utf-8")).hexdigest()})
    own = {s["num"]: [x for x in s["reasons"] if not x.startswith("danh sách story chưa duyệt")] for s in stories}
    for s in stories:
        bad = [k for k in s["deps"] if own.get(k)]
        if bad:
            s["reasons"].append("phụ thuộc %s chưa đạt" % ", ".join(story_code(feat, k) for k in bad))
    return meta, stories


def tidy(lines):
    """Bỏ dòng trống liền nhau và dòng trống ở đầu, cuối."""
    out = []
    for ln in lines:
        if not ln.strip() and (not out or not out[-1].strip()):
            continue
        out.append(ln)
    while out and not out[-1].strip():
        out.pop()
    return out


JIRA_DESC_MAX = 32000


def jira_wiki(lines, ref):
    """Story Brief sang cú pháp Jira: heading in đậm, gạch đầu dòng •, bảng thành dòng, sơ đồ thay bằng một câu."""
    out, fence = [], False
    for k, raw in enumerate(lines):
        st = re.sub(r"<br\s*/?>", " \\\\ ", re.sub(r"<!--.*?-->", "", raw)).strip()
        if st.startswith(("```", "~~~")):
            if not fence:
                out.append("(Sơ đồ: xem trong file brief)")
            fence = not fence
            continue
        if fence or not st:
            continue
        if st.startswith("|"):
            cells = split_cells(st)
            if is_sep_row(cells):
                continue
            cells = [c for c in (x.strip() for x in cells) if c]
            if not cells:
                continue
            nxt = lines[k + 1].strip() if k + 1 < len(lines) else ""
            head = nxt.startswith("|") and is_sep_row(split_cells(nxt))
            st = ("*%s*" if head else "• %s") % " · ".join(clean(c) for c in cells)
        elif re.match(r"#{1,6}\s", st):
            st = "*%s*" % clean(re.sub(r"^#{1,6}\s*", "", st)).upper()
        else:
            st = re.sub(r"^[-*+]\s+", "• ", st)
            st = re.sub(r"\*\*(.+?)\*\*", "\x02\\1\x02", st)
            st = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"\1", st)
            st = st.replace("\x02", "*").replace("`", "")
        st = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", "\x00\\1|\\2\x01", st)
        st = re.sub(r"([\[\]{}])", r"\\\1", st)
        out.append(st.replace("\x00", "[").replace("\x01", "]"))
    out += ["*THAM CHIẾU*", ref]
    text = " \\\\ ".join(out)
    if len(text) > JIRA_DESC_MAX:
        cut = " \\\\ (Mô tả dài quá giới hạn của Jira, xem đủ trong file brief) \\\\ *THAM CHIẾU* \\\\ " + ref
        text = text[:JIRA_DESC_MAX - len(cut)] + cut
    return text


def pick_story(stories, arg):
    """Story ứng với arg: ST2, APP-F012-ST2 hoặc 2."""
    m = re.search(r"(?:^|-)ST(\d+)$", (arg or "").strip(), re.I) or re.fullmatch(r"(\d+)", (arg or "").strip())
    return [s for s in stories if m and s["num"] == int(m.group(1))]


def brief_path(meta, s):
    return meta["intent"] / "stories" / ("%s.md" % s["sid"])


def brief_file(meta, s):
    """Nội dung file brief làm đầu vào cho intent AWS: frontmatter, dòng nguồn, mười mục, tham chiếu."""
    head = ["---", "feature: %s" % meta["feat"], "story: %s" % s["sid"], "version: %s" % meta["ver"],
            "status: %s" % (meta["status"] or "draft"), "---", "# %s: %s" % (s["sid"], s["title"]), "",
            "Yêu cầu: %s (%s) · Danh sách story v%s%s%s · tag %s" % (
                meta["title"], meta["feat"], meta["ver"], (", %s duyệt" % meta["approver"]) if meta["approver"] else "",
                (" ngày " + meta["approved_at"]) if meta["approved_at"] else "", meta["tag"])]
    if s["deps"]:
        head.append("Bắt đầu sau khi %s đã merge." % ", ".join(story_code(meta["feat"], k) for k in s["deps"]))
    return "\n".join(head + [""] + s["body"]) + "\n"


JIRA_COLS = ["Project key", "Project name", "Project type", "Issue Type", "Summary", "Priority", "Description",
             "Epic Link", "Labels", "Labels", "Comment"]
JIRA_KEY = re.compile(r"\b([A-Z][A-Z0-9]+-\d+)\b")


def jira_config():
    """(project key, project name, project type) từ frontmatter domain/domain.md."""
    fm = frontmatter(read(DOMAIN_MD) or "")
    return (clean(fm.get("jira_project_key", "")).strip("\"'"), clean(fm.get("jira_project_name", "")).strip("\"'"),
            clean(fm.get("jira_project_type", "")).strip("\"'") or "software")


def jira_push_config():
    """(loại issue cho story, cách gắn Epic) từ frontmatter domain.md: jira_story_type mặc định Story,
    jira_epic_mode là parent (Jira Cloud mới) hoặc epic-link (trường Epic Link cũ), mặc định parent."""
    fm = frontmatter(read(DOMAIN_MD) or "")
    return (clean(fm.get("jira_story_type", "")).strip("\"'") or "Story",
            clean(fm.get("jira_epic_mode", "")).strip("\"'").lower() or "parent")


def intent_row(imd, name):
    """Ô thứ hai của dòng bảng trong intent.md có ô đầu bắt đầu bằng name."""
    for ln in (imd or "").splitlines():
        if ln.strip().startswith("|"):
            cells = split_cells(ln)
            if cells and clean(cells[0]).lower().startswith(name.lower()):
                return cell(cells, 1)
    return ""


def jira_epics(imd):
    """(Epic, mọi Epic) từ dòng Jira Epic của intent.md."""
    keys = list(dict.fromkeys(JIRA_KEY.findall(intent_row(imd, "Jira Epic"))))
    return (keys[0] if keys else ""), keys


def jira_rows(meta, stories):
    key, name, ptype = jira_config()
    rows = []
    for s in stories:
        com = ["Nguồn: danh sách story v%s%s, tag %s." % (meta["ver"], (" duyệt ngày " + meta["approved_at"]) if meta["approved_at"] else "", meta["tag"]),
               "Điều kiện sẵn sàng: " + ("đạt." if not s["reasons"] else "chưa đạt, " + "; ".join(s["reasons"]) + "."),
               "Brief làm đầu vào cho intent AWS AI-DLC: stories/%s.md." % s["sid"]]
        if s["deps"]:
            com.append("Bắt đầu sau khi %s đã merge." % ", ".join(story_code(meta["feat"], k) for k in s["deps"]))
        rows.append([key, name, ptype, jira_push_config()[0], s["title"], s["jprio"], s["desc"], meta["epic"], meta["feat"], s["sid"],
                     "\n".join(com)])
    return rows


def jira_csv_text(rows, header=JIRA_COLS):
    import csv
    import io
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(header)
    w.writerows(rows)
    return buf.getvalue()


def jira_csv_path(meta):
    return meta["intent"] / "stories" / ("story-list-v%s.csv" % meta["ver"])


def csv_version(p):
    """Khoá sắp xếp file Story List theo phiên bản: v1.10 đứng sau v1.9."""
    m = re.search(r"story-list-v(\d+(?:\.\d+)*)", p.name)
    return tuple(int(x) for x in m.group(1).split(".")) if m else ()


def stories_cmd(intent, write_out=False, only=None):
    meta, stories = story_handoff(intent)
    if meta is None:
        print(stories)
        return 2
    if only:
        stories = pick_story(stories, only)
        if not stories:
            print("stories.md không có story %s." % only)
            return 2
    key, name, _ = jira_config()
    print("# Story List: %s · danh sách story v%s (%s) · mã tính năng %s\n" % (meta["intent"].name, meta["ver"], meta["status"] or "chưa ghi status", meta["feat"]))
    notes = []
    if meta["ifeat"] and meta["sfeat"] and meta["ifeat"] != meta["sfeat"]:
        notes.append("intent.md ghi feature %s, stories.md ghi %s. Dùng %s; sửa frontmatter stories.md cho khớp." % (meta["ifeat"], meta["sfeat"], meta["ifeat"]))
    if not key or not name:
        notes.append("domain.md chưa có jira_project_key hoặc jira_project_name ở frontmatter, cột Project key và Project name sẽ trống.")
    if not meta["epic"]:
        notes.append("intent.md chưa có mã Epic ở dòng Jira Epic, cột Epic Link sẽ trống.")
    elif len(meta["epics"]) > 1:
        notes.append("intent.md có nhiều Epic (%s), dùng %s." % (", ".join(meta["epics"]), meta["epic"]))
    for x in notes:
        print("Lưu ý: " + x)
    if notes:
        print()
    jmap = load_jira_map(meta["intent"])
    print(md_table(["Story", "Tên", "Ưu tiên", "Phụ thuộc", "Epic", "Sẵn sàng", "Lý do", "Jira"],
                   [(s["sid"], s["title"], s["prio"] or "-", ", ".join(story_code(meta["feat"], k) for k in s["deps"]) or "-",
                     meta["epic"] or "-", "đạt" if not s["reasons"] else "chưa đạt", "; ".join(s["reasons"]) or "-",
                     (jmap.get(s["sid"]) or {}).get("key") or "-") for s in stories]))
    rows = jira_rows(meta, stories)
    path = jira_csv_path(meta)
    sd = meta["intent"] / "stories"
    prev = sorted((p for p in sd.glob("story-list-v*.csv") if p != path), key=csv_version) if sd.is_dir() else []
    if prev:
        import csv
        old = {}
        with open(prev[-1], encoding="utf-8", newline="") as fh:
            data = list(csv.reader(fh))
        hdr = data[0] if data else []
        if "Labels" in hdr and "Description" in hdr:
            li, di = hdr.index("Labels") + 1, hdr.index("Description")
            for r in data[1:]:
                if len(r) > max(li, di):
                    old[r[li]] = r[di]
        si, di = JIRA_COLS.index("Labels") + 1, JIRA_COLS.index("Description")
        body = lambda d: d.split("*THAM CHIẾU*")[0]  # dòng tham chiếu mang phiên bản, không tính là đổi
        changed = [r[si] for r in rows if r[si] in old and body(old[r[si]]) != body(r[di])]
        added = [r[si] for r in rows if r[si] not in old]
        print("\nSo với %s: đổi %s; mới %s. Story đã import thì sửa trên Jira theo danh sách này; story đã mở intent AWS thì báo phía phát triển." % (
            prev[-1].name, ", ".join(changed) or "không có", ", ".join(added) or "không có"))
        gone = sorted(k for k in old if k and k not in {r[si] for r in rows})
        if gone and not only:
            print("Story có ở bản trước, không còn trong danh sách: %s. Đóng hoặc huỷ trên Jira, không xoá." % ", ".join(gone))
    if not write_out:
        print("\nChạy thử, chưa ghi gì. Thêm --write để ghi file brief và %s." % rel(path, meta["intent"]))
        return 0
    if not meta["approved"]:
        print("\nChỉ ghi file brief và Story List từ stories.md đã duyệt. stories.md đang %s." % (meta["status"] or "chưa ghi status"))
        return 2
    for s in stories:
        write(brief_path(meta, s), brief_file(meta, s))
    if not only:
        write(path, jira_csv_text(rows))
    print("\nĐã ghi %d file brief%s. Brief là đầu vào của intent AWS AI-DLC; import CSV lên Jira bằng chức năng import."
          % (len(stories), "" if only else " và %s, %d story" % (rel(path, meta["intent"]), len(rows))))
    print('Sau khi commit: git tag -a %s -m "stories v%s đã duyệt" && git push origin %s' % (meta["tag"], meta["ver"], meta["tag"]))
    return 0


def dor(intent, story=None):
    meta, stories = story_handoff(intent)
    if meta is None:
        print(stories)
        return 2
    if story:
        stories = pick_story(stories, story)
        if not stories:
            print("stories.md không có story %s." % story)
            return 2
    npass = sum(1 for s in stories if not s["reasons"])
    print("# Điều kiện sẵn sàng: %s · danh sách story v%s\n" % (meta["intent"].name, meta["ver"]))
    print(md_table(["Story", "Tên", "Đạt?", "Lý do"], [(s["sid"], s["title"], "Đạt" if not s["reasons"] else "Chưa đạt", "; ".join(s["reasons"]) or "-") for s in stories]))
    print("\nKết luận: %d/%d story đạt điều kiện sẵn sàng." % (npass, len(stories)))
    return 0 if npass == len(stories) else 1


# ================================================================ đẩy story lên Jira qua MCP
# Script lập kế hoạch và ghi kết quả; AI gọi công cụ Jira của MCP. Engine không phụ thuộc MCP: không có MCP thì dùng CSV.
LABEL_NOT_READY = "not-ready"
LABEL_REMOVED = "removed-from-stories"
OWN_LABELS = (LABEL_NOT_READY, LABEL_REMOVED)
REMOTE_SAME = 0.95  # tỉ lệ giống nhau tối thiểu giữa mô tả trên Jira và bản đẩy lần trước, sau khi bỏ định dạng
FULL_ID = re.compile(r"\b(?:[A-Z][A-Z0-9]*-F\d+-ST\d+|BR-[A-Z][A-Z0-9]*-F\d+-\d+)\b")
SYNC_RESULTS = ("ok", "found", "failed", "skipped")


def jira_map_path(intent):
    return Path(intent) / "stories" / "jira-map.json"


def jira_plan_path(intent):
    return Path(intent) / "stories" / "jira-plan.json"


def load_jira_map(intent):
    """{mã story: bản ghi lần đẩy cuối} từ stories/jira-map.json; {} khi chưa đẩy lần nào hoặc file hỏng."""
    try:
        data = json.loads(read(jira_map_path(intent)) or "{}")
    except ValueError:
        return {}
    return data.get("stories", {}) if isinstance(data, dict) else {}


def story_hash(p):
    """Dấu nội dung của một story trên Jira. Dùng dấu thân brief, không dùng dòng tham chiếu, để chỉ nâng phiên bản danh sách
    story mà brief không đổi thì story giữ nguyên."""
    keys = ("summary", "body_hash", "priority", "epic", "labels", "blocked_by")
    blob = json.dumps({k: p.get(k) for k in keys}, ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def plain_words(text):
    t = unicodedata.normalize("NFC", text or "").casefold()
    return re.sub(r"[^\w]+", " ", t).split()


def remote_edited(pushed, remote):
    """Câu mô tả chỗ issue trên Jira khác bản đẩy lần trước, hoặc None. So nội dung chữ, bỏ định dạng."""
    out = []
    if remote.get("summary") is not None and clean(remote["summary"]) != clean(pushed.get("summary", "")):
        out.append("Summary")
    if remote.get("description") is not None:
        r = difflib.SequenceMatcher(None, plain_words(pushed.get("description", "")), plain_words(remote["description"]), autojunk=False).ratio()
        if r < REMOTE_SAME:
            out.append("Description khác bản đẩy lần trước, chỉ giống %d%%" % int(r * 100))
    return ", ".join(out) or None


def jira_plan(intent, remote=None, overwrite=()):
    """(meta, kế hoạch) hoặc (None, thông báo). Mỗi mục: create, update, unchanged, remove, conflict."""
    meta, stories = story_handoff(intent)
    if meta is None:
        return None, stories
    if not meta["approved"]:
        return None, "Chỉ đẩy story từ stories.md đã duyệt. stories.md đang %s." % (meta["status"] or "chưa ghi status")
    key, _, _ = jira_config()
    itype, emode = jira_push_config()
    jmap = load_jira_map(meta["intent"])
    src = "danh sách story v%s, tag %s" % (meta["ver"], meta["tag"])
    known = sorted({v["key"] for v in jmap.values() if v.get("key")})
    items = []
    for s in stories:
        sid = s["sid"]
        labels = [meta["feat"], sid] + ([LABEL_NOT_READY] if s["reasons"] else [])
        p = {"sid": sid, "summary": s["title"], "description": s["md"], "body_hash": s["body_hash"], "priority": s["jprio"], "epic": meta["epic"],
             "labels": labels, "blocked_by": [story_code(meta["feat"], k) for k in s["deps"]], "reasons": s["reasons"]}
        p["hash"] = story_hash(p)
        old = jmap.get(sid)
        if not old or not old.get("key"):
            p["action"] = "create"
            p["jql"] = 'project = %s AND labels = "%s"' % (key or "<project>", sid) + (" AND key not in (%s)" % ", ".join(known) if known else "")
            com = ["Tạo từ %s. Brief làm đầu vào cho intent AWS AI-DLC: stories/%s.md." % (src, sid)]
            if s["reasons"]:
                com.append("Chưa đạt điều kiện sẵn sàng: %s." % "; ".join(s["reasons"]))
            p["comment"] = " ".join(com)
        else:
            p["key"] = old["key"]
            was = set(old.get("labels") or [])
            p["labels_add"] = [l for l in labels if l not in was]
            p["labels_remove"] = [l for l in was if l not in labels] + ([LABEL_REMOVED] if old.get("removed") else [])
            p["links_add"] = [d for d in p["blocked_by"] if d not in (old.get("blocked_by") or [])]
            if old.get("hash") == p["hash"] and not old.get("removed") and not p["links_add"]:
                p["action"] = "unchanged"
            else:
                p["action"] = "update"
                ids_old, ids_new = set(FULL_ID.findall(old.get("description", ""))), set(FULL_ID.findall(p["description"]))
                com = ["Cập nhật theo %s." % src]
                if old.get("removed"):
                    com.append("Story có lại trong danh sách, bỏ nhãn %s." % LABEL_REMOVED)
                add, gone = sorted(ids_new - ids_old - {sid}), sorted(ids_old - ids_new)
                if add:
                    com.append("Mã thêm: %s." % ", ".join(add))
                if gone:
                    com.append("Mã bỏ: %s." % ", ".join(gone))
                if not add and not gone and old.get("description") != p["description"]:
                    com.append("Brief đổi, mã giữ nguyên. Story đã mở intent AWS thì báo phía phát triển.")
                if LABEL_NOT_READY in p["labels_add"] or (s["reasons"] and old.get("reasons") != s["reasons"]):
                    com.append("Chưa đạt điều kiện sẵn sàng: %s." % "; ".join(s["reasons"]))
                elif LABEL_NOT_READY in p["labels_remove"]:
                    com.append("Đã đạt điều kiện sẵn sàng.")
                p["comment"] = " ".join(com)
                rem = (remote or {}).get(old["key"]) or (remote or {}).get(sid)
                why = remote_edited(old, rem) if rem else None
                if why and sid not in overwrite:
                    p["action"], p["edited"] = "conflict", why
        items.append(p)
    now_ids = {p["sid"] for p in items}
    for sid, old in sorted(jmap.items()):
        if sid in now_ids or not old.get("key") or old.get("removed"):
            continue
        items.append({"sid": sid, "key": old["key"], "action": "remove", "summary": old.get("summary", ""),
                      "labels_add": [LABEL_REMOVED], "labels_remove": [], "hash": old.get("hash", ""),
                      "comment": "Story không còn trong %s. Issue giữ nguyên, gắn nhãn %s; đóng hoặc huỷ theo quy trình của team." % (src, LABEL_REMOVED)})
    plan = {"intent": meta["intent"].name, "version": meta["ver"], "tag": meta["tag"], "project": key, "issue_type": itype,
            "epic_mode": emode, "items": items}
    plan["digest"] = hashlib.sha256(json.dumps([(p["sid"], p["action"] if p["action"] != "conflict" else "update", p["hash"])
                                                for p in items], sort_keys=True).encode("utf-8")).hexdigest()[:16]
    return meta, plan


def jira_sync(intent, remote_path=None, overwrite=None, record_path=None, words=None, who=None):
    if record_path:
        return jira_record(intent, record_path, words, who)
    remote = None
    if remote_path:
        try:
            remote = json.loads(read(Path(remote_path)) or "")
        except ValueError:
            remote = None
        if not isinstance(remote, dict) or not all(isinstance(v, dict) for v in remote.values()):
            print("Không đọc được %s: cần JSON dạng {\"<mã issue>\": {\"summary\": ..., \"description\": ...}}." % remote_path)
            return 2
    ow = [x for x in re.split(r"[,\s]+", overwrite or "") if x]
    meta, plan = jira_plan(intent, remote, ow)
    if meta is None:
        print(plan)
        return 2
    if not plan["project"]:
        print("domain.md chưa có jira_project_key ở frontmatter, chưa đẩy được. Xem DOMAIN-SETUP.md mục 5.")
        return 2
    items = plan["items"]
    print("# Đẩy story lên Jira: %s · danh sách story v%s · dự án %s · %s\n" % (plan["intent"], plan["version"], plan["project"],
          "Epic gắn qua trường parent" if plan["epic_mode"] == "parent" else "Epic gắn qua trường Epic Link"))
    act = {"create": "tạo", "update": "cập nhật", "unchanged": "giữ nguyên", "remove": "gắn nhãn " + LABEL_REMOVED,
           "conflict": "đã sửa trên Jira, chờ PO"}
    rows = []
    for p in items:
        lab = " ".join(["+" + l for l in p.get("labels_add", [])] + ["-" + l for l in p.get("labels_remove", [])]) \
            if p.get("key") else " ".join(p.get("labels", []))
        note = p.get("edited") or "; ".join(p.get("reasons") or []) or "-"
        rows.append((p["sid"], p.get("key") or "-", act[p["action"]], lab or "-", note))
    print(md_table(["Story", "Jira", "Việc", "Nhãn", "Ghi chú"], rows))
    count = {a: sum(1 for p in items if p["action"] == a) for a in act}
    print("\nTạo %d, cập nhật %d, giữ nguyên %d, gắn nhãn bỏ %d, chờ PO %d. Mã kế hoạch %s."
          % (count["create"], count["update"], count["unchanged"], count["remove"], count["conflict"], plan["digest"]))
    nr = sum(1 for p in items if LABEL_NOT_READY in p.get("labels", []))
    if nr:
        print("%d story chưa đạt điều kiện sẵn sàng vẫn được đẩy, mang nhãn %s và comment ghi lý do." % (nr, LABEL_NOT_READY))
    if count["conflict"]:
        print("Issue đã bị sửa trên Jira sau lần đẩy trước. PO chọn giữ bản trên Jira (bỏ qua story đó) hoặc ghi đè: "
              "chạy lại với --overwrite <mã story>.")
    if remote is None and any(p["action"] == "update" for p in items):
        print("Chưa đối chiếu bản trên Jira. Lấy Summary và Description của các issue cần cập nhật, ghi vào một file JSON, "
              "chạy lại với --remote <file> trước khi trình PO.")
    write(jira_plan_path(meta["intent"]), json.dumps(plan, ensure_ascii=False, indent=1) + "\n")
    print("\nĐã ghi kế hoạch vào %s. Trình bảng trên cho PO; PO đồng ý thì đẩy theo kế hoạch, ghi kết quả vào một file JSON "
          "và chạy: jira-sync %s --record <file> --words \"<lời PO>\"." % (rel(jira_plan_path(meta["intent"]), meta["intent"]), show(meta["intent"])))
    return 0


def jira_record(intent, record_path, words, who=None):
    """Ghi kết quả đẩy vào stories/jira-map.json và một DEC. Cần lời PO trong RECENT_TURNS lượt gần nhất."""
    intent = resolve_intent(intent)
    if not (words or "").strip():
        print("Thiếu --words: cần lời đồng ý đẩy của PO, nguyên văn.")
        return 2
    msg = presence_recent(words, "đồng ý đẩy story lên Jira")
    if msg:
        print("Không ghi: " + msg)
        return 2
    try:
        saved = json.loads(read(jira_plan_path(intent)) or "")
        results = json.loads(read(Path(record_path)) or "")
    except ValueError:
        print("Không đọc được %s hoặc %s." % (rel(jira_plan_path(intent), intent), record_path))
        return 2
    if not isinstance(saved, dict) or not isinstance(results, dict) or not all(isinstance(v, dict) for v in results.values()):
        print("%s phải là JSON dạng {\"<mã story>\": {\"key\": \"<mã issue>\", \"status\": \"ok\"}}." % record_path)
        return 2
    meta, plan = jira_plan(intent)
    if meta is None:
        print(plan)
        return 2
    if saved.get("digest") != plan["digest"]:
        print("stories.md hoặc jira-map.json đã đổi sau lần xem trước (mã %s, nay %s). Chạy lại jira-sync, trình PO bản mới."
              % (saved.get("digest"), plan["digest"]))
        return 2
    by_sid = {p["sid"]: p for p in plan["items"]}
    bad = [s for s in results if s not in by_sid]
    wrong = [s for s, r in results.items() if (r or {}).get("status") not in SYNC_RESULTS]
    nokey = [s for s, r in results.items() if (r or {}).get("status") in ("ok", "found") and not JIRA_KEY.fullmatch(str(r.get("key", "")))]
    if bad or wrong or nokey:
        print("Kết quả không khớp kế hoạch: %s." % "; ".join(
            x for x in ["không có trong kế hoạch: " + ", ".join(bad) if bad else "",
                        "status phải là " + ", ".join(SYNC_RESULTS) + ": " + ", ".join(wrong) if wrong else "",
                        "thiếu mã issue: " + ", ".join(nokey) if nokey else ""] if x))
        return 2
    path = jira_map_path(intent)
    try:
        data = json.loads(read(path) or "{}")
    except ValueError:
        data = {}
    jmap = data.setdefault("stories", {})
    stamp = now().strftime("%Y-%m-%d %H:%M")
    done = {"create": [], "update": [], "remove": [], "found": []}
    failed = []
    keys = {k: v.get("key") for k, v in jmap.items() if not v.get("removed")}
    keys.update({s: x.get("key") for s, x in results.items() if x.get("key")})
    for sid, r in results.items():
        p, st = by_sid[sid], r["status"]
        if st in ("failed", "skipped"):
            if st == "failed":
                failed.append(sid)
            continue
        if p["action"] == "remove":
            jmap[sid] = dict(jmap.get(sid, {}), removed=True, pushed_at=stamp)
            done["remove"].append(sid)
            continue
        jmap[sid] = {"key": r["key"], "version": plan["version"], "summary": p["summary"], "description": p["description"],
                     "labels": p["labels"], "blocked_by": [d for d in p["blocked_by"] if keys.get(d)], "reasons": p["reasons"],
                     "hash": p["hash"] if st == "ok" else "", "removed": False, "pushed_at": stamp}
        done["found" if st == "found" else ("create" if p["action"] == "create" else "update")].append(sid)
    data["project"] = plan["project"]
    write(path, json.dumps(data, ensure_ascii=False, indent=1, sort_keys=True) + "\n")
    parts = [("tạo %d" % len(done["create"])) if done["create"] else "", ("cập nhật %d" % len(done["update"])) if done["update"] else "",
             ("nhận issue có sẵn %d" % len(done["found"])) if done["found"] else "",
             ("gắn nhãn %s %d" % (LABEL_REMOVED, len(done["remove"]))) if done["remove"] else ""]
    what = "Đẩy story của danh sách story v%s lên Jira %s: %s" % (plan["version"], plan["project"], ", ".join(x for x in parts if x) or "không đổi gì")
    who = (who or git_user() or "PO").strip()
    so = load_state(intent)
    dtext = read(intent / "decisions.md") or "# Decisions: %s\n" % intent.name
    dec = next_dec(dtext)
    new_dec, _ = add_decision(dtext, {"DEC": dec, "Ngày": stamp, "Stage": "-", "Quyết định": what,
                                      "Nguyên văn": '"%s"' % words.strip().strip('"“”'), "Người quyết": who, "Read when": "story-list"})
    write(intent / "decisions.md", new_dec)
    if so is not None:
        lines = so.text.splitlines()
        append_log(lines, "- %s %s bởi %s, %s" % (stamp, what, who, dec))
        write(so.path, "\n".join(lines) + "\n")
    print("Đã ghi %s vào %s, %s." % (what, rel(path, intent), dec))
    if done["found"]:
        print("Issue có sẵn trên Jira (%s) đã nhận vào map; lần chạy sau sẽ đối chiếu và cập nhật." % ", ".join(done["found"]))
    if failed:
        print("Chưa đẩy được: %s. Chạy lại jira-sync để thử lần nữa." % ", ".join(failed))
    print("Commit %s cùng decisions.md; chạy index --write để INDEX.md có mã issue." % rel(path, intent))
    return 0


# ================================================================ manifest
MANIFEST_DIRS = ("engine", ".claude/commands", ".claude/agents")
MANIFEST_FILES = ("AGENTS.md", "CLAUDE.md", "GLOSSARY.md", "README.md", "USER-GUIDE.md", "DOMAIN-SETUP.md", "VERSION", "CHANGELOG.md",
                  ".claude/settings.json")


def engine_files():
    found = set()
    rc, out = git("ls-files", "-z", "--", *(list(MANIFEST_DIRS) + list(MANIFEST_FILES)))
    if rc == 0:
        found.update(p for p in out.split("\0") if p and (REPO / p).is_file())
    for d in MANIFEST_DIRS:
        for root, dirs, files in os.walk(str(REPO / d)):
            dirs[:] = [x for x in dirs if x not in ("__pycache__", ".git")]
            for fn in files:
                if fn == ".DS_Store" or fn.endswith(".pyc"):
                    continue
                found.add((Path(root) / fn).relative_to(REPO).as_posix())
    found.update(f for f in MANIFEST_FILES if (REPO / f).is_file())
    return sorted(p for p in found if p != "engine/MANIFEST.txt")


def sha256(path):
    h = hashlib.sha256()
    with open(str(path), "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def manifest(write_out=False):
    files = engine_files()
    ver = (read(REPO / "VERSION") or "").strip() or "chưa có file VERSION"
    lines = ["# PO-Workflow engine manifest · VERSION %s · %d file · sinh ngày %s bằng po-tools.py manifest" % (ver, len(files), today().isoformat())]
    lines += ["%s  %s" % (sha256(REPO / p), p) for p in files]
    text = "\n".join(lines) + "\n"
    if write_out:
        write(MANIFEST, text)
        print("Đã ghi %s, %d file." % (rel(MANIFEST, REPO), len(files)))
    else:
        print(text, end="")
    return 0


def engine_check(strict=False):
    text = read(MANIFEST)
    if text is None:
        print("Chưa có engine/MANIFEST.txt. Chạy: python3 engine/scripts/po-tools.py manifest --write")
        return 2
    want = {}
    for ln in text.splitlines():
        if ln.startswith("#") or not ln.strip():
            continue
        parts = ln.split("  ", 1)
        if len(parts) == 2:
            want[parts[1].strip()] = parts[0].strip()
    head = next((l for l in text.splitlines() if l.startswith("#")), "")
    have = engine_files()
    modified = [p for p in have if p in want and sha256(REPO / p) != want[p]]
    missing = [p for p in want if not (REPO / p).is_file()]
    new = [p for p in have if p not in want]
    print("# Engine so với manifest\n")
    print(head.lstrip("# "))
    print("")
    for title, items in (("Bị sửa", modified), ("Mất", missing), ("Mới, chưa có trong manifest", new)):
        print("## %s (%d)" % (title, len(items)))
        for p in items:
            print("- " + p)
        print("")
    if modified or missing or (strict and new):
        print("Kết luận: engine khác bản manifest. Sửa engine là việc của người giữ engine; sửa xong chạy selftest, "
              "manifest --write và ghi CHANGELOG. VERSION chỉ tăng khi phát hành, xem AGENTS.md mục Sửa engine.")
        return 1
    print("Kết luận: engine khớp manifest%s." % (", có file mới chưa ghi vào manifest; --strict coi đây là lỗi" if new else ""))
    return 0


# ================================================================ doctor
def resolve_ref(token):
    t = token.split("§")[0].strip().rstrip(",;")
    if not t:
        return None, None
    if "/" in t:
        return t, data_path(t).exists()
    for base in ("engine/knowledge", "domain/", "engine/templates", "engine/verification", "engine/protocol", ""):
        if (data_path(base) / t if base else REPO / t).exists():
            return t, True
    return t, False


def doctor():
    rows = []

    def add(name, level, detail, fix="-"):
        rows.append((name, level, detail, fix))

    name = git_user()
    add("git user.name", "Đạt" if name else "Lỗi", name or "chưa đặt, approve sẽ ghi người quyết là PO",
        "-" if name else 'git config --global user.name "Họ Tên"')
    pv = "%d.%d.%d" % sys.version_info[:3]
    add("Python từ 3.9", "Đạt" if sys.version_info >= (3, 9) else "Lỗi", pv, "-" if sys.version_info >= (3, 9) else "Cài Python 3.9 trở lên")
    cwd = Path.cwd()
    ok = (cwd / "AGENTS.md").exists() and (cwd / "engine").is_dir()
    add("Chạy từ gốc repo", "Đạt" if ok else "Lỗi", str(cwd), "-" if ok else 'cd "%s"' % REPO)
    sj = read(REPO / ".claude" / "settings.json") or ""
    if "po-hook.py" in sj:
        hb = ROOT / ".po" / "hooks" / "UserPromptSubmit.last"
        cpd = os.environ.get("CLAUDE_PROJECT_DIR", "")
        elsewhere = bool(cpd) and Path(cpd).resolve() != ROOT.resolve()
        fix = ("Mở Claude Code đúng thư mục gốc repo: VS Code chọn File, Open Folder, mở thư mục repo, sau đó mở phiên mới; "
               "ở terminal thì cd vào repo, sau đó chạy claude. Kiểm python3 chạy được, xem .claude/settings.json")
        if elsewhere:
            add("Hook ghi lượt PO", "Cảnh báo", "phiên Claude Code đang mở ở %s, không phải gốc repo, nên hook của repo không chạy" % cpd, fix)
        else:
            add("Hook ghi lượt PO", "Đạt" if hb.exists() else "Cảnh báo",
                ("chạy lần cuối %s" % (read(hb) or "").strip()) if hb.exists() else
                "chưa chạy lần nào trên máy này, approve và các lệnh quyết định sẽ từ chối", "-" if hb.exists() else fix)
    rc, out = git("status", "--porcelain", "--", "intents", "memory")
    if rc != 0:
        add("Thay đổi chưa commit ở intents/, memory/", "Cảnh báo", "không chạy được git status", "Kiểm lại git")
    else:
        ch = [l for l in out.splitlines() if l.strip()]
        add("Thay đổi chưa commit ở intents/, memory/", "Cảnh báo" if ch else "Đạt",
            ("%d file: %s" % (len(ch), ", ".join(l[3:] for l in ch[:3]) + (", ..." if len(ch) > 3 else ""))) if ch else "không có",
            "Commit và push để người khác thấy" if ch else "-")
    # repo engine chưa có domain là trạng thái hợp lệ: báo một dòng, bỏ các kiểm phụ thuộc domain
    no_domain = not DOMAIN_MD.exists()
    if no_domain:
        add("Domain pack", "Cảnh báo", "chưa có domain/domain.md; đây là repo engine hoặc sản phẩm chưa dựng domain",
            "Tạo repo cho sản phẩm từ repo này, chạy /new-domain theo DOMAIN-SETUP.md")
    srcs = [] if no_domain else live_sources()
    stale = [] if no_domain else stale_sources()
    nodate = [s for s in srcs if s["kind"] == "sống" and not s["date"]]
    if no_domain:
        pass
    elif not srcs:
        add("Nguồn sống trong domain.md mục 2", "Cảnh báo", "không đọc được bảng nguồn", "Kiểm bảng mục 2 của domain.md")
    else:
        lvl = "Cảnh báo" if stale or nodate else "Đạt"
        det = "; ".join(["%s đối chiếu %s" % (s["name"], s["date_txt"]) for s in stale] + ["%s chưa có ngày" % s["name"] for s in nodate]) or \
            "%d nguồn sống, đều đối chiếu trong %d ngày" % (sum(1 for s in srcs if s["kind"] == "sống"), STALE_DAYS)
        add("Nguồn sống quá %d ngày" % STALE_DAYS, lvl, det, "Đọc lại nguồn, sửa KB và ngày đối chiếu" if lvl != "Đạt" else "-")
    dups = duplicate_features([INTENTS])
    add("Mã tính năng trùng", "Lỗi" if dups else "Đạt",
        "; ".join("%s ở %s" % (fid, ", ".join(i.name for i in its)) for fid, its in dups) or "không có",
        "PO đến sau đổi số bằng feature-id --next, sửa feature trong intent.md và stories.md" if dups else "-")
    nofeat = [p.name for p in sorted(INTENTS.iterdir()) if p.is_dir() and (p / "intent.md").exists()
              and stage_file(p, "story-breakdown").exists() and not intent_feature(p)] if INTENTS.is_dir() else []
    add("Intent có danh sách story chưa có mã tính năng", "Cảnh báo" if nofeat else "Đạt", ", ".join(nofeat) or "không có",
        "python3 engine/scripts/po-tools.py feature-id --assign intents/<intent>" if nofeat else "-")
    if not no_domain and not domain_code():
        add("Khoá code trong domain.md", "Cảnh báo", "chưa có, feature-id không cấp được mã", "Thêm code: <mã sản phẩm> vào frontmatter domain/domain.md")
    jk, jn, jt = jira_config()
    if not no_domain:
        add("Dự án Jira trong domain.md", "Đạt" if jk and jn else "Cảnh báo", "%s, %s, %s" % (jk, jn, jt) if jk and jn else "thiếu jira_project_key hoặc jira_project_name, Story List sẽ để trống cột Project",
            "-" if jk and jn else "Thêm jira_project_key, jira_project_name vào frontmatter domain/domain.md, xem DOMAIN-SETUP.md mục 5")
        sw = clean(frontmatter(read(DOMAIN_MD) or "").get("sprint_weeks", "")).strip("\"'")
        msw = re.match(r"(\d+(?:[.,]\d+)?)", sw)
        oks = bool(msw) and float(msw.group(1).replace(",", ".")) > 0
        add("Độ dài sprint trong domain.md", "Đạt" if oks else "Cảnh báo", ("%s tuần" % sw) if oks else "chưa có khoá sprint_weeks, story không có chuẩn cỡ để so",
            "-" if oks else "Thêm sprint_weeks: <số tuần> vào frontmatter domain/domain.md, xem DOMAIN-SETUP.md mục 5")
        itype, emode = jira_push_config()
        okm = emode in ("parent", "epic-link")
        add("Cách đẩy story lên Jira", "Đạt" if okm else "Lỗi", "loại issue %s, Epic gắn qua %s" % (itype, emode),
            "-" if okm else "jira_epic_mode chỉ nhận parent hoặc epic-link, xem DOMAIN-SETUP.md mục 5")
    dl = (read(DOMAIN_MD) or "").splitlines()
    nums = set(int(m.group(1)) for _, lvl, t in headings(dl) if lvl == 2 for m in [re.match(r"(\d+)\.", clean(t))] if m)
    miss = [str(n) for n in range(1, 7) if n not in nums]
    if not no_domain:
        add("domain.md đủ mục 1 đến 6", "Lỗi" if miss or not dl else "Đạt",
            ("thiếu mục %s" % ", ".join(miss)) if dl and miss else ("không thấy domain/domain.md" if not dl else "đủ"),
            "Viết theo DOMAIN-SETUP.md" if miss or not dl else "-")
    if not no_domain:
        # KB tối thiểu và bản đồ KB, theo engine/standards/domain-kb.md mục 7
        dd = ROOT / "domain"
        miss_kb = [n for n in KB_MIN if not (dd / n).exists()]
        add("KB tối thiểu theo domain-kb.md", "Cảnh báo" if miss_kb else "Đạt", ("thiếu " + ", ".join(miss_kb)) if miss_kb else "đủ",
            "Dựng từ engine/templates/domain/, xem engine/standards/domain-kb.md mục 7" if miss_kb else "-")
        rng = section_lines(dl, lambda t: "bản đồ kb" in t.lower())
        mapped = []
        if rng:
            for t in parse_tables(dl, rng[0], rng[1]):
                for cells, _ in t["rows"]:
                    mapped += [x for x in backticks(cell(cells, 0)) if x.endswith(".md") and "<" not in x]
        lost = [x for x in mapped if not (dd / x).exists()]
        add("File trong bản đồ KB", "Cảnh báo" if lost else "Đạt", ("không có " + ", ".join(lost)) if lost else "%d file đều có" % len(mapped),
            "Tạo file hoặc sửa domain.md mục 3" if lost else "-")
    kb = [show(p) for p in sorted((ROOT / "domain").rglob("*.md")) if "chưa viết" in (read(p) or "")] if (ROOT / "domain").is_dir() else []
    bad_dg = []
    for p in sorted((ROOT / "domain").rglob("*.md")) if (ROOT / "domain").is_dir() else []:
        ls = (read(p) or "").splitlines()
        bad_dg += ["%s:%d %s" % (show(p), bl + 2 + k, msg) for bl, block in mermaid_blocks(ls) for k, msg in lint_mermaid(block)]
    add("Sơ đồ trong KB", "Cảnh báo" if bad_dg else "Đạt", "; ".join(bad_dg[:5]) + (" và %d lỗi khác" % (len(bad_dg) - 5) if len(bad_dg) > 5 else "") or "không có lỗi cú pháp",
        "Sửa theo engine/standards/diagrams.md mục 6" if bad_dg else "-")
    add("KB còn chữ 'chưa viết'", "Cảnh báo" if kb else "Đạt", ", ".join(kb) or "không có", "Viết nốt KB hoặc ghi vùng chưa phủ" if kb else "-")
    S = load_stages()
    bad = []
    for f in sorted(STAGES_DIR.glob("*.md")):
        st = parse_stage_file(f)
        for key in ("Template", "Checklist", "Knowledge"):
            for tok in backticks(st.meta.get(key, "")):
                if not re.search(r"\.md\b|/", tok):
                    continue
                t, ok = resolve_ref(tok)
                if no_domain and (tok.startswith("domain/") or "/" not in tok):
                    continue  # file của domain, chưa có ở repo engine
                if t and not ok:
                    bad.append("%s %s: %s" % (f.name, key, t))
    add("Đường dẫn Template, Checklist, Knowledge", "Lỗi" if bad else "Đạt", "; ".join(bad) or "mọi đường dẫn đều có", "Sửa bảng metadata của file stage" if bad else "-")
    nd = [n for n in S.notes if "Thư mục" in n]
    add("Bảng metadata stage", "Lỗi" if S.warnings else ("Cảnh báo" if S.notes else "Đạt"),
        "; ".join(S.warnings + S.notes)[:400] or "%d stage đọc được" % len(S.list),
        "Thêm dòng Thư mục và Lệch so với AWS vào bảng của file stage" if nd else ("Sửa file stage" if S.warnings else "-"))
    dfm = frontmatter(read(DOMAIN_MD))
    names = [x.strip() for x in [dfm.get("product", ""), dfm.get("company", "")] + dfm.get("names", "").strip("[]").split(",") if x.strip().strip("\"'")]
    names = list(dict.fromkeys(x.strip("\"'") for x in names))
    hits = []
    if names:
        rx = re.compile(r"(?<![A-Za-z0-9])(" + "|".join(re.escape(n) for n in names) + r")(?![A-Za-z0-9])", re.I)
        targets = [p for p in engine_files() if (p.startswith(("engine/", ".claude/commands/", ".claude/agents/")) or p == "AGENTS.md")
                   and not p.startswith("engine/tests/")]
        for p in targets:
            text = read(REPO / p)
            if text is None:
                continue
            for i, ln in enumerate(text.splitlines()):
                m = rx.search(ln)
                if m:
                    hits.append("%s:%d (%s)" % (p, i + 1, m.group(1)))
    add("Tên sản phẩm trong engine", "Lỗi" if hits else "Đạt",
        ("%d chỗ: %s" % (len(hits), ", ".join(hits[:5]) + (", ..." if len(hits) > 5 else ""))) if hits else ("không có %s" % ", ".join(names) if names else "domain.md không có product, company"),
        "Chuyển dữ kiện sản phẩm vào domain/" if hits else "-")
    print("# Doctor\n")
    print(md_table(["Kiểm tra", "Kết quả", "Chi tiết", "Cách sửa"], rows))
    nerr = sum(1 for r in rows if r[1] == "Lỗi")
    nwarn = sum(1 for r in rows if r[1] == "Cảnh báo")
    print("\nKết luận: %d Lỗi, %d Cảnh báo." % (nerr, nwarn))
    return 1 if nerr else 0


# ================================================================ selftest
COMMANDS = ("status", "next", "check", "trace", "approve", "review-start", "archive", "replay", "feature-id",
            "stories", "dor", "index", "doctor", "manifest", "engine-check", "selftest",
            "skip", "profile", "switch", "cr", "reopen", "jira-sync")
# Lệnh không có ca fixture, kèm lý do. Mọi lệnh khác phải có ít nhất một ca trong engine/tests/fixtures.
UNTESTED = {"selftest": "chính là bộ chạy các ca",
            "manifest": "đọc file engine của repo; CI chạy engine-check --strict trên repo thật ở mỗi lần push",
            "engine-check": "như manifest"}
# Lệnh không nhận thư mục intent: bộ chạy không chèn đường dẫn fixture vào sau tên lệnh.
NO_INTENT = ("index", "doctor", "manifest", "engine-check", "selftest")
HOOK_SCRIPT = REPO / "engine" / "scripts" / "po-hook.py"
COMPAT = ("chỉ chép engine", "chép engine và chạy migrate", "phải sửa intent bằng tay")


def parse_expected(path, errs=None):
    """Ca kiểm của một fixture. Dòng không nhận ra và ca không có điều kiện nào đều ghi vào errs."""
    errs = [] if errs is None else errs
    name = "%s/%s" % (Path(path).parent.name, Path(path).name)
    cases, cur = [], None
    for k, ln in enumerate((read(path) or "").splitlines(), 1):
        s = ln.strip()
        if not s or s.startswith("#"):
            continue
        m = re.fullmatch(r"\[(.+)\]", s)
        if m:
            parts = shlex.split(m.group(1))
            cur = {"cmd": parts[0], "args": parts[1:], "exit": None, "has": [], "not": [], "files": [], "label": m.group(1)}
            cases.append(cur)
            continue
        if cur is None:
            errs.append("%s:%d dòng nằm ngoài ca nào: %s" % (name, k, s[:60]))
            continue
        if s.startswith("mã thoát:"):
            v = s.split(":", 1)[1].strip()
            if v.isdigit():
                cur["exit"] = int(v)
            else:
                errs.append("%s:%d mã thoát không phải số: %s" % (name, k, v))
        elif s.startswith("không có:"):
            cur["not"].append(s.split(":", 1)[1].strip().replace("\\n", "\n"))
        elif s.startswith("có:"):
            cur["has"].append(s.split(":", 1)[1].strip().replace("\\n", "\n"))
        elif s.startswith("tệp "):
            fm_ = re.match(r"tệp\s+(\S+)\s+(có|không có|giữ nguyên mục):\s*(.*)$", s)
            if fm_:
                kind = {"có": "has", "không có": "not", "giữ nguyên mục": "keep"}[fm_.group(2)]
                cur["files"].append((fm_.group(1), kind, fm_.group(3).replace("\\n", "\n")))
            else:
                errs.append("%s:%d dòng tệp sai cú pháp: %s" % (name, k, s[:60]))
        else:
            errs.append("%s:%d dòng không nhận ra: %s" % (name, k, s[:60]))
    for c in cases:
        if c["exit"] is None and not (c["has"] or c["not"] or c["files"]):
            errs.append("%s: ca [%s] không có điều kiện nào, luôn đạt" % (name, c["label"]))
    return cases


def story_section_text(text, n):
    """Nội dung mục '## <n>.' của một file Markdown, dùng cho kiểm 'giữ nguyên mục' của selftest."""
    lines = (text or "").splitlines()
    hs = [(i, l, t) for i, l, t in headings(lines, body_start(lines)) if l <= 2]
    for k, (i, l, t) in enumerate(hs):
        m = re.match(r"(\d+)\.", clean(t))
        if l == 2 and m and m.group(1) == n:
            end = hs[k + 1][0] if k + 1 < len(hs) else len(lines)
            return "\n".join(lines[i:end])
    return None


def file_errors(orig_dir, work_dir, checks, root=None):
    errs = []
    for path, kind, val in checks:
        txt = read(Path(root) / path[len("{root}/"):]) if root and path.startswith("{root}/") else read(Path(work_dir) / path)
        if kind == "has" and (txt is None or val not in txt):
            errs.append("%s thiếu chuỗi '%s'" % (path, val) if txt is not None else "không có tệp %s" % path)
        elif kind == "not" and txt is not None and val in txt:
            errs.append("%s có chuỗi không được có '%s'" % (path, val))
        elif kind == "keep":
            orig = read(Path(orig_dir) / path)
            for n in val.split():
                if story_section_text(orig, n) != story_section_text(txt, n):
                    errs.append("%s: mục %s đã bị đổi" % (path, n))
    return errs


def doc_files():
    out = []
    for p in sorted(REPO.rglob("*.md")):
        r = p.relative_to(REPO).as_posix()
        if r.startswith(("intents/", "engine/tests/", ".git/", "node_modules/", ".po/")) or "/archive/" in r:
            continue
        out.append((r, p))
    return out


HISTORY_DOCS = ("CHANGELOG.md", "engine/standards/adr/")


def doc_sync_problems():
    """Tài liệu khớp script và engine: lệnh po-tools.py nhắc tới có thật, đường dẫn engine/ có thật,
    bảng stage ở README mục 3.2 đủ mã và tên của engine/stages. CHANGELOG và ADR ghi lịch sử, giữ nguyên tên cũ."""
    out = []
    for r, p in doc_files():
        if r.startswith(HISTORY_DOCS):
            continue
        text = read(p) or ""
        for k, ln in enumerate(text.splitlines(), 1):
            for m in re.finditer(r"po-tools\.py\s+([a-z][a-z-]*)(?!\w)", ln):
                if m.group(1) not in COMMANDS:
                    out.append("%s:%d nhắc lệnh không có: po-tools.py %s" % (r, k, m.group(1)))
            for m in re.finditer(r"`(engine/[^`\s]+)`", ln):
                t = m.group(1).split("#")[0].rstrip(".,:;)")
                if any(ch in t for ch in "<>*{}") or "..." in t:
                    continue
                if not (REPO / t).exists():
                    out.append("%s:%d đường dẫn không có: %s" % (r, k, t))
    readme = read(REPO / "README.md") or ""
    for st in load_stages().list:
        if "| %s %s |" % (st.code, st.name) not in readme:
            out.append("README.md mục 3.2 thiếu dòng của stage %s %s" % (st.code, st.name))
    return out


def release_problems():
    """VERSION khớp mục mới nhất của CHANGELOG và đầu MANIFEST; mỗi bản từ 2.1.0 có mục Nâng cấp và dòng Tương thích."""
    out = []
    ver = (read(REPO / "VERSION") or "").strip()
    cl = read(REPO / "CHANGELOG.md") or ""
    heads = re.findall(r"^## \[(\d+\.\d+\.\d+)\]", cl, re.M)
    if not heads:
        return ["CHANGELOG.md không có mục dạng '## [X.Y.Z]'"]
    if heads[0] != ver:
        out.append("VERSION ghi %s, mục mới nhất của CHANGELOG là %s" % (ver or "trống", heads[0]))
    dup = sorted(set(h for h in heads if heads.count(h) > 1))
    if dup:
        out.append("CHANGELOG có mục trùng: %s" % ", ".join(dup))
    mh = re.search(r"VERSION (\S+)", (read(MANIFEST) or "").split("\n", 1)[0])
    if mh and mh.group(1) != ver:
        out.append("MANIFEST.txt sinh với VERSION %s, VERSION hiện là %s: chạy manifest --write" % (mh.group(1), ver))
    parts = re.split(r"^## \[", cl, flags=re.M)[1:]
    for part in parts:
        v = part.split("]", 1)[0]
        if ver_tuple(v) is None or ver_tuple(v) < (2, 1, 0):
            continue
        if "### Nâng cấp" not in part:
            out.append("CHANGELOG %s thiếu mục ### Nâng cấp" % v)
        m = re.search(r"^Tương thích: (.+?)\.?\s*$", part, re.M)
        if not m or m.group(1) not in COMPAT:
            out.append("CHANGELOG %s thiếu dòng 'Tương thích: <%s>'" % (v, " | ".join(COMPAT)))
    return out


def selftest():
    fails, warns, passed = [], [], 0
    S = load_stages()
    files = sorted(STAGES_DIR.glob("*.md"))
    if not files:
        fails.append("engine/stages không có file stage nào")
    for f in files:
        st = parse_stage_file(f)
        hard = [p for p in st.problems if "Thư mục" not in p]
        if hard:
            fails.append("%s: %s" % (f.name, "; ".join(hard)))
        if not st.templates:
            fails.append("%s: không có dòng Template" % f.name)
        if not st.checklist:
            fails.append("%s: không có dòng Checklist" % f.name)
        for p in st.templates + st.checklist:
            t, ok = resolve_ref(p)
            if t and not ok:
                fails.append("%s: đường dẫn không có: %s" % (f.name, t))
        if not st.has_dir_row:
            warns.append("%s chưa có dòng Thư mục, đang suy từ Produces: %s" % (f.name, st.dir))
        if st.aws_diff is None:
            warns.append("%s chưa có dòng Lệch so với AWS" % f.name)
    if not S.reviewers:
        fails.append("profiles.md: không đọc được cột Reviewer của bảng profile")
    for prof, codes in sorted(S.reviewers.items()):
        for c in codes:
            stg = S.by_code.get(c)
            if stg is None:
                fails.append("profiles.md: profile %s bật reviewer ở %s nhưng không có file stage mã này" % (prof, c))
                continue
            if "ai-reviewer" not in stg.reviewer:
                fails.append("%s.md: profiles.md bật reviewer ở profile %s, nhưng dòng Reviewer ghi '%s'" % (stg.slug, prof, stg.reviewer))
                continue
            m = re.search(r"ai-reviewer\s+ở\s+([SML](?:\s*,\s*[SML])*)", stg.reviewer)
            if m and prof not in re.findall(r"[SML]", m.group(1)):
                fails.append("%s.md: Reviewer '%s' không gồm profile %s mà profiles.md bật" % (stg.slug, stg.reviewer, prof))
    # sơ đồ mẫu trong engine và tài liệu chung qua được lint; engine/tests có sơ đồ lỗi cố ý nên bỏ qua
    for p in sorted((REPO / "engine").rglob("*.md")) + [REPO / n for n in MANIFEST_FILES if n.endswith(".md")]:
        if not p.is_file() or p.relative_to(REPO).parts[:2] == ("engine", "tests"):
            continue
        ls = (read(p) or "").splitlines()
        for bl, block in mermaid_blocks(ls):
            for k, msg in lint_mermaid(block):
                fails.append("%s:%d sơ đồ: %s" % (rel(p, REPO), bl + 2 + k, msg))
    fx_dirs = sorted(p for p in FIXTURES.iterdir() if p.is_dir()) if FIXTURES.is_dir() else []
    if not fx_dirs:
        fails.append("Không có fixture nào trong %s" % rel(FIXTURES, REPO))
    if not (TEST_ROOT / "domain" / "domain.md").exists():
        fails.append("Thiếu %s: domain dùng chung cho mọi fixture" % rel(TEST_ROOT / "domain" / "domain.md", REPO))
    covered = set()
    for fx in fx_dirs:
        exp = fx / "expected.txt"
        if not exp.exists():
            fails.append("%s: thiếu expected.txt" % fx.name)
            continue
        perr = []
        cases = parse_expected(exp, perr)
        fails += perr
        if not cases:
            fails.append("%s: expected.txt không có ca nào" % fx.name)
            continue
        covered |= set(c["cmd"] for c in cases)
        # mỗi fixture chạy trên gốc dữ liệu tạm: domain dùng chung ở engine/tests/root, cộng _root/ của fixture,
        # fixture nằm ở intents/<tên>; lệnh ghi không bao giờ sửa fixture thật hay dữ liệu của repo
        tmp = Path(tempfile.mkdtemp(prefix="po-selftest-"))
        try:
            root = tmp / "root"
            shutil.copytree(str(TEST_ROOT), str(root))
            if (fx / "_root").is_dir():
                shutil.copytree(str(fx / "_root"), str(root), dirs_exist_ok=True)
            work = root / "intents" / fx.name
            shutil.copytree(str(fx), str(work), ignore=shutil.ignore_patterns("_root", "expected.txt"))
            env = dict(os.environ, PO_TOOLS_ROOT=str(root), PO_TOOLS_TODAY=TEST_TODAY)

            def sub(a):
                return a.replace("{root}", str(root)).replace("{intent}", str(work))
            for c in cases:
                inp = None
                if c["cmd"] == "@hook":
                    argv = [sys.executable, str(HOOK_SCRIPT)]
                    inp = sub(read(work / c["args"][0]) or "").encode("utf-8")
                else:
                    args = [sub(a) for a in c["args"]]
                    if c["cmd"] not in NO_INTENT and not any("{root}" in a or "{intent}" in a for a in c["args"]):
                        args = [str(work)] + args
                    argv = [sys.executable, str(SCRIPT), c["cmd"]] + args
                r = subprocess.run(argv, cwd=str(REPO), env=env, input=inp, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
                out = r.stdout.decode("utf-8", "replace")
                errs = []
                if c["exit"] is not None and r.returncode != c["exit"]:
                    errs.append("mã thoát %d, cần %d" % (r.returncode, c["exit"]))
                errs += ["thiếu chuỗi '%s'" % h for h in c["has"] if h not in out]
                errs += ["có chuỗi không được có '%s'" % h for h in c["not"] if h in out]
                errs += file_errors(fx, work, c["files"], root)
                if errs:
                    fails.append("%s [%s]: %s" % (fx.name, c["label"], "; ".join(errs)))
                else:
                    passed += 1
        finally:
            shutil.rmtree(str(tmp), ignore_errors=True)
    for cmd in COMMANDS:
        if cmd not in covered and cmd not in UNTESTED:
            fails.append("Lệnh %s chưa có ca nào trong engine/tests/fixtures. Thêm ca, hoặc ghi lý do vào UNTESTED" % cmd)
    fails += ["Ca dùng lệnh không có: %s" % x for x in sorted(covered) if x not in COMMANDS and x != "@hook"]
    fails += doc_sync_problems()
    fails += release_problems()
    print("# Selftest\n")
    print("Ca fixture đạt: %d" % passed)
    print("\n## Lỗi (%d)" % len(fails))
    for x in fails:
        print("- " + x)
    print("\n## Cảnh báo (%d)" % len(warns))
    for x in warns:
        print("- " + x)
    print("\nKết luận: %s." % ("Không đạt" if fails else "Đạt"))
    return 1 if fails else 0


# ================================================================ main
def main(argv):
    try:
        if hasattr(sys.stdout, "reconfigure") and (sys.stdout.encoding or "").lower().replace("-", "") != "utf8":
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    if len(argv) < 2 or argv[1] in ("-h", "--help", "help"):
        print(__doc__)
        return 0
    cmd, args = argv[1], argv[2:]
    try:
        if cmd == "trace" and args:
            pos, kv = parse_opts(args, flags=("--write",))
            return trace(pos[0], write_out=kv.get("--write", False))
        if cmd == "archive" and len(args) >= 3:
            pos, kv = parse_opts(args, opts=("--label",))
            return archive(pos[0], pos[1], pos[2], kv.get("--label"))
        if cmd == "status":
            return status(args[0] if args else INTENTS)
        if cmd == "next" and args:
            return next_cmd(args[0])
        if cmd == "check" and len(args) >= 2:
            pos, kv = parse_opts(args, flags=("--strict",))
            return check(pos[0], pos[1], strict=kv.get("--strict", False))
        if cmd == "approve" and len(args) >= 2:
            pos, kv = parse_opts(args, flags=("--dry-run",), opts=("--words", "--who", "--version", "--accept-warnings", "--accept-review-gap",
                                                                    "--accept-items", "--item-words"))
            if "--words" not in kv:
                print("Thiếu --words \"<lời duyệt nguyên văn của PO>\".")
                return 2
            return approve(pos[0], pos[1], kv["--words"], kv.get("--who"), kv.get("--version"), kv.get("--dry-run", False),
                           kv.get("--accept-warnings"), kv.get("--accept-review-gap"), kv.get("--accept-items"), kv.get("--item-words"))
        if cmd == "skip" and len(args) >= 2:
            pos, kv = parse_opts(args, opts=("--words", "--reason", "--who"))
            return skip_cmd(pos[0], pos[1], kv.get("--words"), kv.get("--reason"), kv.get("--who"))
        if cmd == "profile" and len(args) >= 2:
            pos, kv = parse_opts(args, opts=("--words", "--reason", "--who"))
            return profile_cmd(pos[0], pos[1], kv.get("--words"), kv.get("--reason"), kv.get("--who"))
        if cmd == "switch" and len(args) >= 3:
            pos, kv = parse_opts(args, opts=("--words", "--who"))
            return switch_cmd(pos[0], pos[1], pos[2] if len(pos) > 2 else "", kv.get("--words"), kv.get("--who"))
        if cmd == "cr" and len(args) >= 3:
            pos, kv = parse_opts(args, opts=("--words", "--reopen", "--who"))
            return cr_cmd(pos[0], pos[1], pos[2] if len(pos) > 2 else "", kv.get("--words"), kv.get("--reopen"), kv.get("--who"))
        if cmd == "reopen" and len(args) >= 2:
            pos, kv = parse_opts(args, opts=("--words", "--reason", "--who"))
            return reopen_cmd(pos[0], pos[1], kv.get("--words"), kv.get("--reason"), kv.get("--who"))
        if cmd == "review-start" and len(args) >= 2:
            return review_start(args[0], args[1])
        if cmd == "replay" and args:
            return replay(args[0])
        if cmd == "feature-id":
            pos, kv = parse_opts(args, flags=("--next", "--dry-run"), opts=("--assign",))
            return feature_id(pos[0] if pos else None, kv.get("--assign"), kv.get("--dry-run", False))
        if cmd == "stories" and args:
            pos, kv = parse_opts(args, flags=("--write",), opts=("--story",))
            if pos:
                return stories_cmd(pos[0], kv.get("--write", False), kv.get("--story"))
        if cmd == "jira-sync" and args:
            pos, kv = parse_opts(args, opts=("--remote", "--overwrite", "--record", "--words", "--who"))
            if pos:
                return jira_sync(pos[0], kv.get("--remote"), kv.get("--overwrite"), kv.get("--record"), kv.get("--words"), kv.get("--who"))
        if cmd == "dor" and args:
            pos, kv = parse_opts(args, opts=("--story",))
            if pos:
                return dor(pos[0], kv.get("--story"))
        if cmd == "index":
            return index("--write" in args)
        if cmd == "manifest":
            return manifest("--write" in args)
        if cmd == "engine-check":
            return engine_check("--strict" in args)
        if cmd == "doctor":
            return doctor()
        if cmd == "selftest":
            return selftest()
    except ValueError as e:
        print("Sai tham số: %s" % e)
        return 2
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
