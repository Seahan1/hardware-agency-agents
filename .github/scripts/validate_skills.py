from __future__ import annotations

from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[2]
SKILL_ROOTS = {
    "hardware-agency-agents-en",
    "hardware-agency-agents-cn",
    "hardware-design-review-validation",
    "hardware-specialized-skills",
}
README_SKILLS = {
    "README.md": {"hardware-agency-agents-en", "hardware-design-review-validation", "hardware-specialized-skills/en"},
    "README.zh-CN.md": {"hardware-agency-agents-cn", "hardware-design-review-validation", "hardware-specialized-skills/cn"},
}
STAGES = {
    "requirements", "architecture", "schematic", "layout", "bringup",
    "evt", "dvt", "pvt", "production", "field",
}
# Pair translated names independently of filenames and README order.
SPECIALIZED_PAIRS = {
    "Datasheet 参数提取与器件替代分析": "Datasheet Extraction and Component Substitution",
    "BOM 智能审查": "BOM Audit",
    "原理图专项审查": "Schematic Review",
    "日志分析助手": "Log Analysis Assistant",
    "示波器波形数据分析": "Oscilloscope Waveform Analysis",
}
ROLE_PAIRS = {
    **SPECIALIZED_PAIRS,
    "DFA工程师": "DFA Engineer",
    "DFM工程师": "DFM Engineer",
    "电子元器件工程师": "Electronic Component Engineer",
    "硬件可测试性工程师": "Hardware Design for Test Engineer",
    "PCB Layout工程师": "PCB Layout Engineer",
    "PCB封装库工程师": "PCB Footprint Library Engineer",
    "PCB硬件工程师": "PCB Hardware Engineer",
    "SI/PI工程师": "SI/PI Engineer",
    "射频硬件工程师": "RF Hardware Engineer",
    "硬件工艺工程师": "Hardware Process Engineer",
    "高速PCB工程师": "High-Speed PCB Engineer",
    "EMC硬件工程师": "EMC Hardware Engineer",
    "EMI整改工程师": "EMI Remediation Engineer",
    "ESD防护工程师": "ESD Protection Engineer",
    "失效分析工程师": "Failure Analysis Engineer",
    "安规工程师": "Safety Compliance Engineer",
    "环境测试工程师": "Environmental Test Engineer",
    "硬件可靠性工程师": "Hardware Reliability Engineer",
    "认证工程师（CE/FCC/UL等）": "Certification Engineer (CE FCC UL and More)",
    "MCU硬件工程师": "MCU Hardware Engineer",
    "单片机硬件工程师": "Microcontroller Hardware Engineer",
    "嵌入式硬件工程师": "Embedded Hardware Engineer",
    "嵌入式系统硬件工程师": "Embedded Systems Hardware Engineer",
    "工控硬件工程师": "Industrial Control Hardware Engineer",
    "控制板硬件工程师": "Control Board Hardware Engineer",
    "自动化控制硬件工程师": "Automation Control Hardware Engineer",
    "STM32硬件工程师": "STM32 Hardware Engineer",
    "低功耗硬件工程师": "Low-Power Hardware Engineer",
    "信号链硬件工程师": "Signal Chain Hardware Engineer",
    "数字硬件工程师": "Digital Hardware Engineer",
    "数模混合硬件工程师": "Mixed-Signal Hardware Engineer",
    "模拟硬件工程师": "Analog Hardware Engineer",
    "高速数字电路工程师": "High-Speed Digital Circuit Engineer",
    "EVT/DVT工程师": "EVT/DVT Engineer",
    "实验室测试工程师": "Lab Test Engineer",
    "板级调试工程师": "Board-Level Debug Engineer",
    "硬件测试工程师": "Hardware Test Engineer",
    "硬件验证工程师": "Hardware Validation Engineer",
    "自动化测试硬件工程师": "Automated Test Hardware Engineer",
    "BMS硬件工程师": "BMS Hardware Engineer",
    "储能硬件工程师": "Energy Storage Hardware Engineer",
    "功率电子工程师": "Power Electronics Engineer",
    "电机驱动硬件工程师": "Motor Drive Hardware Engineer",
    "电源硬件工程师": "Power Hardware Engineer",
    "CPLD工程师": "CPLD Engineer",
    "FPGA硬件工程师": "FPGA Hardware Engineer",
    "SoC硬件平台工程师": "SoC Hardware Platform Engineer",
    "芯片应用工程师（FAE/AE偏硬件）": "Chip Applications Engineer (Hardware-Focused FAE AE)",
    "通信硬件工程师": "Communications Hardware Engineer",
    "硬件系统架构与需求工程师": "Hardware System Architecture and Requirements Engineer",
    "硬件热设计与结构协同工程师": "Hardware Thermal and Mechanical Co-Design Engineer",
    "PCB与板级实现评审工程师": "PCB and Board-Level Design Review Engineer",
    "可靠性EMC安规评审工程师": "Reliability EMC and Safety Design Review Engineer",
    "嵌入式硬件评审工程师": "Embedded Hardware Design Review Engineer",
    "数字模拟混合信号评审工程师": "Digital Analog and Mixed-Signal Design Review Engineer",
    "测试与验证评审工程师": "Testing and Validation Review Engineer",
    "电源与功率电子评审工程师": "Power and Power Electronics Design Review Engineer",
    "芯片平台与板级协同评审工程师": "Chip Platform and Board Co-Design Review Engineer",
    "通信与接口评审工程师": "Communications and Interface Design Review Engineer"
}


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def parse_frontmatter(text: str, path: Path) -> dict[str, str]:
    if not text.startswith("---\n"):
        fail(f"{path.relative_to(ROOT)} is missing YAML frontmatter")

    parts = text.split("---\n", 2)
    if len(parts) < 3:
        fail(f"{path.relative_to(ROOT)} has malformed frontmatter")

    raw = parts[1]
    data: dict[str, str] = {}
    for line in raw.splitlines():
        if not line.strip():
            continue
        if ":" not in line:
            fail(f"{path.relative_to(ROOT)} has invalid frontmatter line: {line}")
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip()
    return data


def sparse_files() -> set[Path]:
    """Include tracked files excluded by sparse checkout on Windows."""
    result = subprocess.run(
        ["git", "ls-files", "-v", "-z"], cwd=ROOT, capture_output=True, check=True
    )
    return {
        ROOT / entry[2:]
        for entry in result.stdout.decode("utf-8").split("\0")
        if entry.startswith("S ") and entry.endswith(".md")
    }


def skill_paths() -> list[Path]:
    present = {
        path
        for root in SKILL_ROOTS
        for path in (ROOT / root).rglob("*.md")
    }
    excluded = {path for path in sparse_files() if path.relative_to(ROOT).parts[0] in SKILL_ROOTS}
    return sorted(present | excluded)


def read_skill(path: Path) -> str:
    if path.exists():
        return path.read_text(encoding="utf-8")
    relative = path.relative_to(ROOT).as_posix()
    result = subprocess.run(
        ["git", "show", f"HEAD:{relative}"], cwd=ROOT, capture_output=True, check=True
    )
    return result.stdout.decode("utf-8")


def validate_skills() -> list[Path]:
    skill_files = skill_paths()
    if not skill_files:
        fail("No skill markdown files found")

    seen_names: dict[str, Path] = {}
    stages_by_name: dict[str, set[str]] = {}
    names = {"cn": set(), "en": set()}
    for path in skill_files:
        text = read_skill(path)
        meta = parse_frontmatter(text, path)
        for field in ("name", "description", "display-name", "stages"):
            if not meta.get(field):
                fail(f"{path.relative_to(ROOT)} is missing required field: {field}")
        stages = [stage.strip() for stage in meta["stages"].split(",")]
        if len(stages) != len(set(stages)) or not set(stages) <= STAGES:
            fail(f"{path.relative_to(ROOT)} has invalid or duplicate stages: {meta['stages']}")
        name = meta["name"]
        if name in seen_names:
            other = seen_names[name].relative_to(ROOT)
            fail(
                f"Duplicate skill name '{name}' found in "
                f"{other} and {path.relative_to(ROOT)}"
            )
        seen_names[name] = path
        display_name = meta["display-name"]
        stages_by_name[display_name] = set(stages)
        parts = path.relative_to(ROOT).parts
        language = parts[0][-2:] if parts[0].startswith("hardware-agency-agents-") else parts[1]
        names[language].add(display_name)

    for language, paired in (("cn", set(ROLE_PAIRS)), ("en", set(ROLE_PAIRS.values()))):
        unmatched = names[language] ^ paired
        if unmatched:
            fail(f"Check {language} skill names in ROLE_PAIRS: " + ", ".join(sorted(unmatched)))
    for chinese, english in ROLE_PAIRS.items():
        if stages_by_name[chinese] != stages_by_name[english]:
            fail(f"Different stages for {chinese} and {english}")
    return skill_files


def validate_counts(skill_files: list[Path]) -> None:
    paths = [path.relative_to(ROOT).as_posix() for path in skill_files]
    # The log assistant stays under Embedded Hardware but is listed as a specialized skill.
    specialized = len(SPECIALIZED_PAIRS)
    english_roles = sum(
        path.startswith(("hardware-agency-agents-en/", "hardware-specialized-skills/en/")) for path in paths
    ) - specialized
    chinese_roles = sum(
        path.startswith(("hardware-agency-agents-cn/", "hardware-specialized-skills/cn/")) for path in paths
    ) - specialized
    english_reviews = sum(path.startswith("hardware-design-review-validation/en/") for path in paths)
    chinese_reviews = sum(path.startswith("hardware-design-review-validation/cn/") for path in paths)
    if english_roles != chinese_roles or english_reviews != chinese_reviews:
        fail(
            "English/Chinese skill counts differ: "
            f"roles {english_roles}/{chinese_roles}, reviews {english_reviews}/{chinese_reviews}"
        )

    domains = len({path.split("/")[1] for path in paths if path.startswith("hardware-agency-agents-en/")})
    chinese_domains = len({path.split("/")[1] for path in paths if path.startswith("hardware-agency-agents-cn/")})
    if domains != chinese_domains:
        fail(f"English/Chinese domain counts differ: {domains}/{chinese_domains}")
    total_listed_skills = english_roles + english_reviews + specialized
    for readme_name in README_SKILLS:
        text = (ROOT / readme_name).read_text(encoding="utf-8")
        for label, actual in (("skills", total_listed_skills), ("domains", domains)):
            match = re.search(rf"badge/{label}-(\d+)-", text)
            if not match or int(match.group(1)) != actual:
                fail(f"{readme_name} {label} badge should be {actual}")

        if readme_name == "README.md":
            overview = re.search(r"- (\d+) hardware role skills, (\d+) hardware design review skills and (\d+) specialized skills", text)
            domain_overview = re.search(r"- (\d+) engineering domains", text)
        else:
            overview = re.search(r"- (\d+) 个硬件角色 skill、(\d+) 个硬件设计评审 skill 和 (\d+) 个专项 Skill", text)
            domain_overview = re.search(r"- (\d+) 个专业方向", text)
        if not overview or tuple(map(int, overview.groups())) != (english_roles, english_reviews, specialized):
            fail(f"{readme_name} overview skill counts are out of date")
        if not domain_overview or int(domain_overview.group(1)) != domains:
            fail(f"{readme_name} overview domain count should be {domains}")

        review_heading = re.search(
            r"^### .+?(?:\((\d+) roles, (\d+) files\)|（(\d+) 个角色，(\d+) 份文档）)$", text, re.M
        )
        if not review_heading or [int(n) for n in review_heading.groups() if n] != [
            english_reviews, english_reviews + chinese_reviews
        ]:
            fail(f"{readme_name} review heading should list {english_reviews} roles and {english_reviews + chinese_reviews} files")

        for section in re.split(r"(?=^#{2,4} )", text, flags=re.M):
            heading = re.match(r"^#{3,4} (.+?)[（(](\d+)[）)][ \t]*$", section, re.M)
            if heading:
                actual = len(re.findall(r"^\| \[", section, re.M))
                if actual != int(heading.group(2)):
                    fail(f"{readme_name} section '{heading.group(1).strip()}' links {actual} skills")


def validate_readmes(skill_files: list[Path]) -> None:
    all_skills = {path.relative_to(ROOT).as_posix() for path in skill_files}
    sparse = {path.relative_to(ROOT).as_posix() for path in sparse_files()}

    for readme_name, roots in README_SKILLS.items():
        readme = ROOT / readme_name
        if not readme.exists():
            fail(f"{readme_name} is missing")
        links = re.findall(r"\]\((\.\/[^)]+\.md)\)", readme.read_text(encoding="utf-8"))
        expected = {
            path for path in all_skills
            if any(path.startswith(root + "/") for root in roots)
        }
        found = set()
        for link in links:
            relative = Path(unquote(link[2:]))
            if relative.is_absolute() or ".." in relative.parts:
                fail(f"{readme_name} contains a link outside the repository: {link}")
            target = (ROOT / relative).resolve()
            try:
                path = target.relative_to(ROOT).as_posix()
            except ValueError:
                fail(f"{readme_name} contains a link outside the repository: {link}")
            if not target.exists() and path not in sparse:
                fail(f"{readme_name} points to a missing file: {link}")
            if path in expected:
                if path in found:
                    fail(f"{readme_name} links to the same skill more than once: {link}")
                found.add(path)
        missing = sorted(expected - found)
        if missing:
            fail(f"{readme_name} is missing skill links: " + ", ".join(missing))


def main() -> None:
    skill_files = validate_skills()
    validate_readmes(skill_files)
    validate_counts(skill_files)
    print(f"Validated {len(skill_files)} skill files and both README indexes successfully.")


if __name__ == "__main__":
    main()
