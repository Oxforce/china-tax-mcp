"""Offline release audit. Run from any directory with Python 3.9 or newer."""

import hashlib
import html
import ipaddress
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import stat
import sys
import unicodedata
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parent.parent
CHECKS = {
    "layout": "文件白名单、禁用制品及软链接",
    "secret": "凭据、令牌及密钥",
    "ip": "IPv4 / IPv6 地址",
    "path": "本机绝对路径",
    "private": "内部指标、代号及评测分数",
    "protocol": "文档面与既有 Skill 协议名称",
    "brand": "品牌归属及 WorkBuddy 宣传范围",
    "public": "规模基线、定价、注册及合理使用政策",
    "skills": "12 枚 Skill、版本及完整文本依赖",
    "release": "官网发行清单与 ZIP 校验值",
    "images": "3 张核准图片的字节指纹",
    "prompts": "Mode A / B 官网原文",
    "links": "Markdown 相对链接、图片、锚点及路由引用",
}

# Fingerprints of the approved public text trees, including names and dependencies.
PACKS = {
    "china-tax-accounting-treatment": "1c2d47d627b9fb029c0dad1bc0c0e4b78d5654d195631d23274f7812baad2f27",
    "china-tax-cit-annual-filing": "a47c8655c96ddaea58e64c2bbf57924522f1b1e4a9914c204df2a4505e539e82",
    "china-tax-citation-auditor": "2a376e2202dd1ae43552f6eae846eac030077fd35bcabfcfd6c3b20337cac74c",
    "china-tax-crossborder-withholding": "d9341804aa2887e13ab9bdc207b1c3997865ccead3cd1177a6967cd56a66da13",
    "china-tax-equity-ma-advisor": "2bfc071de95d57a85000fb5ec252d5cabbe8fc4797c4bc63dbf4daf9e3ef23c6",
    "china-tax-exam-team": "7d4d603f047a60147b7bb18ddc0bfbdcf82f652ce01412d2eb53f7ab6af30028",
    "china-tax-expert-team": "3f8bb3beb2247daa19543fdad762ce49cef1eed9d17348a30cdf4197c4bc6c8b",
    "china-tax-iit-payroll": "5041c18bd98a2583cf9eea95b30c90ccf4bbb88344b83eb9950dbe8318947574",
    "china-tax-incentive-checker": "749d5c5417ceca50706b2435dcd90410bf1cb264df1eead5412b05f9e7f7cf19",
    "china-tax-invoice-deduction": "1d47fe50c1aff2191c242bc9b5ad72488fdb70780b8aac0d6d9944954ad72fc2",
    "china-tax-knowledge": "41cccde6f55b10b10387c1118cfa64b1a131ff8ce8db50a3ddc7fc724d48ad1a",
    "china-tax-validity-guard": "76b9d40ef397af6e17662c5e74cdea584f3b39aee7524d3928f6918ea537dc0a",
}
ASSETS = {
    "assets/ctk-logo-tile-128.png": "78bdf2400e494f7ced9d9f153a93f01b3bc10d9890c3ce7c91d509a7323d05a4",
    "assets/hero.jpg": "7f46f99668ee4d31a8600fd54d12e4f68d783d0c9813292afee08e12738a3af3",
    "assets/by-date.jpg": "990e887f5cfdf419e7372589ed0a6bc5efe9fed77e32a9861b50791625dff216",
    "assets/graph.jpg": "42525918c8db9d8f02e1dfa5665e58bcc40c0e0d46b8fa403a6f72943e843e25",
    "assets/social-preview.png": "8e776197a49ccc3a583c7c0eca6d4df4041bf47dd0c750c2689eb800962d8a5c",
    "assets/team-wecom.png": "8a5a9feb7cbc1e0335fbe859af30199931723a0ea061a8bedbfc92a1ce73ef84",
}
MANIFEST = "skills/skills-manifest.json"
SUMS = "skills/SHA256SUMS"
DISTRIBUTION = {
    MANIFEST: "df03d5db40d6bee4508b2338a50ba6860f34ee187c8cb4ee44e5f997561f37b6",
    SUMS: "fb80a4216dbdc28331e93c39c68ddeeab4682b349e4ebf8669afe8a2e68eb167",
}
PROMPT_FILE = "examples/ai-auto-install-prompts.md"
PROMPT_HASHES = [
    "8a553f786a0214ee720bdddf6814d5cae19bd2e32b2d0f39e00ec7725637dd58",
    "a0958bd709a98a9279b56f9682eb18d30ab8bd6b2abe981c35d52179db86fd23",
]
CORE = set("""
README.md README_EN.md CHANGELOG.md SECURITY.md LICENSE .gitignore server.json glama.json
.github/ISSUE_TEMPLATE/bug_report.md .github/ISSUE_TEMPLATE/policy_request.md
docs/pricing-and-access.md docs/weekly-updates.md docs/faq.md
examples/claude-code.md examples/cursor.json examples/codex.toml examples/workbuddy.md
examples/generic-streamable-http.json examples/sample-prompts.md scripts/audit_public_repo.py
""".split()) | {PROMPT_FILE, *DISTRIBUTION, *ASSETS}
TEAM_PACKS = {"china-tax-expert-team", "china-tax-exam-team"}
DIRS = {str(p) for f in CORE for p in PurePosixPath(f).parents}
for pack in PACKS:
    DIRS.update({f"skills/{pack}", f"skills/{pack}/references"})
for pack in TEAM_PACKS:
    DIRS.update(f"skills/{pack}/references/{d}" for d in ("experts", "shared", "router"))

# Positive list from public source material, including law numbers, ZIP sizes and
# public counters. This avoids shipping an enumerable digest list of private metrics.
PUBLIC_NUMBERS = {
    "100", "128", "160", "180", "200", "256", "299", "300", "380", "399",
    "400", "403", "500", "640", "800", "826", "999", "1214", "1500", "1600", "1741",
    "1980", "2000", "2009", "2011", "2014", "2016", "2018", "2021", "2023", "2024", "2025",
    "2026", "2027", "2029", "8000", "8500", "12366", "14646", "14673", "14791", "14795",
    "14842", "14854", "14893", "14914", "14949", "15835", "20000", "27154", "28237", "44908",
    "46213", "100000", "126596", "200806", "202308", "202309", "202612", "240000", "260000", "475569",
    "1283386", "3899759", "3905381", "4007061", "4007096", "5237365",
}
# Exact protocol names are permitted in the fingerprinted Skill text only.
TOOL_HASHES = {
    "c8175cf2bba68640209270f18e0725eab5f2356334912d3225874c698fc816e2",
    "dcba3e0f4fca408a7bbd94661b21d1761dd6d0e36c4eaed35cea9b40b1f0c19c",
    "9502dbc8dcac46594d3a26fc074b9cbb4b784f722a404c18f5faa046f0faf442",
    "b9923ce48b49db833f950200a3d299ee106ea6c46dd62d13d60b968303cf8c80",
    "3964f1413d8312843aff6595226bd6a89d5fd6194a21ec15a82f216945e0890a",
    "13d3a41c2cb2f8d547aafa52701d6cc4de0fb3f937b15d2080008978bd1ce62f",
    "1bf770a80ef4278ec5f7da2bfa6f69ed782eac9ed8c63f3be5218a25b408162e",
    "ce10300c80cc8800adbac63d43d02c97aa725697b4e28528d58806361b3fc590",
    "799a715a16e9fb7648bc6d845f254ab9b387e18fd253c60122a6356ccd96ba56",
    "568481c7ef1a766aa312f1d44c43d87e4ccbfafc95c35d15e7caedd4aa1d87c4",
}

KEY_MATERIAL = re.compile(
    r"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----"
    r"|\b(?:sk-(?:proj-|ant-)?[a-zA-Z0-9_-]{14,}|gh[pousr]_[a-zA-Z0-9]{16,}"
    r"|github_pat_[a-zA-Z0-9_]{16,}|(?:AKIA|ASIA)[A-Z0-9]{16}|AIza[a-zA-Z0-9_-]{30,}"
    r"|xox[baprs]-[a-zA-Z0-9-]{12,}|eyJ[a-zA-Z0-9_-]{8,}\.[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+"
    r"|(?:ctk|cxy(?:[_-]mcp)?|ctmcp|mcp|sk)[_-](?:(?:live|prod|test|key|sk)[_-])?[a-zA-Z0-9]{18,})"
    r"|\b(?:https?|postgres(?:ql)?|mysql)://[^/\s:@]+:[^/\s@]+@"
    r"|(?i:authorization)[\x22']?\s*:\s*[\x22']?(?i:basic)\s+[a-zA-Z0-9+/=]{8,}"
    r"|[?&](?:signature|sig|key)=[a-zA-Z0-9._~+/=-]{8,}"
)
ASSIGNMENT = re.compile(
    r"""(?ix)(?<![a-z0-9])(?:api[_-]?key|(?:access[_-]?|refresh[_-]?|auth[_-]?|bearer[_-]?)?token|
        (?:client[_-]?|api[_-]?)?secret(?:[_-]?key)?|password|passwd|otp)
        ["']?\s*[:=]\s*["']?([a-z0-9/_.+=~$%{}:<>\-]+)"""
)
SMS_CODE = re.compile(r"""验证码["']?\s*[:=]\s*["']?\d{4,10}(?!\d)""")
BEARER = re.compile(r"""(?i)\bbearer[ \t]+(?!authentication\b|credential\b|token\b)([a-z0-9._~+/=-]{6,})""")
V4 = re.compile(r"(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?!\d|\.\d)", re.ASCII)
V6 = re.compile(r"(?<![a-z0-9_:])(?:[a-f0-9]*:){2,}[a-f0-9:]*(?![a-z0-9_:])", re.I | re.ASCII)
LOCAL = re.compile(
    r"(?i)(?:file:/{2}|(?<![a-z0-9_/])/(?:users|volumes|home|private|tmp|var|etc|opt|mnt|root|srv|usr|applications|library|system)/"
    r"|(?<![a-z0-9])[a-z]:[\\/]|\\\\[a-z0-9_.-]+\\[a-z0-9_$.-]+)"
)
BACKEND = re.compile(
    r"(?im)^\s*(?:from\s+(?:django|psycopg)\b|DATABASES\s*=\s*\{|DJANGO_SETTINGS_MODULE\s*=|"
    r"FROM\s+(?:python|postgres|nginx)[ :]|(?:docker(?:-compose| compose)|gunicorn)\s+[a-z]|"
    r"CREATE\s+(?:ROLE|TABLE|DATABASE)\s+\w+)"
)
NUMBERS = re.compile(r"(?<![a-zA-Z0-9])\d+(?:[, \u202f]\d{3}(?!\d))*(?:\.\d+)?(?![a-zA-Z0-9])")
WORDS = re.compile(r"[a-z][a-z0-9_]*(?:-[a-z0-9_]+)*", re.I | re.ASCII)
BENCHMARK = re.compile(r"(?:盲[测评]|blind[- ]?(?:test|eval|benchmark))[^\n。]{0,40}(?:\d|得分|评分|分数|准确率|score)", re.I)
POLICY_URL = "https://chinataxmcp.caixiaoyun.com.cn/fair-use-2026-12-23-01.html"
OPERATOR = "深圳市财芯科技有限公司"
AUTHOR_HEADINGS = {"README.md": "发起人与作者背景（Maintainer / Author）", "README_EN.md": "Maintainer / Author"}


def digest(value):
    if isinstance(value, str):
        value = value.encode("utf-8")
    return hashlib.sha256(value).hexdigest()


def skill_slug(rel):
    bits = rel.split("/")
    if len(bits) < 3 or bits[0] != "skills" or bits[1] not in PACKS:
        return None
    if bits[2:] == ["SKILL.md"]:
        return bits[1]
    if bits[2] == "references" and posixpath.dirname(rel) in DIRS:
        if rel.endswith(".md") or bits[3:] == ["router", "intent-routing.yaml"]:
            return bits[1]
    return None


def violations(text, protocol_allowed):
    """Return categories only. Never echo a matching value or a whole line."""
    value = unicodedata.normalize("NFKC", html.unescape(unquote(text)))
    found = set()
    if KEY_MATERIAL.search(value) or BEARER.search(value) or SMS_CODE.search(value):
        found.add("secret")
    for m in ASSIGNMENT.finditer(value):
        candidate = m[1]
        if not re.fullmatch(r"\$(?:[A-Z_][A-Z0-9_]*|\{(?:env:)?[A-Z_][A-Z0-9_]*\})", candidate):
            found.add("secret")
    for m in (*V4.finditer(value), *V6.finditer(value)):
        try:
            ipaddress.ip_address(m[0].split("%")[0])
        except ValueError:
            continue
        found.add("ip")
    if LOCAL.search(value):
        found.add("path")
    if BACKEND.search(value):
        found.add("layout")
    for match in NUMBERS.finditer(value):
        number = re.sub(r"[,\s]", "", match[0])
        integer, _, fraction = number.partition(".")
        integer = integer.lstrip("0") or "0"
        fraction = fraction.rstrip("0")
        canonical = integer + "." + fraction if fraction else integer
        if (len(integer) >= 3 or len(fraction) >= 3) and canonical not in PUBLIC_NUMBERS:
            found.add("private")
    if re.search(r"(?i)(?<![a-z0-9])(?:tier_[a-z0-9]+|t\d+_[a-z]+|rl-\d+)", value) or BENCHMARK.search(value):
        found.add("private")
    words = {w.casefold() for w in WORDS.findall(value)}
    # Include tool names wrapped in client-specific namespaces.
    for word in words:
        variants = {word, *word.split("__"), *word.split("-")}
        for token in variants:
            if not protocol_allowed and digest(token) in TOOL_HASHES:
                found.add("protocol")
    if any(term in value for term in ("放开" + "用", "护" + "栏")):
        found.add("public")
    if re.search("(?<!财)" + "财小云"[1:], value):
        found.add("brand")
    return found


def invalid_brand_claim(rel, text):
    section = ""
    for line in text.splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
        if any(name in line.casefold() for name in ("中兴" + "新云", "ztc" + "cloud")):
            if rel == "README.md" and section == "所属与运营" and ("中兴" + "新云旗下") in line and "深圳市财芯科技有限公司（财小云" in line:
                continue
            if section != AUTHOR_HEADINGS.get(rel) or "Haning" not in line:
                return True
            if not re.search(r"从业|职业|professional (?:background|experience)", line, re.I):
                return True
            if re.search(r"旗下|出品|官方产品|运营|维护|背书|product of|operated by|maintained by|official product", line, re.I):
                return True
    marketplace = "work" + "buddy"
    pending = r"审[核]中|待[上]架|待[审]核|审核阶段|under review|pending (?:review|listing)"
    listed = r"(?:上[架]|上[线]|入[驻]|发布至|listed|available (?:on|in)|in the .{0,20}catalog)"
    scope = []
    for para in re.split(r"\n\s*\n", text):
        if re.search(r"(?:\bskills?\b|专家(?:团|包))\s*(?:已(?:经)?\s*)?(?:成功)?上[架]", para, re.I):
            return True
        heading = re.match(r"^(#{1,6}) (.+)", para)
        if heading:
            level = len(heading[1])
            scope = [item for item in scope if item[0] < level]
            scope.append((level, heading[2].casefold()))
        if marketplace not in para.casefold() and not any(marketplace in h for _, h in scope):
            continue
        if re.search(pending, para, re.I):
            return True
        if re.search(r"skill|专家团|专家包|expert team", para, re.I) and re.search(listed, para, re.I):
            return True
    return False


class HTMLLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        key = {"a": "href", "img": "src", "source": "src"}.get(tag)
        if key and values.get(key):
            self.urls.append(values[key])
        self.ids.update(values[k] for k in ("id", "name") if values.get(k))


def destination(text):
    text = text.lstrip()
    if text.startswith("<"):
        return text[1:].partition(">")[0]
    items = []
    depth = 0
    escaped = False
    for char in text:
        if escaped:
            escaped = False
        elif char == "\\":
            escaped = True
            continue
        elif char.isspace() or (char == ")" and not depth):
            break
        elif char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
        items.append(char)
    return "".join(items)


def markdown_links(text):
    # Omit code examples. Both reference definitions and inline images are targets.
    body = re.sub(r"(?ms)^ {0,3}(`{3,}|~{3,})[^\n]*\n.*?^ {0,3}\1[ \t]*$", "", text)
    body = re.sub(r"(`+)([^\n]*?)\1", lambda m: " " * len(m[0]), body)
    parser = HTMLLinks()
    parser.feed(body)
    urls = parser.urls
    urls.extend(destination(body[m.end():]) for m in re.finditer(r"(?<!\\)\]\(", body))
    urls.extend(destination(m[1]) for m in re.finditer(r"(?m)^ {0,3}\[[^\]]+\]:[ \t]*(.+)$", body))
    anchors = parser.ids
    for title in re.findall(r"(?m)^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$", body):
        title = re.sub(r"<[^>]+>", "", title)
        slug = "".join(c for c in title.lower() if c.isalnum() or c in " -_").replace(" ", "-")
        unique = slug
        index = 0
        while unique in anchors:
            index += 1
            unique = f"{slug}-{index}"
        anchors.add(unique)
    return urls, anchors


class Audit:
    def __init__(self):
        self.issues = {key: [] for key in CHECKS}
        self.files = {}
        self.texts = {}
        self.intact = set()
        self.local_links = 0

    def issue(self, code, rel):
        # Unknown names may themselves contain sensitive material.
        location = rel if rel in CORE else "非清单条目"
        pack = skill_slug(rel) or (rel if rel in PACKS else None)
        if pack:
            location = f"skills/{pack}"
        if location not in self.issues[code]:
            self.issues[code].append(location)

    def read(self, directory, prefix=""):
        for file in sorted(directory.iterdir()):
            rel = prefix + file.name
            mode = file.lstat().st_mode
            if stat.S_ISLNK(mode):
                self.issue("layout", rel)
                continue
            if rel == ".git" and stat.S_ISDIR(mode):
                continue  # VCS metadata in a subsequent clone, outside the public tree.
            for code in violations(rel, False):
                self.issue(code, rel)
            if stat.S_ISDIR(mode):
                if rel not in DIRS:
                    self.issue("layout", rel)
                self.read(file, rel + "/")
                continue
            if not stat.S_ISREG(mode):
                self.issue("layout", rel)
                continue
            if rel not in CORE and not skill_slug(rel):
                self.issue("layout", rel)
            data = file.read_bytes()
            self.files[rel] = digest(data)
            if rel in ASSETS:
                if self.files[rel] != ASSETS[rel]:
                    self.issue("images", rel)
                continue
            try:
                self.texts[rel] = data.decode("utf-8")
            except UnicodeError:
                self.issue("layout", rel)
            if b"\0" in data:
                self.issue("layout", rel)

    def check_packages(self):
        for pack, expected in PACKS.items():
            prefix = f"skills/{pack}/"
            files = sorted(f for f in self.files if f.startswith(prefix))
            listing = "".join(f[len(prefix):] + "\t" + self.files[f] + "\n" for f in files)
            if digest(listing) == expected and prefix + "SKILL.md" in self.texts:
                self.intact.add(pack)
            else:
                self.issue("skills", pack)
        if any(self.files.get(p) != h for p, h in DISTRIBUTION.items()):
            self.issue("release", MANIFEST)
        try:
            manifest = json.loads(self.texts[MANIFEST])
            entries = manifest["packs"]
            if len(entries) != manifest["pack_count"] or {p["slug"] for p in entries} != set(PACKS):
                raise ValueError
            expected = {}
            for p in entries:
                slug = p["slug"]
                filename = slug + ".zip"
                if p["filename"] != filename or p["download_url"] != manifest["download_base_url"] + filename:
                    raise ValueError
                expected[filename] = p["sha256"]
                definition = self.texts.get(f"skills/{slug}/SKILL.md", "")
                if not {f'name: {slug}', f'version: "{p["version"]}"'}.issubset(definition.splitlines()[:6]):
                    self.issue("skills", slug)
            lines = self.texts[SUMS].splitlines()
            sums = {name: h for h, name in (line.split() for line in lines)}
            if len(lines) != len(PACKS) or sums != expected:
                raise ValueError
        except (KeyError, TypeError, ValueError, AttributeError):
            self.issue("release", SUMS)

    def check_copy(self):
        all_text = self.texts
        for rel, value in all_text.items():
            for code in violations(value, skill_slug(rel) in self.intact or rel == MANIFEST):
                self.issue(code, rel)
            if invalid_brand_claim(rel, value):
                self.issue("brand", rel)
        for rel in ("README.md", "README_EN.md"):
            if OPERATOR not in all_text.get(rel, ""):
                self.issue("brand", rel)
        for rel in ("README.md", "docs/pricing-and-access.md"):
            doc = all_text.get(rel, "")
            if not all(x in doc for x in ("14 天", "100 次/日", "500 次/日", "30 次/日", "2,000 次/日", "不自动", POLICY_URL)):
                self.issue("public", rel)
            for row in doc.splitlines():
                for plan, quota in (("新用户体验", "100 次/日"), ("One 会员", "500 次/日"), ("知识库终身版", "500 次/日")):
                    if row.startswith("|") and plan in row and quota not in row:
                        self.issue("public", rel)
        english = all_text.get("README_EN.md", "")
        if not all(x in english for x in ("+86", "SMS", "14-day", "100 calls/day", "500 calls/day", "30 calls/day", "zero auto-renewal", POLICY_URL)):
            self.issue("public", "README_EN.md")
        for rel in ("README.md", "docs/weekly-updates.md"):
            baseline = all_text.get(rel, "")
            if not all(x in baseline for x in ("2 万余份", "26 万余条", "8,000 余万字", "法规关联关系 2 万余条",
                                                "1,600 余份", "24 个核心主题领域", "数据更新至 2026 年 12 月 28 日")):
                self.issue("public", rel)
        blocks = re.findall(r"(?ms)^```text\n(.*?)\n```$", all_text.get(PROMPT_FILE, ""))
        if [digest(b) for b in blocks] != PROMPT_HASHES:
            self.issue("prompts", PROMPT_FILE)

    def check_links(self):
        docs = {rel: markdown_links(t) for rel, t in self.texts.items() if rel.lower().endswith(".md")}
        for rel, (urls, _) in docs.items():
            for url in urls:
                try:
                    parts = urlsplit(html.unescape(url))
                except ValueError:
                    self.issue("links", rel)
                    continue
                if parts.scheme or parts.netloc:
                    if parts.scheme.lower() in ("file", "javascript", "data"):
                        self.issue("links", rel)
                    continue
                path = unquote(parts.path)
                target = posixpath.normpath(posixpath.join(posixpath.dirname(rel), path)) if path else rel
                self.local_links += 1
                if target not in self.files and target not in DIRS:
                    self.issue("links", rel)
                if parts.fragment and target in docs and unquote(parts.fragment) not in docs[target][1]:
                    self.issue("links", rel)
        for pack in TEAM_PACKS:
            route = f"skills/{pack}/references/router/intent-routing.yaml"
            try:
                data = json.loads(self.texts[route])
                for r in data["routes"]:
                    for ref in (r["primary_expert"], *r["secondary_experts"], r["mandatory_audit_gate"]):
                        self.local_links += 1
                        if f"skills/{pack}/{ref}" not in self.files:
                            self.issue("links", route)
            except (KeyError, ValueError, TypeError):
                self.issue("links", route)

    def run(self, root):
        self.read(root)
        for rel in sorted(CORE - self.files.keys()):
            self.issue("layout", rel)
        self.check_packages()
        self.check_copy()
        self.check_links()
        print(f"扫描 {len(self.files)} 个文件，其中 {len(self.texts)} 个文本、{len(ASSETS.keys() & self.files.keys())} 张图片")
        print(f"完整 Skill {len(self.intact)}/{len(PACKS)}，已检查 {self.local_links} 个本地引用")
        for code, label in CHECKS.items():
            failed = self.issues[code]
            print(("FAIL" if failed else "PASS") + "  " + label)
            if failed:
                print("      " + "、".join(failed))
        failures = sum(bool(v) for v in self.issues.values())
        print(f"检查 {len(CHECKS)} 项，通过 {len(CHECKS) - failures} 项，失败 {failures} 项")
        return 1 if failures else 0


if __name__ == "__main__":
    try:
        sys.exit(Audit().run(ROOT))
    except OSError:
        sys.exit("FAIL  文件树无法完整读取")
