"""Build an isolated, plain-text Markdown history into TSX and static HTML."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import tempfile

LANGS = ("ko", "en", "ja")
HERE = Path(__file__).resolve().parent
PREFIX = """declare global { namespace JSX {
  type Element = NodeValue;
  interface IntrinsicElements { [tag: string]: Record<string,string> }
} }
type Child = string | NodeValue;
type NodeValue = { tag: string; props: Record<string,string>; children: Child[] };
function h(tag: string, props: Record<string,string> | null, ...children: Child[]): NodeValue {
  return {tag, props: props || {}, children};
}
function escapeText(s: string): string {
  return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')
          .replace(/"/g,'&quot;').replace(/'/g,'&#39;');
}
function html(n: Child): string {
  if (typeof n === 'string') return escapeText(n);
  if (!['main','h1','section','h2','p'].includes(n.tag)) throw Error('unexpected element');
  if (Object.keys(n.props).length) throw Error('unexpected attributes');
  return '<'+n.tag+'>'+n.children.map(html).join('')+'</'+n.tag+'>';
}
"""
CSS = "html{color-scheme:light dark}body{font:1rem/1.7 system-ui,sans-serif;max-width:48rem;margin:auto;padding:1rem}nav{display:flex;flex-wrap:wrap;gap:1rem}a{color:inherit}a:focus-visible{outline:3px solid currentColor;outline-offset:4px}h1,h2,p{overflow-wrap:anywhere}section{margin:2rem 0;border-top:1px solid currentColor}h1{font-size:clamp(1.5rem,5vw,2.5rem)}"

def parse(source):
    lines = source.splitlines()
    if not lines or not lines[0].startswith("# "):
        raise ValueError("missing title")
    title = lines[0][2:].strip()
    parts = {}
    locale = None
    for raw in lines[1:]:
        line = raw.strip()
        if not line:
            continue
        if line.startswith("## "):
            locale = line[3:]
            if locale not in LANGS or locale in parts:
                raise ValueError("unknown or duplicate locale")
            parts[locale] = []
        elif line.startswith("### "):
            if locale is None or not re.match(r"E\d{2} · .+", line[4:]):
                raise ValueError("missing evidence heading")
            parts[locale].append((line[4:], []))
        elif locale is None or not parts[locale] or line.startswith("#"):
            raise ValueError("unexpected content")
        else:
            parts[locale][-1][1].append(line)
    if not title or tuple(parts) != LANGS:
        raise ValueError("locale order or title invalid")
    ids = [[h.split(" ", 1)[0] for h, p in parts[lang]] for lang in LANGS]
    if not ids[0] or len(set(ids[0])) != len(ids[0]) or any(x != ids[0] for x in ids):
        raise ValueError("evidence IDs differ")
    if any(not body for sections in parts.values() for _, body in sections):
        raise ValueError("empty section")
    return title, parts

def tsx(source):
    title, parts = parse(source)
    def expr(s):
        return "{" + json.dumps(s, ensure_ascii=True) + "}"
    code = PREFIX + "\n"
    for lang in LANGS:
        code += "function page_" + lang + "() { return <main><h1>" + expr(title) + "</h1>"
        for heading, paragraphs in parts[lang]:
            code += "<section><h2>" + expr(heading) + "</h2>"
            code += "".join("<p>" + expr(p) + "</p>" for p in paragraphs)
            code += "</section>"
        code += "</main>; }\n"
    code += "export function render(locale: string): string {\n"
    for lang in LANGS:
        code += f"if (locale === '{lang}') return html(page_{lang}());\n"
    return code + "throw Error('unsupported locale');\n}\n"

def build(source_path, output):
    raw = source_path.read_bytes()
    generated = tsx(raw.decode("utf-8"))
    if subprocess.check_output(["tsc", "--version"], text=True).strip() != "Version 5.8.3":
        raise RuntimeError("requires TypeScript 5.8.3")
    with tempfile.TemporaryDirectory(prefix="pycryptor-docs-") as temp:
        stage = Path(temp)
        src = stage / "history.generated.tsx"
        src.write_text(generated, encoding="utf-8")
        subprocess.run(["tsc", "--strict", "--jsx", "react", "--jsxFactory", "h", "--target", "ES2020",
                        "--module", "commonjs", str(src)], check=True)
        outputs = {"history.generated.tsx": src.read_bytes()}
        for lang in LANGS:
            body = subprocess.check_output(["node", "-e",
                "process.stdout.write(require(process.argv[1]).render(process.argv[2]))",
                str(stage / "history.generated.js"), lang], text=True)
            nav = '<nav aria-label="Language">' + " ".join(
                f'<a href="{l}.html" lang="{l}" hreflang="{l}"' +
                (' aria-current="page"' if l == lang else '') + f'>{l.upper()}</a>'
                for l in LANGS) + '</nav>'
            page = f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>PyCryptor history</title><style>{CSS}</style></head><body>{nav}{body}</body></html>'
            outputs[f"{lang}.html"] = page.encode()
        outputs["source.sha256"] = (hashlib.sha256(raw).hexdigest() + "\n").encode()
        output.mkdir(parents=True, exist_ok=True)
        for name, data in outputs.items():
            dest = output / name
            dest.write_bytes(data)
        print("Built TSX and 3 language pages; source SHA256", hashlib.sha256(raw).hexdigest())

if __name__ == "__main__":
    build(HERE / "history.md", HERE / "build")
