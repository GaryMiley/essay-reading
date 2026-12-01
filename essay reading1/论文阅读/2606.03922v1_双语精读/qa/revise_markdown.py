import json
import re
from pathlib import Path

from PIL import Image

root = Path.cwd()
qa = root / "qa"
source = root / "source_map.json"
snapshot = qa / "source_map_before_markdown_revision.json"
if not snapshot.exists():
    snapshot.write_bytes(source.read_bytes())
document = json.loads(snapshot.read_text(encoding="utf-8"))
blocks = {block["id"]: block for block in document["blocks"]}
raw = json.loads((root / "raw_blocks.json").read_text(encoding="utf-8"))
tex = (qa / "arxiv_main.tex").read_text(encoding="utf-8")
tex = re.sub(r"(?<!\\)%[^\n]*", "", tex)
figures_tex = re.findall(r"\\begin\{figure\*?\}.*?\\end\{figure\*?\}", tex, re.S)
body = re.sub(r"\\begin\{figure\*?\}.*?\\end\{figure\*?\}", "", tex, flags=re.S)
body = body[body.index(r"\begin{abstract}"):body.index(r"\bibliography")]
body = re.sub(r"\\(?:begin\{abstract\}|end\{abstract\}|maketitle|appendix|label\{[^}]+\})", "", body)
body = re.sub(r"^\\(?:sub)?section.*$", "\n", body, flags=re.M)
paragraphs = [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]
assert len(paragraphs) == 36
paragraphs[23:25] = ["\n" + "\n".join(paragraphs[23:25])]
order = """
S005 S006 S007 S008 S010 S011 S012 S014 S015 S017 S018 S019 S020 S021 S022
S024 S025 S026 S027 S030 S031 S032 S033 S034 S036 S037 S038 S039 S040 S041 S042
S043 S044 S045 S046
""".split()
assert len(paragraphs) == len(order) == 35

for target, merged in [("S008", "S009"), ("S027", "S028")]:
    a, b = blocks[target], blocks.pop(merged)
    a["original"] += " " + b["original"]
    a["translation"] += b["translation"]
    a["aliases"] = [merged]
    a["raw_block_indices"] = sorted(set(a["raw_block_indices"] + b["raw_block_indices"]))
    a["source_regions"] = [dict(page=raw[i]["page"], bbox=raw[i]["bbox"]) for i in a["raw_block_indices"]]

def location(block, indices):
    block["raw_block_indices"] = indices
    block["source_regions"] = [dict(page=raw[i]["page"], bbox=raw[i]["bbox"]) for i in indices]
    pages = sorted({raw[i]["page"] for i in indices})
    block["pages"] = pages
    block["page"] = pages[0]
    block["source_page_label"] = str(pages[0]) if len(pages) == 1 else f"{pages[0]}–{pages[-1]}"

for key, indices in {
    "S017": [31], "S021": [41, 45], "S022": [45, 46],
    "S037": [75], "S039": [76], "S040": [79, 80, 81], "S041": [81],
    "S042": [81, 83], "S044": [87], "S045": [87, 88, 89, 92],
    "S046": [92, 94, 95],
}.items():
    location(blocks[key], indices)
for key in ("S008", "S027"):
    location(blocks[key], blocks[key]["raw_block_indices"])

# PDF reference numbering follows the typeset bibliography. In particular,
# the PDF, not an independently compiled arXiv HTML view, controls its numbering.
references = {}
current_ref = None
for i in (96, 97, 99, 100, 102, 103):
    for line in raw[i]["text"].splitlines():
        match = re.match(r"^\[(\d+)\]", line.strip())
        if match:
            current_ref = int(match[1])
        if current_ref is not None:
            references.setdefault(current_ref, set()).add(i)
assert set(references) == set(range(1, 62))
for number, indices in references.items():
    b = blocks[f"R{number:03}"]
    location(b, sorted(indices))
    b["translation"] = b["translation"].removesuffix("作者、刊物、卷页、年份与标识符按左侧原文保留。")

citation_pattern = re.compile(r"\[(?:\d+(?:\s*[–,\-]\s*\d+)*)\]")
refs = {f"fig:fig{i}": str(i) for i in range(1, 5)}
refs.update({
    "fig:figx": "5", "fig:fig5": "6", "appendix:rydberg_state": "A",
    "appendix:1S0": "B", "appendix:3P0": "C", "appendix:deterministic_loading": "D",
})

def argument(text, start):
    assert text[start] == "{", text[start:start+50]
    depth = 1
    end = start + 1
    while depth:
        if text[end] == "{" and text[end-1] != "\\":
            depth += 1
        elif text[end] == "}" and text[end-1] != "\\":
            depth -= 1
        end += 1
    return text[start+1:end-1], end

def replace_macro(text, name, arity, render):
    pattern = re.compile(r"\\" + name + r"(?![A-Za-z])")
    chunks = []
    start = 0
    while match := pattern.search(text, start):
        chunks.append(text[start:match.start()])
        end = match.end()
        args = []
        for _ in range(arity):
            while text[end].isspace():
                end += 1
            arg, end = argument(text, end)
            args.append(arg)
        chunks.append(render(*args, prefix=text[:match.start()]))
        start = end
    chunks.append(text[start:])
    return "".join(chunks)

def normalize(tex_paragraph, block, equation=None):
    citations = iter(citation_pattern.findall(block["original"]))
    value = re.sub(r"\\cite\{[^}]+\}", lambda _: next(citations), tex_paragraph)
    assert next(citations, None) is None, block["id"]
    value = re.sub(r"\\ref\{([^}]+)\}", lambda m: refs[m[1]], value)
    value = re.sub(r"\\label\{[^}]+\}", "", value)
    value = value.replace(r"\(", "$").replace(r"\)", "$").replace(r"4$\times$25",r"$4\times25$")
    value = re.sub(r"(\$|\\left\||\{)\^(?=\d|\{)", r"\1{}^", value)
    if equation:
        def display(m):
            formula = " ".join(m[1].split())
            return f"\n\n$$\n{formula}\\tag{{{equation}}}\n$$\n\n"
        value, count = re.subn(r"\\begin\{equation\}(.*?)\\end\{equation\}", display, value, flags=re.S)
        assert count == 1, block["id"]
    value = replace_macro(value, "ket", 1, lambda arg, prefix: r"\left|" + arg + r"\right\rangle")
    def si(number, unit, prefix):
        unit = {
            r"\mu s": r"\mu\mathrm{s}", r"\mu K": r"\mu\mathrm{K}",
            r"\mu m": r"\mu\mathrm{m}", r"s^{-1}": r"\mathrm{s}^{-1}",
        }.get(unit, unit)
        if unit == r"\percent":
            result = number + r"\%"
        else:
            if not unit.startswith("\\"):
                unit = rf"\mathrm{{{unit}}}"
            result = number + r"\," + unit
        return result if prefix.count("$") % 2 else "$" + result + "$"
    value = replace_macro(value, "SI", 2, si)
    value = re.sub(r"\\(?:emph|textit)\{([^}]+)\}", r"*\1*", value)
    value = value.replace(r"\%", "%") if "$" not in value else value
    value = re.sub(r"(?<!\\)~", " ", value).replace("---", "—")
    value = re.sub(r"(?<=\w)--(?=\w)", "–", value)
    parts = re.split(r"(\$\$\n.*?\n\$\$)", value, flags=re.S)
    for j in range(0, len(parts), 2):
        parts[j] = " ".join(parts[j].split())
        chunks = parts[j].split("$")
        for k in range(0, len(chunks), 2):
            chunks[k] = chunks[k].replace(r"\%", "%")
        parts[j] = "$".join(chunks)
    return "\n\n".join(x for x in parts if x).strip()

equations = {"S034": "A1", "S045": "D1"}
for p, key in zip(paragraphs, order):
    block = blocks[key]
    block["original"] = normalize(p, block, equations.get(key))
    block["original_basis"] = "Same-version arXiv TeX cross-checked with supplied PDF"
assert len(figures_tex) == 6
for figure, figure_tex in zip(document["figures"], figures_tex):
    block = blocks[figure["caption_id"]]
    caption, _ = argument(figure_tex, figure_tex.index(r"\caption{") + len(r"\caption"))
    n = int(figure["id"][1:])
    block["original"] = f"FIG. {n}. " + normalize(caption, block)
    block["original_basis"] = "Same-version arXiv TeX cross-checked with supplied PDF"

# Re-typeset the Chinese equivalents without altering the prose or numerical values.
lex = {
    "¹⁷¹Yb": r"{}^{171}\mathrm{Yb}", "Yb⁺": r"\mathrm{Yb}^{+}",
    "¹S₀": r"{}^1S_0", "¹P₁": r"{}^1P_1", "³P₀": r"{}^3P_0",
    "³P₁": r"{}^3P_1", "³P₂": r"{}^3P_2", "³D₁": r"{}^3D_1",
    "³D₂": r"{}^3D_2", "6s6p ¹P₁": r"6s6p\,{}^1P_1",
    "6s6p ³P₁": r"6s6p\,{}^3P_1", "6s6p ³P₂": r"6s6p\,{}^3P_2",
    "5d6s ³D₁": r"5d6s\,{}^3D_1", "6s6d ³D₂": r"6s6d\,{}^3D_2",
    "6pνd": r"6p\nu d", "N̄": r"\overline{N}", "mF": "m_F",
    "Pth": r"P_{\mathrm{th}}", "P*(1)": "P^*(1)", "m*": "m^*",
    "P(1)S": "P(1)_S", "P(>1)S": "P(>1)_S",
    "ΓN": r"\Gamma_N", "Γ₂": r"\Gamma_2", "Γ₃": r"\Gamma_3",
    "Γ₄": r"\Gamma_4", "σz": r"\sigma_z", "Δe": r"\Delta_e",
    "Δr": r"\Delta_r", "Δ₁": r"\Delta_1", "Δm": r"\Delta_m",
    "Ω₃₉₉": r"\Omega_{399}", "Ω₃₉₅": r"\Omega_{395}",
    "P₃₆₉": "P_{369}", "w₀": "w_0", "k₁": "k_1", "k₂": "k_2",
    "L₁": "L_1", "L₂": "L_2", "τ₁/ₑ": r"\tau_{1/e}",
    "τ₂b^(N)": r"\tau_{2b}^{(N)}", "T₂ᴿᵃᵇⁱ": r"T_2^{\mathrm{Rabi}}",
    "ωrad": r"\omega_{\mathrm{rad}}", "ωax": r"\omega_{\mathrm{ax}}",
    "γ₁→₀": r"\gamma_{1\to0}", "γ₂→₀": r"\gamma_{2\to0}",
    "γ₂→₁": r"\gamma_{2\to1}", "σ⁺": r"\sigma^+", "σ⁻": r"\sigma^-",
    "θ": r"\theta", "π": r"\pi", "ν": r"\nu", "Ω": r"\Omega",
    "Γ": r"\Gamma", "Δ": r"\Delta", "→": r"\to ", "×": r"\times ",
    "−": "-", "≈": r"\approx ", "≥": r"\ge ", "…": r"\dots ",
    "²": "^2", "′": r"^\prime", "Φₖ": r"\Phi_k",
}
atom = re.compile("|".join(re.escape(x) for x in sorted(lex, key=len, reverse=True)))
def mathematical(value):
    return atom.sub(lambda m: lex[m[0]], value)

# Full expressions have precedence over isolated symbols.
special = {
    "|W⟩ = (1/√N)∑ᵢ₌₁ᴺ |g₁⋯rᵢ⋯gₙ⟩": r"\left|W\right\rangle=\frac{1}{\sqrt{N}}\sum_{i=1}^{N}\left|g_1\cdots r_i\cdots g_N\right\rangle",
    "P(|W⟩) = [1−cos(2π√N)]/2": r"P(\left|W\right\rangle)=\frac12\bigl(1-\cos(2\pi\sqrt N)\bigr)",
    "√N Ω": r"\sqrt N\,\Omega", "√(N+1) Ω": r"\sqrt{N+1}\,\Omega",
    "√(NΩ²+Δ²)": r"\sqrt{N\Omega^2+\Delta^2}",
    "Ω′=√(Ω²+Δ²)": r"\Omega^\prime=\sqrt{\Omega^2+\Delta^2}",
    "T=2π/√(Ω²+Δ²)": r"T=2\pi/\sqrt{\Omega^2+\Delta^2}",
    "√ΓN σz": r"\sqrt{\Gamma_N}\sigma_z", "√N": r"\sqrt N",
    "e^(−N̄)": r"e^{-\overline N}",
    "Q=σN²/N̄−1": r"Q=\frac{\sigma_{\overline N}^2}{\overline N}-1",
    "cₖ(R,θ)=⟨Φₖ(R,θ)|rr⟩": r"c_k(R,\theta)=\langle\Phi_k(R,\theta)\mid rr\rangle",
    "Δₖ(R,θ)": r"\Delta_k(R,\theta)",
    "S={Δ₁,…,Δm}": r"S=\{\Delta_1,\ldots,\Delta_m\}",
    "10⁻²": "10^{-2}", "10⁻³": "10^{-3}", "10³": "10^3",
    "s⁻¹": r"\mathrm{s}^{-1}",
    "Pth=10⁻²": r"P_{\mathrm{th}}=10^{-2}",
    "Pth=10⁻³": r"P_{\mathrm{th}}=10^{-3}",
    "k₂=10³": r"k_2=10^3",
    "−P(1)S": r"-P(1)_S",
    "(ωrad,ωax)=2π×(89 kHz,15 kHz)": r"(\omega_\mathrm{rad},\omega_\mathrm{ax})=2\pi\times(89\,\mathrm{kHz},15\,\mathrm{kHz})",
    "(ωrad,ωax)=2π×(65 kHz,11 kHz)": r"(\omega_\mathrm{rad},\omega_\mathrm{ax})=2\pi\times(65\,\mathrm{kHz},11\,\mathrm{kHz})",
}
literals = """
T = 2π/Ω|N=4,9,…|N = 4, 9, …|Δ/Ω=0.75|Pth=0.1%|Pth=1%|Pth=10⁻²|
P(>1)<Pth|P(>1)<0.1%|P(>1)S|P(1)S|P(>1)|P(0)|P(1)|P(N)|P*(1)|
N=2→0|N→N−2|N→N−1|2→0|N≥2|N=1|N=0|N>1|N=2|N=6|
N̄=1.35|N̄=1.9|N̄=1.4|N̄=2.3|N̄=2.0|N̄=1.5|N̄=6|N̄=10|N̄≈60|N̄≈2|
Ω/2π|Δ/2π|Γ/2π|Γ₂/2π|Γ₃/2π|Ω₃₉₉/2π|Ω₃₉₅/2π|V/2π|ΔeΔr<0|Δ=0|Δ=Ω|
(ωrad,ωax)|2π×|4×25|2×|2π|1/e|m=11|m=24|m=26|m=39|m=0|
L₁=0.008%|L₂=0.005%|L₁=0.1%|L₂=0.05%|k₁=0.001|k₂=10³|V=275|V<7|
τ₁/ₑ|τ₂b^(N)|T₂ᴿᵃᵇⁱ|γ₁→₀|γ₂→₀|γ₂→₁|P₃₆₉|w₀|L₁|L₂|m*|ΓN|Γ₄|Δe|Δr|
6s6p ¹P₁|5d6s ³D₁|6s6p ³P₁|6s6p ³P₂|6s6d ³D₂|¹S₀→¹P₁|
¹⁷¹Yb|Yb⁺|¹S₀|¹P₁|³P₀|³P₁|³P₂|³D₁|³D₂|6pνd|N̄|Pth|σ⁺|σ⁻|Δ|Ω|ν|θ
"""
for key in (item.strip() for item in literals.split("|")):
    if key and key not in special:
        special[key] = mathematical(key).replace("%", r"\%")

math_pattern = re.compile(
    r"\|[^|⟩\n]+⟩(?:\s*=\s*\|[^|⟩\n]+⟩)?|" +
    "|".join(re.escape(x) for x in sorted(special, key=len, reverse=True))
    + r"|(?<![A-Za-z0-9_])[NVPQS](?![A-Za-z0-9_*])"
)
def format_chinese(s):
    def replace(m):
        token = m[0]
        if token.startswith("|"):
            return "$" + re.sub(r"\|([^|⟩]+)⟩",
                                lambda q: r"\left|" + mathematical(q[1]) + r"\right\rangle",
                                token) + "$"
        return "$" + special.get(token, token) + "$"
    # Long explicit expressions (e.g., the W state) must win over the generic ket.
    s = re.sub(
        "|".join(re.escape(k) for k in sorted(special, key=len, reverse=True) if k.startswith("|")),
        lambda m: "ZXQWFORMULAQXZ", s,
    )
    s = math_pattern.sub(replace, s)
    s = re.sub(r"\$([^$\n]+)\$([=<>])\s*([−-]?\d+(?:\.\d+)?(?:\(\d+\))?)\s*(MHz|kHz|mW|ns|µm|µs|µK|nm)(?![A-Za-z])", lambda m: "$" + m[1] + m[2] + mathematical(m[3]) + (r"\,\mu\mathrm{" + m[4][1:] + "}" if m[4].startswith("µ") else r"\,\mathrm{" + m[4] + "}") + "$", s)
    s = re.sub(r"(?<=\d)；", "。", s)
    s = s.replace("；", "。")
    s = s.replace("轮数m", "轮数$m$").replace("是m个脉冲", "是$m$个脉冲").replace("共 m 轮", "共 $m$ 轮").replace("经过 m=18 轮", "经过 $m=18$ 轮")
    return s.replace("ZXQWFORMULAQXZ", "$" + special["|W⟩ = (1/√N)∑ᵢ₌₁ᴺ |g₁⋯rᵢ⋯gₙ⟩"] + "$")

for key, block in blocks.items():
    if key.startswith("R") or key in ("S001", "S002", "S003", "S004"):
        continue
    zh = block["translation"]
    if key == "S034":
        before, after = zh.split("Veff(R,θ)=[∑ₖ|cₖ(R,θ)/Δₖ(R,θ)|²]^(−1/2)。（A1）")
    elif key == "S045":
        before, after = zh.split("C(S)=−P(1)S+k₁m+k₂θ(P(>1)S−Pth)。（D1）")
    else:
        block["translation"] = format_chinese(zh)
        continue
    formula = re.search(r"\$\$\n.*?\n\$\$", block["original"], re.S)[0]
    block["translation"] = "\n\n".join([format_chinese(before).rstrip("："), formula, format_chinese(after)])
blocks["C047"]["translation"] = blocks["C047"]["translation"].replace("{0.25%,0.25%}", r"$\{L_1=0.25\%,L_2=0.25\%\}$").replace("{1%,1%}", r"$\{L_1=1\%,L_2=1\%\}$")

# Retain printed author markers in both languages.
authors = "Yiyi Li¹∗，Vernon M. Hughes¹˒²∗，Michael Peper¹，Yicheng Bao¹，Chenyuan Li¹˒²，Sanzhar Bissenali¹˒³，Jeff D. Thompson¹†"
blocks["S002"]["translation"] = authors
blocks["S002"]["original"] = authors.replace("，", ", ", 6).rsplit(", ", 1)[0] + ", and Jeff D. Thompson¹†"
blocks["S003"]["original"] = re.sub(r"(?<!\d)([123])(Department|California)", r"\n\1. \2", blocks["S003"]["original"]).strip().replace(" (Dated:", "\n\n(Dated:")
blocks["S003"]["translation"] = blocks["S003"]["translation"].replace("；2 ", "\n2. ").replace("；3 ", "\n3. ").replace("1 美国", "1. 美国").replace("。（文内", "。\n\n（文内")
blocks["S014"]["translation"] = blocks["S014"]["translation"].replace("每隔一个关阱周期执行一次", "每两个关阱窗口执行一次")
blocks["S043"]["translation"] = blocks["S043"]["translation"].replace("零原子布居的增长超过仅由0.26(2)%单原子损失所能解释的程度", "零原子布居的增长超过仅由 0.26(2)% 的单原子损失所能解释的程度")

def figure_links(text):
    text = re.sub(r"Fig\. ([1-6])(?!\d)", lambda m: f"[{m[0]}](#F{int(m[1]):03})", text)
    return re.sub(r"图\s*([1-6])(?!\d)", lambda m: f"[{m[0]}](#F{int(m[1]):03})", text)

for b in blocks.values():
    for field in ("original", "translation"):
        b[field] = re.sub(r"(?<!\$)\$([^$\n]+)\$(?!\$)", lambda m: "$" + m[1].strip() + "$", b[field])
    if b["type"] == "body":
        b["nearby_figure_references"] = sorted(set(re.findall(r"Fig\. ([1-6])", b["original"])))
        b["original"] = figure_links(b["original"])
        b["translation"] = figure_links(b["translation"])


notes = {
    "S008": r"""理想的纯成对损失 $N\to N-2$ 保留原子数奇偶性。若初态为泊松分布，最后留下一颗的概率为奇数项之和 $(1-e^{-2\overline N})/2$，随 $\overline N$ 增大趋近 $50\%$。图3(b)的拟合中还有 $2\to1$ 通道，因而实验值可超过 $50\%$。""",
    "S012": r"""令 $\left|G_N\right\rangle=\left|g_1\cdots g_N\right\rangle$。在强阻塞且各原子驱动幅度相同的条件下，激光从 $\left|G_N\right\rangle$ 通往 $N$ 个单激发基态的矩阵元各为 $\hbar\Omega/2$。投影到归一化对称叠加态 $\left|W\right\rangle$ 后，$N$ 条路径相干相加，再除以 $\sqrt N$，得到 $\hbar\sqrt N\,\Omega/2$。共振矩形脉冲给出 $P_W(t)=\sin^2(\sqrt N\,\Omega t/2)$。代入单原子回转时长 $T=2\pi/\Omega$，就得到正文的余弦式。脉冲末端的里德堡激发布居经自电离转移到 $N-1$ 扇区。

加入失谐 $\Delta$ 时，取单原子回转时长 $T_1(\Delta)=2\pi/\sqrt{\Omega^2+\Delta^2}$。理想模型的激发概率为

$$
q_N(\Delta)=
\frac{N\Omega^2}{N\Omega^2+\Delta^2}
\sin^2\!\left(\pi\sqrt{\frac{N\Omega^2+\Delta^2}{\Omega^2+\Delta^2}}\right).
$$

前因子是失谐对最大激发幅度的压低，正弦项决定回转角。固定失谐可移开共振时的 $N=4,9,\ldots$ 暗点，同时可能在其他 $N$ 出现低移除概率。有限阻塞、退相干、脉冲误差和不完全电离都会改变实测转移。""",
    "S014": r"""关阱窗口用于消除光镊引起的差分光移和反俘获。$1.8\,\mu\mathrm{s}$ 是调制周期，基态方案每两个窗口激发一次，故一轮是 $3.6\,\mu\mathrm{s}$。$170\,\mathrm{ns}$ 是自电离的特征时间，约 $3\,\mu\mathrm{s}$ 是该光实际开启的时长。""",
    "S018": r"""若一轮只允许 $N\to N-1$，初始占据为 $N$ 的阱以概率 $q_N$ 流出，初始占据为 $N+1$ 的阱以概率 $q_{N+1}$ 流入，所以 $P_N'=(1-q_N)P_N+q_{N+1}P_{N+1}$。这解释了图2(f)中一条 $P(N)$ 曲线为何含两种集体频率。该式假定移除效率已计入 $q_N$，并忽略二体损失。""",
    "S019": r"""同初始条件、同阱深且多原子残留都约为 $1\%$ 时，速度比为 $10\,\mathrm{ms}/64.8\,\mu\mathrm{s}\approx154$。这两个时间对应单原子化步骤。门槛从 $1\%$ 收紧到 $0.1\%$，轮数由 $18$ 增至 $165.6/3.6=46$，填充率由 $58.2\%$ 降至 $35.6\%$。$P(1)$ 以所有光镊为分母，空阱也计入。""",
    "S020": r"""额外的 $2\to0$ 通道把两原子布居直接送入空阱，因而能改善空阱曲线的拟合。每轮 $8\%$ 是经验参数。对数插图还显示后期清除减速，正文指出其原因同样未知。""",
    "S021": r"""$e^{-\overline N}$ 是泊松初态的空阱概率。只移除原子的协议无法补上这些空阱，因此理想无损上限为 $1-e^{-\overline N}$。增大 $\overline N$ 会提高上限，同时增加需要清除的原子数和损失暴露。该段的 $394\,\mathrm{nm}$ 按 PDF 保留，图2和附录B写作 $395\,\mathrm{nm}$。""",
    "S027": r"""两种残留门槛下的填充差为 $74.8-72.4=2.4$ 个百分点。低单原子损失使后续清除对已制备单原子的代价较小。单光子路线另有约 $4\,\mathrm{ms}$ 冷却和约 $1\,\mathrm{ms}$ 态制备，冷却还改变初始原子数分布。比较图4与图3时应纳入这些条件。""",
    "S030": r"""图4(e)早期 $P(0)$ 上升与 $P(N>1)$ 下降同时发生。拟合用 $2\to0$ 描述超出独立单原子损失的空阱增长，得到每轮 $18\%$。布居曲线可约束有效损失，尚不足以在短程阻塞破坏、分子形成和碰撞等候选机制之间作出判定。""",
    "S034": r"""式(A1)可由弱驱动、远离双激发共振的近似理解：若激光经目标双激发态 $\left|rr\right\rangle$ 耦合到双原子本征态 $k$，其扰动振幅随 $c_k/\Delta_k$ 变化，各正交通道的概率贡献按模方相加。因此重叠较大、能量缺陷较小的通道对有效阻塞特别重要。判断阻塞误差和串扰时，应分别看同阱分布的弱相互作用尾部和邻阱分布的强相互作用尾部。""",
    "S039": r"""$\Gamma_N$ 是拟合多原子振荡衰减的现象学参数。原文前两项以 $\Gamma_N/2\pi$ 给值，第三项印作 $\Gamma_4=0.18(3)\,\mathrm{MHz}$。复算时需核对第三项的频率约定。""",
    "S040": r"""由定义可得 $\mathrm{Var}(N)=(1+Q)\overline N$。例如 $\overline N=2$、$Q=-0.25$ 对应方差 $1.5$，小于同均值泊松分布的 $2$。均值与方差只约束前两阶矩，无法唯一重建每个 $P(N)$。在 $\overline N=0$ 时比值无定义，这里的 $Q=0$ 应理解为插值端点约定。""",
    "S043": r"""若自电离与自然衰变是竞争的一阶过程，电离光照射充分长且其他通道可忽略，先自电离的概率为 $\eta_{\mathrm{AI}}=\tau_r/(\tau_r+\tau_{\mathrm{AI}})$。代入 $43\,\mu\mathrm{s}$ 与 $0.044\,\mu\mathrm{s}$ 得约 $99.90\%$。这是已经激发到里德堡态的条件概率。原文称 $\tau_{2b}^{(N)}$ 为速率，复现时需核对单位。""",
    "S044": r"""每轮为所有光镊设定同一个失谐。根据 [S012](#S012) 后给出的 $q_N(\Delta)$，同一脉冲对不同 $N$ 的流出概率不同。图6(a)显示这种选择性，图6(d)显示布居逐步从较高 $N$ 流到较低 $N$，图6(e)给出产生该演化的预设序列。""",
    "S045": r"""式(D1)中的 $k_2=10^3$ 使未通过多原子阈值的序列受到大惩罚。比较两个都达标的序列时，多用一轮要补偿 $k_1=0.001$，即最终 $P(1)$ 须提高超过 $0.1$ 个百分点。模型按里德堡寿命描述单原子损失，并假设二体损失与脉冲时长成正比。由于 $T_1$ 随失谐变动，标称共振损失与每轮实际使用的模型损失应区分。""",
    "S046": r"""图6(d,e)的 $99\%$ 来自 $\overline N=6$、$m=26$ 和指定低损失条件的优化模拟。若初态为泊松分布，单是初始空阱就占 $e^{-6}\approx0.248\%$。$99.9\%$ 对应另一组更低损失、$\overline N=10$ 的模拟条件。正文单光子实验的拟合二体损失约 $18\%$，而 $99\%$ 示例假设的共振标称二体损失为 $0.05\%$。两者定义和条件有差异，数值差距反映了该预测对降低多原子损失的要求。""",
}

titles = [
    "集体拉比振荡与逐个移除方案", "双光子激发装置、时序和原子数分辨",
    "双光子单原子制备与光辅助碰撞对照", "单光子里德堡激发制备单原子",
    "阱内与邻阱间的有效里德堡阻塞强度", "低损失模型下的确定性装载与失谐优化",
]
fig_notes = [
    "比较虚线时刻各颜色的末端激发概率。图1(b)的两步分别是选中单激发和移除该布居。",
    "图2(b)给出开关阱及各束光的时序。图2(d)中各峰的面积用于估计原子数概率。",
    "图3(a,b)在相同残留标准下对照时间。图3(a)的对数插图还显示多原子尾部清除变慢。",
    "图4(c)纵轴是移除后仍有一个原子的概率。图4(e)的蓝线给出填充率，灰线及对数插图给出多原子残留。",
    "比较黑、红累积分布在同一强度阈值下的高度。黑线左尾对应可能阻塞不足的同阱原子对。",
    "图6(a)给原子数选择性，(b,c)比较填充和轮数，(d,e)分别展示同一模拟的布居演化和输入失谐。",
]
figure_by_anchor = {}
for index, fig in enumerate(document["figures"]):
    fig["title_zh"] = titles[index]
    fig["reading_note"] = fig_notes[index]
    fig["placed_near_page"] = blocks[fig["placed_near"]]["source_page_label"]
    figure_by_anchor[fig["placed_near"]] = fig

section_heads = {
    "S001": "标题与作者 · Title and authors", "S005": "摘要 · Abstract",
    "S006": "I. 引言 · Introduction",
    "S012": "II. 利用里德堡阻塞制备单原子 · Single-atom preparation using the Rydberg blockade",
    "S014": "II.A 实验装置 · Experimental setup",
    "S017": "II.B 阱内集体里德堡动力学 · Collective intra-tweezer Rydberg dynamics",
    "S019": "II.C 单原子制备性能 · Single-atom preparation performance",
    "S024": "III. 单光子里德堡激发制备单原子 · Single-atom preparation with single-photon Rydberg excitation",
    "S031": "IV. 讨论 · Discussion", "S033": "V. 致谢 · Acknowledgements",
    "S034": "附录 A　里德堡态的选择 · Choice of Rydberg states",
    "S036": "附录 B　从基态进行里德堡激发的细节 · Details of Rydberg excitation from the ground state",
    "S037": "B.2 模拟细节 · Simulation details",
    "S040": "附录 C　从 ³P₀ 态进行里德堡激发的细节 · Details of Rydberg excitation from the ³P₀ state",
    "S043": "C.2 模拟细节 · Simulation details",
    "S044": "附录 D　确定性装载 · Deterministic loading",
    "R001": "参考文献 · References",
}

paragraph_order = ["S001", "S002", "S003", "S004"] + order + [f"R{n:03}" for n in range(1, 62)]
header = """# 利用里德堡阻塞在光镊中快速制备单原子

*Fast single-atom preparation in optical tweezers via Rydberg blockade*

**版本**　arXiv:2606.03922v1。页码对应用户提供的 11 页 PDF。  
**作者**　Yiyi Li、Vernon M. Hughes、Michael Peper、Yicheng Bao、Chenyuan Li、Sanzhar Bissenali、Jeff D. Thompson。  
**阅读方式**　每个锚点对应一个原文段落或图注。下方「解读」为补充推导或证据说明。公式采用 Markdown 的 LaTeX 数学语法。

[原文版本](https://arxiv.org/abs/2606.03922v1) · [定位映射](source_map.json) · [翻译与校对说明](translation_notes.md) · [相关工作与扩展分析](analysis.md)

## 章节与页码索引
"""
out = [header]
out.extend(f"- [{title}](#{key}) · PDF p.{blocks[key]['page']}" for key, title in section_heads.items())
first_by_page = {}
for key in paragraph_order:
    for p in blocks[key]["pages"]:
        first_by_page.setdefault(p, key)
out.append("\nPDF 页码　" + " · ".join(f"[{p}](#{key})" for p, key in sorted(first_by_page.items())))

ordered = []
for key in paragraph_order:
    b = blocks[key]
    ordered.append(b)
    b["reading_note"] = notes.get(key, "")
    if key in section_heads:
        title = section_heads[key]
        b["section"] = title
        level = "###" if key in ("S014", "S017", "S019", "S037", "S043") else "##"
        out.append(f"\n{level} {title}")
        if key == "S036":
            out.append("### B.1 实验细节 · Experimental details")
        if key == "S040":
            out.append("### C.1 实验细节 · Experimental details")
    anchors = [f'<a id="{x}"></a>' for x in [key, *b.get("aliases", [])]]
    out.append("\n".join(anchors) + f"\n\n**Source:** PDF p.{b['source_page_label']} · {key}")
    out.append("**Original:** " + b["original"])
    out.append("**中文:** " + b["translation"])
    if fig := figure_by_anchor.get(key):
        c = blocks[fig["caption_id"]]
        ordered.append(c)
        c["reading_note"] = fig["reading_note"]
        c["placed_near"] = key
        out.append(f"""<a id="{fig['id']}"></a>
<a id="{c['id']}"></a>

### 图 {int(fig['id'][1:])} · {fig['title_zh']}

**Placed near:** PDF p.{b['source_page_label']} · [{key}](#{key})  
**Source:** PDF p.{c['source_page_label']} · {c['id']}

![图 {int(fig['id'][1:])} 原图]({fig['asset']})

**Original caption:** {c['original']}

**中文图注:** {c['translation']}

**读图**　{fig['reading_note']}""")
    if key in notes:
        out.append(f"**解读 · {key}**\n\n{notes[key]}")
out.append(r"""## 术语表

| English | 中文 |
|---|---|
| optical tweezer | 光镊 |
| Rydberg blockade | 里德堡阻塞 |
| autoionization | 自电离 |
| light-assisted collisions (LAC) | 光辅助碰撞 |
| number-resolved imaging | 原子数分辨成像 |
| collective Rabi oscillation | 集体拉比振荡 |
| detuning | 失谐 |
| dephasing | 退相位 |
| gray molasses | 灰黏团冷却 |
| filling fraction | 填充率 |
| two-body loss | 二体损失 |
| superatom | 超原子 |

## 阅读提示

- 图3和图4的实验指标应同时记录 $P(1)$、$P(N>1)$ 与时间。图3比较单原子化时长。图4的亚稳态路线还需冷却和态制备。
- 附录B和C的退相位或二体损失参数用于拟合当前实验。附录D的低损失模型用于探索未来可达性能。比较时分别引用图3、图4或图6对应的条件。
""")

md = "\n\n".join(out).strip() + "\n"
for index, b in enumerate(ordered, 1):
    b["reading_order"] = index
document["blocks"] = ordered
document["paper"]["tex_crosscheck"] = "https://arxiv.org/src/2606.03922v1"
document["paper"]["markdown_scope"] = "35 TeX-aligned prose paragraphs, author metadata, six bilingual captions, 61 reference titles and original bibliographic entries"
document["paper"]["revised"] = "2026-11-09"
document["anchor_aliases"] = {"S009": "S008", "S028": "S027"}
document["numbered_equations"] = [{"label": label, "block_id": key, "page": blocks[key]["page"]} for key, label in equations.items()]

anchors = re.findall(r'<a id="([^"]+)"></a>', md)
assert len(anchors) == len(set(anchors))
assert set(re.findall(r"\]\(#([A-Za-z0-9]+)\)", md)) <= set(anchors)
assert md.count("**Original:**") == md.count("**中文:**") == 100
assert md.count("**Original caption:**") == md.count("**中文图注:**") == 6
assert len(ordered) == 106
for f in document["figures"]:
    assert f["id"] in anchors and f["caption_id"] in anchors
    assert f'({f["asset"]})' in md
    with Image.open(root / f["asset"]) as im:
        im.verify()
    start = md.index(f'<a id="{f["placed_near"]}"></a>')
    fig_start = md.index(f'<a id="{f["id"]}"></a>')
    assert not re.search(r'<a id="[SR]\d+"', md[start+len(f["placed_near"])+16:fig_start])
for b in ordered:
    assert b["id"] in anchors and b["pages"] and b["original"] and b["translation"]
    assert all(1 <= p <= 11 for p in b["pages"])
    for part in (b["original"], b["translation"]):
        assert part.count("$") % 2 == 0, b["id"]
        assert not re.search(r"\\(?:SI|ket|cite|ref|label|begin|end)\b", part), b["id"]
for eq in ("A1", "D1"):
    assert md.count(r"\tag{" + eq + "}") == 2
(root / "paper.md").write_text(md, encoding="utf-8")
source.write_text(json.dumps(document, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"{len(order)} original prose paragraphs, {len(ordered)} bilingual blocks, 6 figures, 61 references, {len(notes)} interpretive notes")

