---
tags: [style-guide, extension]
aliases: ["확장자 규칙"]
roles: [all]
---

# 🏷️ 확장자 규칙

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 모든 작업자
> **내용:** 확장자 규칙, 허용 확장자 표

---

> [!info] 관련 문서
> - [[StyleGuide/FileRules/01 Common Rules]] — 파일명 규칙
> - [[05 Naming Rules]] — 기본 명명법

---

## 1. 모든 확장자는 ==소문자==

> [!warning] 대소문자 구분 주의
> 유닉스 계열(Linux, macOS 등)은 확장자의 대소문자를 구분합니다.
> `file.TXT`와 `file.txt`는 **서로 다른 파일** → 404 File Not Found 오류 발생

이식성과 일관성을 위해 파일명과 확장자를 모두 ==소문자==로 사용하는 것이 전 세계적으로 가장 안전하고 권장되는 방법입니다.

---

## 2. ==허용된 확장자만== 사용

> [!danger] 임의 확장자 변경 금지
> 모든 파일은 파이프라인에서 지정된 확장자를 사용해야 하며, 아티스트 개인의 편의에 따라 확장자를 변경해서는 안 됩니다.
> - 예: 마야 바이너리 `.mb`를 아스키 `.ma`로 임의 변경 금지

**허용된 확장자만 사용하는 이유:**

1. **파이프라인 통일성** — 새로운 인원이 투입되더라도 어떤 포맷을 사용해야 하는지 즉시 알 수 있습니다.
2. **파이프라인 안정성 및 호환성** — 비표준·레거시 확장자는 다른 환경에서 오류를 발생시킬 수 있습니다.
3. **보안 및 리소스 관리** — 실행 파일(`.exe`, `.bat`, `.sh` 등)을 무분별하게 사용하면 악성코드 삽입 리스크가 커집니다.

> [!tip] 권장: VCS에서 허용되지 않은 확장자 차단
> Git, SVN, P4 등에서 `.tmp`, `.bak` 등의 확장자를 Ignore 파일 목록에 추가합니다.

---

## 3. ==이중 확장자== 사용 금지

> [!danger] 보안 위험
> 사용자가 오인하여 실행할 수 있도록 유도하는 피싱 또는 악성코드 공격 기법에 악용될 수 있습니다.
> - `Filename.png.exe` — 확장자 숨김 설정에서 `.png`만 보고 실행
> - `Filename.txt.exe`, `중요문서.pdf.exe`

> [!tip]- 예외: 압축파일 확장자
> 파일을 묶는 기능과 압축하는 기능을 순차적으로 적용했음을 나타내는 표준 방식입니다.
> - `.tar.gz`, `.tar.bz2`

---

## 파일 포맷 정리

| 용도 | 포맷 | 압축 방식 |
|------|------|-----------|
| 압축 파일 | `zip`, `7z` | — |
| 정지 영상 (이미지) | `png` | 무손실 압축 |
| 합성에 사용되는 이미지 | `exr` | HDR 무손실 압축 |
| 오디오 파일 | `wav` | 무손실 무압축 |
| 벡터 이미지 | `svg`, `ai` | 무손실 무압축 |
| 비트맵 | `png`, `psd` | — |
| 동영상 코덱 | `H264`, `VP9-Profile 4` | — |

---

## 5. 환경 매핑 대조표

> [!info] 이 섹션의 목적
> Weaver 표준 디렉토리·파일 규약과 주요 엔진·DCC 도구의 기본값을 대조합니다. Weaver를 외부 스튜디오가 도입할 때 "어떤 환경의 기본값을 덮어써야 하는가"의 참고 지도입니다.

### 5.1 엔진 디렉토리 대응

| Weaver 표준 (단수형) | Unreal Engine | Unity | Godot |
|---------------------|---------------|-------|-------|
| `Character/` | `Characters/` (기본) | `Characters/` 또는 `Prefabs/` | `characters/` (소문자 관례) |
| `Prop/` | `Props/` | `Props/` | `props/` |
| `Background/` | `Environments/` | `Environments/` | `environments/` |
| `VFX/` | `VFX/`, `Effects/` | `Effects/`, `VFX/` | `effects/` |
| `Material/` | `Materials/` | `Materials/` | `materials/` |
| `Mesh/` | `Meshes/` | `Models/` | `meshes/` |
| `Texture/` | `Textures/` | `Textures/` | `textures/` |
| `Animation/` | `Animations/` | `Animations/` | `animations/` |
| `Map/` (레벨) | `Maps/` 또는 `Levels/` | `Scenes/` | `scenes/` |
| `Sequence/` | `Sequences/` | (해당 없음) | `animations/` |

> [!warning] UE 기본 템플릿 덮어쓰기
> UE의 `Characters/`, `Materials/` 같은 **복수형 기본 템플릿**은 Weaver 규약(단수형)에 맞춰 ==수정합니다==. 신규 프로젝트 생성 직후 해당 디렉토리들을 rename 또는 재생성합니다.

### 5.2 DCC 구조 대응

| Weaver 표준 | Maya | Blender | Houdini |
|------------|------|---------|---------|
| Discipline 디렉토리 (`Modeling/`, `Rigging/`, `Surfacing/`, `Layout/`) | 스튜디오 자율 — 프로젝트 루트 하위 | `.blend` 내부 Collection 또는 파일시스템 | 네트워크 컨텍스트 또는 파일시스템 |
| `Publish/` | 자율 | 자율 | 자율 |
| `Revision/` | 자율 | 자율 | 자율 |
| 작업 파일 루트 | Workspace 선택자 (`workspace.mel`) | 경로 자유 | `$HIP` |
| 네이티브 포맷 | `.ma`, `.mb` | `.blend` | `.hip`, `.hipnc` |
| 교환 포맷 | `.fbx`, `.abc`, USD | `.fbx`, `.abc`, USD | `.fbx`, `.abc`, USD |

> [!note] Discipline 디렉토리의 자율성
> Maya·Blender·Houdini 모두 **Discipline 디렉토리 구조를 강제하지 않습니다**. 스튜디오가 정의하는 구조를 그대로 Weaver 규약으로 채택할 수 있습니다. 엔진(UE)과 달리 덮어쓸 기본값이 없습니다.

### 5.3 파일 포맷 대응

| 용도 | Weaver 표준 | UE 임포트 기본 | Maya | Blender |
|------|------------|----------------|------|---------|
| 메시 교환 | `.fbx`, `.abc` | `.fbx` | `.ma`, `.mb`, `.fbx`, `.abc` | `.blend`, `.fbx`, `.abc` |
| 캐시 (애니메이션) | `.abc` | `.abc` | `.abc` | `.abc` |
| 텍스처 | `.png`, `.exr` | `.png`, `.tga`, `.exr` | `.png`, `.tga`, `.exr` | `.png`, `.exr` |
| HDR | `.exr` | `.exr`, `.hdr` | `.exr`, `.hdr` | `.exr`, `.hdr` |
| 정적 렌더 | `.png`, `.exr` | `.png`, `.exr` | `.png`, `.exr` | `.png`, `.exr` |
| 비디오 | `H.264`, `VP9` | `.mp4` | `.mov`, `.mp4` | `.mp4`, `.mov` |

> [!warning] 크로스 DCC 이식 시 주의
> `.mb`(Maya 바이너리), `.blend`(Blender) 같은 **DCC 네이티브 포맷은 다른 DCC에서 열리지 않습니다**. 크로스 DCC 파이프라인에서는 `.fbx`, `.abc`, USD를 교환 포맷으로 우선합니다.

### 5.4 인코딩·구분자 규약

| 항목 | Weaver 규약 | 비고 |
|------|------------|------|
| 문자 인코딩 | UTF-8 (BOM 없음) | 문서·스크립트·메타 모두 |
| 파일명 구분자 | `_` (언더스코어) | 하이픈·공백 금지 ([[05 Naming Rules#하이픈(`-`) 사용 금지]]) |
| 경로 구분자 | `/` (포워드 슬래시) | 문서·스크립트 내 표기. 윈도우 환경에서도 가급적 통일 |
| 줄바꿈 (문서) | LF 권장 | CRLF도 허용하나 리포지토리 `.gitattributes` 로 통일 |
| 파일명 금지 문자 | `\ : * ? " < > \|` 및 제어 문자 | OS별 호환성 |

> [!tip] 리포지토리 `.gitattributes` 예시
> ```
> * text=auto eol=lf
> *.{md,yml,yaml,json} text eol=lf
> *.{png,jpg,exr,fbx,abc,mb,ma,blend,hip} binary
> ```
