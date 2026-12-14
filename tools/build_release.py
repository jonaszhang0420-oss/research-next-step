"""Build the native skills, standalone chat instructions and complete download."""

import argparse
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "research-next-step"
# Include only the guides shipped with the skill. Other notes stay local.
GUIDES = ("reading.md", "first-study.md", "meeting.md", "writing.md", "prompt-builder.md")


def archive(path, files):
    # Fixed entry metadata keeps builds reproducible across machines.
    with ZipFile(path, "w") as bundle:
        for name, data in sorted(files.items()):
            info = ZipInfo(name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            bundle.writestr(info, data, compress_type=ZIP_DEFLATED)


def source(path):
    return (ROOT / path).read_text(encoding="utf-8")


def generator_rules():
    opening = "```text\n"
    markdown = source("references/prompt-builder.md")
    if markdown.count(opening) != 1:
        raise ValueError("Expected one copyable prompt in references/prompt-builder.md")
    body, closing, _ = markdown.split(opening)[1].partition("\n```")
    _, separator, rules = body.partition("\n\n")
    if not closing or not separator or not rules.strip():
        raise ValueError("Missing portable generator rules")
    return rules.strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Output directory for release assets")
    out = parser.parse_args().output.resolve()
    out.mkdir(parents=True, exist_ok=True)
    paths = [Path("SKILL.md"), Path("THIRD-PARTY-NOTICES.md"), Path("scripts/crossref.py")]
    paths.extend(Path("references") / name for name in GUIDES)
    native = {f"{SKILL_NAME}/{p.as_posix()}": source(p).encode() for p in paths}
    claude_zip = out / f"{SKILL_NAME}-claude.zip"
    archive(claude_zip, native)
    codex_zip = out / f"{SKILL_NAME}.zip"
    codex = dict(native)
    for name in ("agents/openai.yaml", "README.md", "platforms/README.md"):
        codex[f"{SKILL_NAME}/{name}"] = source(name).encode()
    archive(codex_zip, codex)

    assets = [codex_zip, claude_zip]
    template = source("platforms/chat-base.txt")
    if template.count("{{platform}}") != 1 or template.count("{{generator}}") != 1:
        raise ValueError("Missing platform template fields")
    template = template.replace("{{generator}}", generator_rules())
    profiles = json.loads(source("platforms/profiles.json"))
    for key, profile in profiles.items():
        platform_guidance = f"当前使用 {profile['name']}。{profile['guidance']}"
        instructions = template.replace("{{platform}}", platform_guidance)
        text_file = out / f"{key}.txt"
        text_file.write_bytes(instructions.encode())
        assets.append(text_file)
        if key in ("chatgpt", "gemini", "kimi"):
            frontmatter = (
                f"---\nname: {SKILL_NAME}\n"
                "description: 帮助进组新生拆课题、根据论文找科学博客、核实文献、准备组会和论文，"
                "或通过分步选择生成科研提示词。\n---\n\n"
            )
            web_zip = out / f"{SKILL_NAME}-{key}.zip"
            archive(web_zip, {
                f"{SKILL_NAME}/SKILL.md": (frontmatter + instructions).encode(),
                f"{SKILL_NAME}/THIRD-PARTY-NOTICES.md": source("THIRD-PARTY-NOTICES.md").encode(),
            })
            assets.append(web_zip)
    all_files = {asset.name: asset.read_bytes() for asset in assets}
    all_files["使用指南.md"] = source("platforms/README.md").encode()
    all_files["THIRD-PARTY-NOTICES.md"] = source("THIRD-PARTY-NOTICES.md").encode()
    archive(out / f"{SKILL_NAME}-all.zip", all_files)
    print(f"Built {len(assets) + 1} release assets in {out}")


if __name__ == "__main__":
    main()
