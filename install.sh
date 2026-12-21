#!/usr/bin/env bash
set -euo pipefail

usage() {
  echo 'Usage: install.sh [codex|claude-code] [--lang zh|en|all] [--role "skill ID or display name"]'
}

target=codex
if [ "$#" -gt 0 ] && [[ "$1" != -* ]]; then
  target="$1"
  shift
fi
lang=all
role=''
while [ "$#" -gt 0 ]; do
  case "$1" in
    --lang|--role)
      if [ "$#" -lt 2 ] || [ -z "$2" ]; then usage >&2; exit 2; fi
      if [ "$1" = --lang ]; then lang="$2"; else role="$2"; fi
      shift 2 ;;
    -h|--help) usage; exit 0 ;;
    *) usage >&2; exit 2 ;;
  esac
done

case "$target" in
  codex)
    skills_dir="${HARDWARE_AGENCY_SKILLS_DIR:-$HOME/.codex/skills}"
    app_name="Codex"
    ;;
  claude-code|claude)
    skills_dir="${HARDWARE_AGENCY_SKILLS_DIR:-$HOME/.claude/skills}"
    app_name="Claude Code"
    ;;
  *)
    usage >&2
    exit 2
    ;;
esac

case "$lang" in
  zh|cn) roots=(hardware-agency-agents-cn hardware-design-review-validation/cn hardware-specialized-skills/cn) ;;
  en) roots=(hardware-agency-agents-en hardware-design-review-validation/en hardware-specialized-skills/en) ;;
  all) roots=(hardware-agency-agents-cn hardware-agency-agents-en hardware-design-review-validation hardware-specialized-skills) ;;
  *) usage >&2; exit 2 ;;
esac

temp_root="$(mktemp -d)"
trap 'rm -rf -- "$temp_root"' EXIT
repo_dir="$temp_root/hardware-agency-agents"
repo_url="${HARDWARE_AGENCY_REPOSITORY:-https://github.com/Seahan1/hardware-agency-agents.git}"
repo_ref="${HARDWARE_AGENCY_REF:-main}"
git clone --bare --branch "$repo_ref" --depth 1 "$repo_url" "$repo_dir"
git --git-dir="$repo_dir" ls-tree -r -z --name-only HEAD -- "${roots[@]}" > "$temp_root/paths"
pcb_tool=$(git --git-dir="$repo_dir" ls-tree --name-only HEAD -- pcb/scripts/pcb.mjs)

count=0
while IFS= read -r -d '' file; do
  [[ "$file" == *.md ]] || continue
  git --git-dir="$repo_dir" cat-file blob "HEAD:$file" > "$temp_root/SKILL.md"
  name=$(awk -v role="$role" '
    { sub(/\r$/, "") }
    NR == 1 { next }
    /^---$/ { if (role == "" || role == name || role == display) print name; exit }
    /^name: [a-z0-9]+(-[a-z0-9]+)*$/ { name = $2 }
    /^  display-name: / { sub(/^  display-name: /, ""); display = $0 }
  ' "$temp_root/SKILL.md")
  [ -n "$name" ] || continue
  dir="$skills_dir/$name"
  mkdir -p "$dir"
  mv -f -- "$temp_root/SKILL.md" "$dir/SKILL.md"
  if [[ -n "$pcb_tool" && ( "$name" == hw-pcb-implementation-zh || "$name" == hw-pcb-implementation-en ) ]]; then
    mkdir -p "$dir/scripts"
    git --git-dir="$repo_dir" cat-file blob "HEAD:$pcb_tool" > "$dir/scripts/pcb.mjs"
  fi
  count=$((count + 1))
done < "$temp_root/paths"

if [ "$count" -eq 0 ]; then
  echo "No matching skill (language: $lang, role: $role). Use the exact name from the skill document." >&2
  exit 1
fi
echo "Installed $count skill(s) for $app_name. Restart $app_name to pick them up."
