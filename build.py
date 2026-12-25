"""Build the installable skill ZIP beside the sources."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parent
SKILL = ROOT / "megatext"


def main():
    target = ROOT / "megatext.zip"
    staging = target.with_suffix(".zip.tmp")
    files = ("SKILL.md", "LICENSE", "README.md", "assets/cover.jpg", "agents/openai.yaml",
             "references/writing.md", "references/facts.md", "references/finish.md",
             "scripts/finish.py", "scripts/milchin.py", "scripts/compare.py",
             "licenses/sources.json", "licenses/agranovsky.txt", "licenses/vinogradov.txt",
             "licenses/typograf.txt")
    with ZipFile(staging, "w") as archive:
        for name in sorted(files):
            member = ZipInfo(f"megatext/{name}", date_time=(2026, 12, 25, 0, 0, 0))
            member.create_system = 3
            member.external_attr = 0o100644 << 16
            archive.writestr(member, (SKILL / name).read_bytes(), compress_type=ZIP_DEFLATED)
    staging.replace(target)


if __name__ == "__main__":
    main()
