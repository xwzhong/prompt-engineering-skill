"""Build and smoke-test both release archives using only the standard library."""
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
NAME = "prompt-engineering-skill"


def release_version():
    log = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    current, previous = re.findall(r"^## v(\d+\.\d+\.\d+)\b", log, re.M)[:2]
    prefix, patch = previous.rsplit(".", 1)
    if current != f"{prefix}.{int(patch) + 1}":
        raise ValueError(f"Increment the final component of v{previous} for this release")
    for doc in [*ROOT.glob("README*.md"), *(ROOT / "docs/i18n").glob("README*.md")]:
        if f"/releases/tag/v{current}" not in doc.read_text(encoding="utf-8"):
            raise ValueError(f"Update the release badge in {doc.name}")
    return current


def workbuddy_skill(source, version):
    # Preserve the shared trigger and instructions. Add WorkBuddy's localized metadata.
    header, body = source.split("\n---\n", 1)
    header = header.replace("\nlicense: MIT", "")
    return f"""{header}
display_name: 提示词工程
display_name_en: Prompt Engineering Skill
description_zh: 依据 Anthropic 官方 Claude 提示工程指南编写 Markdown + XML 后台模板，离线验证实际请求。
description_en: Apply Anthropic's Claude prompting guide to Markdown + XML templates and test backend requests offline.
examples_zh:
  - 检查反馈分类提示词，保留 JSON 字段，测试输入中的 XML 闭合标签。
examples_en:
  - Check my feedback classifier with a closing XML tag in the input. Keep the JSON fields.
version: "{version}"
author: xwzhong
---
{body.replace('](assets/', '](templates/')}"""


def build(version, workbuddy=False):
    prefix = "" if workbuddy else NAME + "/"
    target = DIST / (NAME + ("-workbuddy" if workbuddy else "") + ".zip")
    files = ["SKILL.md", "LICENSE", "references/claude.md", "references/claude.zh-CN.md",
             "scripts/test_example.py", "assets/render-cases.json"]
    if not workbuddy:
        files.append("agents/openai.yaml")
    for role in ("system", "user"):
        files.extend(p.relative_to(ROOT).as_posix() for p in ROOT.glob(f"assets/*/{role}.md"))

    with ZipFile(target, "w") as archive:
        for path in sorted(files):
            content = (ROOT / path).read_text(encoding="utf-8")
            if workbuddy:
                path = path.replace("assets/", "templates/", 1)
                if path == "SKILL.md":
                    content = workbuddy_skill(content, version)
            # Fixed timestamps and LF keep archives reproducible across checkouts.
            archive.writestr(ZipInfo(prefix + path), content.encode("utf-8"), ZIP_DEFLATED)

    with TemporaryDirectory() as tmp, ZipFile(target) as archive:
        archive.extractall(tmp)
        skill = Path(tmp) / prefix
        for link in re.findall(r"\]\((?!https://)([^)]+)\)", (skill / "SKILL.md").read_text(encoding="utf-8")):
            if not (skill / link).is_file():
                raise ValueError(f"Missing file in {target.name} at {link}")
        subprocess.run([sys.executable, "-B", "scripts/test_example.py"], cwd=skill, check=True)
    return f"{sha256(target.read_bytes()).hexdigest()}  {target.name}\n"


if __name__ == "__main__":
    DIST.mkdir(exist_ok=True)
    version = release_version()
    checksums = build(version) + build(version, workbuddy=True)
    (DIST / "SHA256SUMS").write_bytes(checksums.encode("ascii"))
    print(f"v{version}\n{checksums}", end="")
