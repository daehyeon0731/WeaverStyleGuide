#!/usr/bin/env python3
"""Obsidian Markdown → MkDocs Material 변환 스크립트"""

import re
import os
import shutil

# 스크립트 위치(site/) 기준 상대 경로 — OS 무관
_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
_PROJECT_ROOT = os.path.dirname(_SCRIPT_DIR)

STYLE_DIR = os.path.join(_PROJECT_ROOT, "StyleGuide")
DOCS_DIR = os.path.join(_SCRIPT_DIR, "docs")
DRAWIO_DIR = os.path.join(_PROJECT_ROOT, "drawio")
ASSETS_DIR = os.path.join(DOCS_DIR, "assets")

# 파일명 매핑: StyleGuide/ 기준 상대 경로 → MkDocs 슬러그
FILE_MAP = {
    # 플랫 StyleGuide 문서
    "00 Index": "index",
    "01 Quickstart": "01-quickstart",
    "02 Philosophy": "02-philosophy",
    "03 StyleGuide Rules": "03-styleguide-rules",
    "04 Document Rules": "04-document-rules",
    "05 Naming Rules": "05-naming-rules",
    "08 Extension Rules": "08-extension-rules",
    "09 Asset Naming": "09-asset-naming",
    "10 Texture Suffix": "10-texture-suffix",
    "11 Unreal Common": "11-unreal-common",
    "12 Server Management": "12-server-management",
    "13 Asset Library Management": "13-asset-library-management",
    "14 Media Rules": "14-media-rules",
    "17 Render Guide": "17-render-guide",
    "18 Outsourcing Guide": "18-outsourcing-guide",
    "19 Glossary": "19-glossary",
    "21 Quickstart Modeler": "21-quickstart-modeler",
    "22 Quickstart Rigger": "22-quickstart-rigger",
    "23 Quickstart Animator": "23-quickstart-animator",
    "24 Quickstart VFX": "24-quickstart-vfx",
    "25 Quickstart Lighter": "25-quickstart-lighter",
    "26 Quickstart Compositor": "26-quickstart-compositor",
    "50 Decision Philosophy": "50-decision-philosophy",
    "51 Decision Pipeline": "51-decision-pipeline",
    "52 Schedule Decision": "52-schedule-decision",
    "53 Production Phases": "53-production-phases",

    # 시네마틱 챕터 (Section 순서)
    "Cinematic/Cinematic": "cinematic",
    "Cinematic/Basic/Section01 Cinematic Structure": "cinematic-structure",
    "Cinematic/Basic/Section02 Pipeline Overview": "cinematic-pipeline-overview",
    "Cinematic/Basic/Section03 Production SOP": "cinematic-production-sop",
    "Cinematic/Basic/Section04 Frame Timing": "cinematic-frame-timing",
    "Cinematic/Basic/Section05 Sound Data": "cinematic-sound-data",
    "Cinematic/Basic/Section06 Cut Lock Procedure": "cinematic-cut-lock",
    "Cinematic/Basic/Section07 Sequencer Naming and Color": "cinematic-sequencer",
    "Cinematic/Basic/Section08 Level Composition": "cinematic-level-composition",
    "Cinematic/Basic/Section09 Layout": "cinematic-layout",
    "Cinematic/Basic/Section11 Animation": "cinematic-animation",
    "Cinematic/Basic/Section10 Motion Capture": "cinematic-motion-capture",
    "Cinematic/Basic/Section12 Camera": "cinematic-camera",
    "Cinematic/Basic/Section14 VFX": "cinematic-vfx",
    "Cinematic/Basic/Section13 Lighting": "cinematic-lighting",
    "Cinematic/Basic/Section15 Render Composite and Post": "cinematic-render-composite",
    "Cinematic/Basic/Section16 Legacy Migration": "cinematic-legacy",
    "Cinematic/Basic/Section17 Decision SOP": "cinematic-decision-sop",
    "Cinematic/Campaign/Campaign Cinematic": "cinematic-campaign",
    "Cinematic/Episode/Episode Cinematic": "cinematic-episode",

    # 메타 문서
    "CHANGELOG": "changelog",
    "CONTRIBUTING": "contributing",

    # DirectoryRules 하위 문서
    "DirectoryRules/01 Common Rules": "directoryrules-common",
    "DirectoryRules/DCCSource/01 Common Rules": "directoryrules-dcc-common",
    "DirectoryRules/DCCSource/05 Animation": "directoryrules-dcc-animation",
    "DirectoryRules/DCCSource/02 Background": "directoryrules-dcc-background",
    "DirectoryRules/DCCSource/04 Character": "directoryrules-dcc-character",
    "DirectoryRules/DCCSource/03 Prop": "directoryrules-dcc-prop",
    "DirectoryRules/UnrealEngine/01 Common Rules": "directoryrules-ue-common",
    "DirectoryRules/UnrealEngine/02 Background": "directoryrules-ue-background",
    "DirectoryRules/UnrealEngine/04 Character": "directoryrules-ue-character",
    "DirectoryRules/UnrealEngine/05 Cinematic": "directoryrules-ue-cinematic",
    "DirectoryRules/UnrealEngine/03 Prop": "directoryrules-ue-prop",
    "DirectoryRules/UnrealEngine/06 VFX": "directoryrules-ue-vfx",
    "DirectoryRules/WeaverCinematic/01 Campaign": "directoryrules-cinematic-campaign",

    # FileRules 하위 문서
    "FileRules/01 Common Rules": "filerules-common",
    "FileRules/DCCSource/04 Animation": "filerules-dcc-animation",
    "FileRules/DCCSource/01 Background": "filerules-dcc-background",
    "FileRules/DCCSource/03 Character": "filerules-dcc-character",
    "FileRules/DCCSource/02 Prop": "filerules-dcc-prop",
    "FileRules/UnrealEngine/01 Background": "filerules-ue-background",
    "FileRules/UnrealEngine/03 Character": "filerules-ue-character",
    "FileRules/UnrealEngine/04 Cinematic": "filerules-ue-cinematic",
    "FileRules/UnrealEngine/02 Prop": "filerules-ue-prop",
    "FileRules/UnrealEngine/05 VFX": "filerules-ue-vfx",
}

# 링크 별칭: wikilink에서 사용되는 추가 경로 형식 → slug
# (실제 파일 읽기에는 사용하지 않고, wikilink 해석에만 사용)
LINK_ALIASES = {
    # StyleGuide/ 접두어 형식
    "StyleGuide/DirectoryRules/01 Common Rules": "directoryrules-common",
    "StyleGuide/DirectoryRules/DCCSource/01 Common Rules": "directoryrules-dcc-common",
    "StyleGuide/DirectoryRules/DCCSource/05 Animation": "directoryrules-dcc-animation",
    "StyleGuide/DirectoryRules/DCCSource/02 Background": "directoryrules-dcc-background",
    "StyleGuide/DirectoryRules/DCCSource/04 Character": "directoryrules-dcc-character",
    "StyleGuide/DirectoryRules/DCCSource/03 Prop": "directoryrules-dcc-prop",
    "StyleGuide/DirectoryRules/UnrealEngine/01 Common Rules": "directoryrules-ue-common",
    "StyleGuide/DirectoryRules/UnrealEngine/02 Background": "directoryrules-ue-background",
    "StyleGuide/DirectoryRules/UnrealEngine/04 Character": "directoryrules-ue-character",
    "StyleGuide/DirectoryRules/UnrealEngine/05 Cinematic": "directoryrules-ue-cinematic",
    "StyleGuide/DirectoryRules/UnrealEngine/03 Prop": "directoryrules-ue-prop",
    "StyleGuide/DirectoryRules/UnrealEngine/06 VFX": "directoryrules-ue-vfx",
    "StyleGuide/DirectoryRules/WeaverCinematic/01 Campaign": "directoryrules-cinematic-campaign",
    "StyleGuide/FileRules/01 Common Rules": "filerules-common",
    "StyleGuide/FileRules/DCCSource/04 Animation": "filerules-dcc-animation",
    "StyleGuide/FileRules/DCCSource/01 Background": "filerules-dcc-background",
    "StyleGuide/FileRules/DCCSource/03 Character": "filerules-dcc-character",
    "StyleGuide/FileRules/DCCSource/02 Prop": "filerules-dcc-prop",
    "StyleGuide/FileRules/UnrealEngine/01 Background": "filerules-ue-background",
    "StyleGuide/FileRules/UnrealEngine/03 Character": "filerules-ue-character",
    "StyleGuide/FileRules/UnrealEngine/04 Cinematic": "filerules-ue-cinematic",
    "StyleGuide/FileRules/UnrealEngine/02 Prop": "filerules-ue-prop",
    "StyleGuide/FileRules/UnrealEngine/05 VFX": "filerules-ue-vfx",
    # 하위 문서 내부에서 사용하는 상대 경로 형식
    "DCCSource/01 Common Rules": "directoryrules-dcc-common",
    "DCCSource/05 Animation": "directoryrules-dcc-animation",
    "DCCSource/02 Background": "directoryrules-dcc-background",
    "DCCSource/04 Character": "directoryrules-dcc-character",
    "DCCSource/03 Prop": "directoryrules-dcc-prop",
    "UnrealEngine/01 Common Rules": "directoryrules-ue-common",
    "UnrealEngine/02 Background": "directoryrules-ue-background",
    "UnrealEngine/04 Character": "directoryrules-ue-character",
    "UnrealEngine/05 Cinematic": "directoryrules-ue-cinematic",
    "UnrealEngine/03 Prop": "directoryrules-ue-prop",
    "UnrealEngine/06 VFX": "directoryrules-ue-vfx",
    # 시네마틱 챕터 basename/별칭 → 슬러그
    "Cinematic": "cinematic",
    "Cinematic Structure": "cinematic-structure",
    "Pipeline Overview": "cinematic-pipeline-overview",
    "Production SOP": "cinematic-production-sop",
    "Frame Timing": "cinematic-frame-timing",
    "Sound Data": "cinematic-sound-data",
    "Cut Lock Procedure": "cinematic-cut-lock",
    "Sequencer Naming and Color": "cinematic-sequencer",
    "Level Composition": "cinematic-level-composition",
    "Layout Pipeline": "cinematic-layout",
    "Animation Pipeline": "cinematic-animation",
    "Motion Capture Pipeline": "cinematic-motion-capture",
    "Camera Pipeline": "cinematic-camera",
    "VFX Pipeline": "cinematic-vfx",
    "Lighting Pipeline": "cinematic-lighting",
    "Render Composite and Post": "cinematic-render-composite",
    "Legacy Migration": "cinematic-legacy",
    "Decision SOP": "cinematic-decision-sop",
    "Campaign Cinematic": "cinematic-campaign",
    "Episode Cinematic": "cinematic-episode",
    "Sequencer Naming": "cinematic-sequencer",
    "Sequencer Color": "cinematic-sequencer",
    "Render Composite Pipeline": "cinematic-render-composite",
    "Sound Color Pipeline": "cinematic-sound-data",
}


def resolve_wikilink(name):
    """Wikilink 대상 문서명을 MkDocs 파일명으로 변환"""
    # 섹션 앵커가 있는 경우 분리
    if "#" in name:
        doc, anchor = name.split("#", 1)
        doc = doc.strip()
        anchor = anchor.strip()
    else:
        doc = name.strip()
        anchor = None

    # 같은 페이지 링크 ([[#섹션명]] 또는 [[#섹션명|표시]])
    if doc == "":
        return f"#{make_anchor(anchor)}" if anchor else ""

    # FILE_MAP 직접 조회
    slug = FILE_MAP.get(doc, None)

    # LINK_ALIASES 조회
    if slug is None:
        slug = LINK_ALIASES.get(doc, None)

    # 숫자 prefix로 시작하는 부분 매칭 시도 (기존 동작 유지)
    if slug is None:
        for key, val in FILE_MAP.items():
            if doc.startswith(key.split()[0]) or key.startswith(doc):
                slug = val
                break

    if slug is None:
        slug = doc.lower().replace(" ", "-").replace("/", "-")

    result = f"{slug}.md"
    if anchor:
        result += f"#{make_anchor(anchor)}"
    return result


def make_anchor(text):
    """MkDocs/Python-Markdown toc 확장의 앵커 생성 규칙과 동일하게 변환"""
    # HTML 태그 제거 (<mark> 등)
    text = re.sub(r"<[^>]+>", "", text)
    # Obsidian 하이라이트 마커 제거 (==text==)
    text = re.sub(r"==([^=]+)==", r"\1", text)
    # 소문자 변환
    text = text.lower()
    # 단어 문자·공백·한글·하이픈 외 제거 (점, 괄호, 슬래시 등)
    text = re.sub(r"[^\w\s\u00c0-\uffff-]", "", text)
    # 공백·언더스코어 → 하이픈
    text = re.sub(r"[\s_]+", "-", text)
    text = text.strip("-")
    return text


def convert_wikilinks(line):
    """[[doc|text]] → [text](doc.md), [[doc]] → [doc](doc.md)"""
    # 이미지 wikilink: ![[file.ext]]
    def replace_img(m):
        filename = m.group(1)
        return f"![{filename}](assets/{filename})"

    line = re.sub(r"!\[\[([^\]]+)\]\]", replace_img, line)

    # 일반 wikilink with display text: [[doc|text]]
    # Markdown 테이블 내 \| 이스케이프로 인한 후행 \ 제거
    def replace_link_display(m):
        target = m.group(1).rstrip("\\")
        display = m.group(2)
        href = resolve_wikilink(target)
        return f"[{display}]({href})"

    line = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", replace_link_display, line)

    # 일반 wikilink: [[doc]]
    def replace_link(m):
        target = m.group(1)
        href = resolve_wikilink(target)
        # 앵커가 있으면 앵커 부분만 표시
        if "#" in target:
            doc, anchor = target.split("#", 1)
            display = f"{doc} - {anchor}" if doc else anchor
        else:
            display = target
        return f"[{display}]({href})"

    line = re.sub(r"\[\[([^\]]+)\]\]", replace_link, line)

    return line


def convert_callouts(content):
    """
    Obsidian callout 구문을 MkDocs admonition 구문으로 변환
    > [!type] title  →  !!! type "title"
    > [!type]- title →  ??? type "title" (collapsible, closed)
    > content         →      content
    """
    lines = content.split("\n")
    result = []
    i = 0

    while i < len(lines):
        line = lines[i]

        # Callout 시작 감지: > [!type] 또는 > [!type]- 또는 > [!type]+
        callout_match = re.match(
            r"^>\s*\[!(\w+)\](-|\+)?\s*(.*)", line
        )

        if callout_match:
            ctype = callout_match.group(1).lower()
            collapsible = callout_match.group(2)
            title = callout_match.group(3).strip()

            # MkDocs admonition 타입 매핑
            type_map = {
                "note": "note",
                "info": "info",
                "warning": "warning",
                "danger": "danger",
                "success": "success",
                "tip": "tip",
                "example": "example",
                "quote": "quote",
            }
            mkdocs_type = type_map.get(ctype, ctype)

            # collapsible 여부
            if collapsible == "-":
                prefix = "???"
            elif collapsible == "+":
                prefix = "???+"
            else:
                prefix = "!!!"

            if title:
                result.append(f'{prefix} {mkdocs_type} "{title}"')
            else:
                result.append(f"{prefix} {mkdocs_type}")

            # 후속 > 라인을 들여쓰기로 변환
            i += 1
            while i < len(lines):
                next_line = lines[i]
                # > 로 시작하는 callout 내용
                if re.match(r"^>\s?", next_line):
                    # 중첩 callout 감지
                    nested_match = re.match(
                        r"^>\s*>\s*\[!(\w+)\](-|\+)?\s*(.*)", next_line
                    )
                    if nested_match:
                        # 중첩 callout은 단순히 들여쓰기로 처리
                        content_line = re.sub(r"^>\s?", "", next_line)
                        result.append(f"    {content_line}")
                    else:
                        content_line = re.sub(r"^>\s?", "", next_line)
                        result.append(f"    {content_line}")
                    i += 1
                else:
                    break
            continue

        # 일반 라인은 wikilink만 변환
        result.append(line)
        i += 1

    return "\n".join(result)


def convert_highlights(content):
    """==text== → **text** (볼드로 대체, admonition 내부에서도 동작)"""
    # pymdownx.mark가 admonition 내부에서 제대로 동작하지 않아 <mark> 태그로 직접 변환
    content = re.sub(r"==((?:(?!==).)+?)==", r"<mark>\1</mark>", content)
    return content


def strip_yaml_frontmatter(content):
    """YAML frontmatter 제거 (MkDocs가 자체 처리)"""
    if content.startswith("---"):
        end = content.find("---", 3)
        if end != -1:
            content = content[end + 3:].lstrip("\n")
    return content


def remove_index_link(content):
    """상단 목차 복귀 링크 제거 (MkDocs nav가 대체)"""
    content = re.sub(
        r">\s*\[\[00 Index\|← 목차로 돌아가기\]\]\s*\n?",
        "",
        content,
    )
    # 변환 후 버전도 제거
    content = re.sub(
        r">\s*\[← 목차로 돌아가기\]\([^)]+\)\s*\n?",
        "",
        content,
    )
    return content


def convert_file(src_path, dst_path):
    """단일 파일 변환"""
    with open(src_path, "r", encoding="utf-8") as f:
        content = f.read()

    content = strip_yaml_frontmatter(content)
    content = remove_index_link(content)
    content = convert_highlights(content)
    content = convert_callouts(content)

    # 줄 단위 변환 (wikilinks)
    lines = content.split("\n")
    converted_lines = []
    in_code_block = False
    for line in lines:
        # 코드 블록 내부는 변환하지 않음
        if line.strip().startswith("```"):
            in_code_block = not in_code_block
        if not in_code_block:
            line = convert_wikilinks(line)
        converted_lines.append(line)

    content = "\n".join(converted_lines)

    with open(dst_path, "w", encoding="utf-8") as f:
        f.write(content)


def main():
    os.makedirs(DOCS_DIR, exist_ok=True)
    os.makedirs(ASSETS_DIR, exist_ok=True)

    # drawio 에셋 복사
    for fname in os.listdir(DRAWIO_DIR):
        if fname.endswith((".svg", ".png")):
            shutil.copy2(os.path.join(DRAWIO_DIR, fname), ASSETS_DIR)
            print(f"  Asset: {fname}")

    # StyleGuide 첨부 이미지 복사
    attachments_dir = os.path.join(STYLE_DIR, "attachments")
    if os.path.isdir(attachments_dir):
        for fname in os.listdir(attachments_dir):
            if fname.lower().endswith((".png", ".jpg", ".jpeg", ".gif", ".webp")):
                shutil.copy2(os.path.join(attachments_dir, fname), ASSETS_DIR)
                print(f"  Attach: {fname}")

    # 마크다운 변환
    converted = 0
    skipped = 0
    for obs_name, slug in FILE_MAP.items():
        src = os.path.join(STYLE_DIR, f"{obs_name}.md")
        dst = os.path.join(DOCS_DIR, f"{slug}.md")
        if os.path.exists(src):
            convert_file(src, dst)
            print(f"  Convert: {obs_name}.md → {slug}.md")
            converted += 1
        else:
            print(f"  Skip (not found): {obs_name}.md")
            skipped += 1

    print(f"\n  Total: {converted} files converted, {skipped} skipped")


if __name__ == "__main__":
    main()
