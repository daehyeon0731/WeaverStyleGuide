---
tags: [style-guide, directory]
aliases: ["디렉토리 규칙"]
roles: [all]
---

# 📁 디렉토리 공통 규칙

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 모든 작업자
> **내용:** 디렉토리 명명의 공통 규칙, 서버 구조 개요, 서버-언리얼 엔진 호환성
> **목표:** 경로를 보는 것만으로 에셋의 위치와 맥락을 파악할 수 있게 한다

---

> [!info] 관련 문서
> - [[05 Naming Rules]] — 기본 명명법 (PascalCase, 금지사항)
> - [[StyleGuide/FileRules/01 Common Rules]] — 파일명 규칙
> - [[12 Server Management]] — 서버 역할 및 에셋 흐름 상세

> [!info] 에셋 카테고리별 디렉토리 구조
> | DCC | 언리얼 엔진 |
> |-----|------------|
> | [[DirectoryRules/DCCSource/02 Background\|배경]] | [[DirectoryRules/UnrealEngine/02 Background\|배경]] |
> | [[DirectoryRules/DCCSource/03 Prop\|프랍]] | [[DirectoryRules/UnrealEngine/03 Prop\|프랍]] |
> | [[DirectoryRules/DCCSource/04 Character\|캐릭터]] | [[DirectoryRules/UnrealEngine/04 Character\|캐릭터]] |
> | [[DirectoryRules/DCCSource/05 Animation\|애니메이션]] | [[DirectoryRules/UnrealEngine/05 Cinematic\|시네마틱]] |
> | | [[DirectoryRules/UnrealEngine/06 VFX\|VFX]] |

---

> [!note] 기본 명명법
> 디렉토리 이름은 [[05 Naming Rules]]의 기본 명명법(PascalCase, 허용 문자, 금지사항)을 따릅니다.

---

## 1. 서버 구조 개요

### 1.1 합집합/부분집합 모델

> [!quote] 핵심 원칙
> ==총괄서버는 합집합==입니다. 프로젝트의 모든 디렉토리를 포함하며, 다른 서버는 총괄서버의 ==부분집합==입니다.

| 서버 | 역할 | 포함 범위 |
|------|------|----------|
| 총괄서버 (General) | 모든 디렉토리의 합집합 | Planning, Scenario, Storyboard, Animatic, Artwork, Asset, Animation, MotionCapture, Sound, MediaSource, EditSource |
| 작업자서버 (Worker) | DCC 작업자의 로컬 머신과 동일 구조 (SVN 워킹 카피) | Asset, ConceptArt, Animation |
| 라이브러리서버 (Library) | 언리얼 엔진 프로젝트 2종 + 소스 디렉토리 | BackgroundVFX, CharacterProp |
| 벨리데이션서버 (VDS) | 사내 모든 프로젝트를 관장하는 검증 서버 | ProjectName 단위로 분리 |

> [!question] 확정 예정 — 작업자서버의 `MotionCapture/`·`Sound/` 포함 여부
> 총괄서버는 합집합이므로 `MotionCapture/`·`Sound/`를 반드시 포함합니다. 그러나 ==작업자서버(부분집합)가 이 둘을 포함하는지==는 미확정입니다. 모캡 클린업 작업이 작업자서버에서 이루어진다면 `MotionCapture/`가 필요하고, 컷 WAV가 외부 납품물이라면 `Sound/`는 총괄서버 전용일 수 있습니다.

### 1.2 총괄서버 전체 트리

```
Weaver/                                          ← DCC 서버: 시네마틱 컷 소스는 WeaverCinematic/ 루트 아래 디시플린 축으로 분기
├── Planning/
├── Scenario/
├── Storyboard/
├── Animatic/
├── Artwork/
│   ├── Reference/
│   └── ConceptArt/
├── Asset/                                       ← 분류학 트리
├── WeaverCinematic/                             ← 시네마틱 컷 소스 공통 루트 (그 아래를 디시플린 축으로 분기)
│   ├── Animation/                               ← 정체성 트리
│   │   └── EP07/S08/                                시리즈 (캠페인은 PreDebut/ShortForm/CT01/S01/)
│   │       ├── Publish/v003/                            (씬 범위 — 씬에 직접)
│   │       ├── Revision/v001/
│   │       └── C0010/                                   (컷 범위)
│   │           ├── Publish/v003/
│   │           └── Revision/v001/
│   ├── MotionCapture/                           ← 정체성 트리 (Animation/과 동일 원리)
│   │   └── EP07/S08/
│   │       ├── Publish/v003/                            (씬 범위)
│   │       └── C0010/Publish/v003/                      (컷 범위)
│   └── Sound/                                   ← 정체성 트리 (콘텐츠 직속 평면 유지 + Publish/Revision)
│       ├── EP07/                                    시리즈: 에피소드 직속 평면
│       │   ├── WEVR_EP07_S08_C0010.wav
│       │   ├── Publish/v002/
│       │   └── Revision/v001/
│       └── PreDebut/ShortForm/CT01/                 캠페인: 콘텐츠 직속 평면
│           ├── WEVR_PreDebut_SHF_CT01_S01_C0010.wav
│           ├── Publish/v002/
│           └── Revision/v001/
├── MediaSource/
└── EditSource/
```

> [!note] 아트웍 하위 구조
> `Artwork/` 아래 `ArtReference/`가 아닌 ==`Reference/`==를 사용합니다. [[#8. 하위 디렉토리는 ==상위 디렉토리의 이름을 재사용하지 않습니다==|상위 이름 재사용 금지 규칙]]에 따릅니다.

> [!note] 정체성 트리 3종과 분류학 트리 1종
> 시네마틱 컷 소스 디시플린 중 ==`Animation/`·`MotionCapture/`·`Sound/` 3종은 정체성 트리==입니다 — 하위 계층이 캠페인·시리즈의 토큰(`EP07`·`S08`·`C0010`, `PreDebut/ShortForm/CT01/S01/`)으로 이어집니다. 반면 ==`Asset/`은 분류학 트리==로, 하위가 Fullname 분류(`Character/Daehyeon/Basic/`)로 이어집니다. 두 트리의 정의와 근거는 [[#6. 가능한 축약하지 않고 ==Fullname== 사용|§6 두 트리 원칙]]을 참조하세요.
>
> **퍼블리시 계층 = 적용 범위**
> ==퍼블리시 계층은 데이터의 적용 범위가 결정합니다.==
>
> | 적용 범위 | 경로 |
> |-----------|------|
> | 씬 전체에 적용 | `{Discipline}/{콘텐츠 식별 구간}/{S}/Publish\|Revision/v###/` |
> | 컷에만 적용 | `{Discipline}/{콘텐츠 식별 구간}/{S}/{C}/Publish\|Revision/v###/` |
>
> `Animation/`·`MotionCapture/` 양쪽에 동일하게 적용됩니다. DCC에서는 디시플린이 `WeaverCinematic/` 루트 바로 아래에서 갈라지므로 ==씬·컷 아래에 `Publish`/`Revision`이 직접 붙습니다== — 컷 하위 `Animation/` 디시플린 폴더는 존재하지 않습니다 ([[#8. 하위 디렉토리는 ==상위 디렉토리의 이름을 재사용하지 않습니다==|§8]] 참조). 언리얼 엔진 쪽 대응은 [[#2. 서버-언리얼 엔진 디렉토리 호환성|§2]]를 참조하세요.

> [!note] `Sound/`는 평면 배치를 유지하되 Publish/Revision을 가집니다
> 컷 WAV는 ==컷 목록을 정의하는 입력==이므로 컷 계층보다 먼저 존재해야 합니다. 따라서 씬·컷 계층을 그대로 따르지 않고 ==콘텐츠 식별 구간 직속 평면 배치==를 유지합니다. 다만 이는 "Publish 없는 예외"가 아니라 ==평면 배치를 유지한 채 Publish/Revision을 그대로 가지는== 형태입니다(구 "Publish 없는 예외" 폐기). `Sound/`는 `WeaverCinematic/` 루트 아래 시네마틱 컷 소스 디시플린의 하나이며, 컷 WAV는 여전히 컷 존재 SSOT입니다 ([[Pipeline Overview]]).

> [!question] 확정 예정 — `Sound/` ↔ `MediaSource/` ↔ `EditSource/` 소관 경계
> `Sound/`는 ==컷 WAV(빌드 입력) 전담==으로 신설되었습니다. 그러나 기존 `MediaSource/`·`EditSource/`와의 소관 경계는 ==미확정==입니다 — 음악·앰비언스·폴리·믹스 마스터 등 컷 WAV가 아닌 오디오 자산이 셋 중 어디에 속하는지 정해지지 않았습니다. [[12 Server Management#3.1 총괄 서버 (General Server)|12 서버 관리 §3.1]]의 "음악·사운드" 항목과도 겹칩니다.

### 1.3 서버 간 구조 동일성

> [!quote] 핵심 원칙
> 총괄서버, 작업자서버, 라이브러리서버, 벨리데이션서버는 ==거의 동일한 Depth와 디렉토리 이름==을 유지합니다. 서버 간 에셋 이동 시 혼선을 방지하고, 파이프라인 자동화 스크립트의 경로 파싱을 일관되게 합니다.

### 1.4 라이브러리서버 프로젝트 2분할

라이브러리서버는 ==두 개의 언리얼 프로젝트==로 구성됩니다.

| 프로젝트 | 포함 에셋 | 이유 |
|---------|----------|------|
| ==BackgroundVFX== | Background + 환경 VFX (불, 비, 안개 등) | 환경 요소끼리 묶어 참조 관계 유지 |
| ==CharacterProp== | Character + Prop + 캐릭터/프랍 VFX | 오브젝트 단위 에셋 + 관련 VFX 묶음 |

각 프로젝트는 자체 `Core/`를 보유합니다 — 마스터 머티리얼, 블루프린트 부모 클래스, DataTable의 성격이 두 프로젝트 간에 다르기 때문입니다.

### 1.5 벨리데이션서버 구조

VDS는 하나의 프로젝트가 아닌 ==사내 모든 프로젝트를 관장==하므로, 최상위에 프로젝트 단위 디렉토리가 위치합니다.

```
VDS/
├── Weaver/
│   ├── Asset/
│   │   ├── Character/
│   │   ├── Prop/
│   │   └── Background/
│   ├── Animation/
│   │   └── EP07/S08/C0010/
│   │       ├── Publish/v003/
│   │       └── Revision/v001/
│   └── Outsourcing/
│       └── StudioA/
│           ├── Character/
│           │   └── Daehyeon/Basic/
│           └── Prop/
│               └── Pizza/
└── Fennel/
    └── ...
```

> [!note] Outsourcing 구조 원칙
> `Outsourcing/` 하위는 ==외주사명 → 에셋 카테고리 → 에셋명== 순으로 구성합니다.
> - **외주사명 우선**: 납품 단위가 외주사 단위이므로 외주사명이 최상위에 위치합니다.
> - **임시 보관 성격**: 검증 통과 후 `Asset/`으로 이동하며, 이동 후에는 외주사 구분이 사라집니다.
> - **프로젝트명 생략**: VDS 최상위에 이미 ProjectName이 있으므로 중복하지 않습니다.

---

## 2. 서버-언리얼 엔진 디렉토리 호환성

서버(DCC)와 언리얼 엔진 프로젝트는 ==에셋 카테고리 이하의 Depth가 동일==합니다. 에셋 이동 시 경로 변환이 단순해지고, 파이프라인 스크립트가 동일한 파싱 로직을 사용할 수 있습니다.

```
서버 (DCC)                               언리얼 엔진 (Content)
─────────────────────                    ─────────────────────
Weaver/                                  Content/Weaver/
└── Asset/                               └── Asset/
    └── Character/        ── 동일 ──          └── Character/
        └── Daehyeon/     ── 동일 ──              └── Daehyeon/
            └── Basic/    ── 동일 ──                  └── Basic/
                ├── Modeling/                             ├── Rig/
                ├── Rigging/      DCC Discipline          ├── Animation/    UE 에셋 타입
                └── Surfacing/                            ├── Material/
                                                          └── Texture/
```

> [!note] Depth 동일 구간
> `Asset/ > AssetCategory/ > AssetName/ > AssetVariation/`까지는 서버와 언리얼 엔진이 ==완전히 동일==합니다. Variation 이하에서 DCC는 ==Discipline== 단위(`Modeling/`, `Rigging/`, `Surfacing/`), 언리얼은 ==에셋 타입== 단위(`Rig/`, `Material/`, `Texture/`)로 분기합니다.

> [!note] 동일성을 유지하는 이유
> 1. **에셋 이동 자동화** — DCC에서 퍼블리시된 파일을 언리얼 프로젝트로 옮길 때, 경로의 상위 4단계(`Asset/Category/Name/Variation/`)가 동일하므로 스크립트가 목적지를 자동으로 결정할 수 있습니다.
> 2. **경로 파싱 일관성** — `split('/')` 후 동일한 인덱스에서 같은 정보(카테고리, 에셋명, Variation)를 추출할 수 있습니다.
> 3. **서버 간 이동** — 작업자서버 → 총괄서버 → VDS 이동 시에도 같은 원리가 적용됩니다.

### 시네마틱 대역의 대조

==에셋 대역과 마찬가지로, 시네마틱 대역에서도 서버와 언리얼 엔진은 같은 `{프로젝트}Cinematic/` 루트를 공유하되 그 아래 분기 축만 다릅니다==.

> [!quote] 핵심 명제
> ==DCC·언리얼 엔진 모두 `{프로젝트}Cinematic/` 루트로 시작하며, 그 아래에서 DCC는 디시플린 축(`Animation/`이 루트 바로 아래), 언리얼 엔진은 콘텐츠/에셋 축(씬·컷 아래에 `Animation/`)으로 분기합니다.==

```
서버 (DCC) — WeaverCinematic/ 루트, 그 아래 디시플린 축으로 분기
─────────────────────────────────────────────
Weaver/
└── WeaverCinematic/                      ← 시네마틱 공통 루트
    └── Animation/                        ← Discipline 축
        └── PreDebut/ShortForm/CT01/S01/
            ├── Publish/v003/                 (씬 범위)
            └── C0010/
                ├── Publish/v003/             (컷 범위)
                └── Revision/v001/

언리얼 엔진 (Content) — 씬·컷 아래에 Animation/
─────────────────────────────────────────────
Content/
└── WeaverCinematic/
    └── PreDebut/ShortForm/CT01/S01/
        ├── MSEQ_WEVR_PreDebut_SHF_CT01_S01
        ├── Animation/                        (씬 범위)
        └── C0010/
            ├── CSEQ_WEVR_PreDebut_SHF_CT01_S01_C0010
            └── Animation/                    (컷 범위)
```

> [!note] 에셋 대역과 같은 계보
> 이 대조는 새로운 예외가 아니라 위 에셋 대조와 ==같은 원리의 반복==입니다.
>
> | 대역 | DCC의 분기 축 | 언리얼 엔진의 분기 축 |
> |------|--------------|---------------------|
> | 에셋 (Variation 이하) | ==Discipline== (`Modeling/`, `Rigging/`, `Surfacing/`) | ==에셋 타입== (`Rig/`, `Material/`, `Texture/`) |
> | 시네마틱 (컷 이하) | ==Discipline== — 단, 이미 `WeaverCinematic/` 루트 바로 아래에서 디시플린 분기가 끝났으므로 `Publish`/`Revision`이 직접 붙음 | ==에셋 타입== (`Animation/`) |
>
> 양쪽 모두 ==DCC는 "누가 만들었는가"(작업 행위), 언리얼은 "무엇인가"(데이터 타입)==로 분기합니다. 시네마틱에서 DCC의 디시플린 분기가 `WeaverCinematic/` 루트 바로 아래로 올라간 이유는, 시네마틱 계층(`{Campaign}/{Category}/{CT##}/{S}/{C}/`)이 ==정체성 트리==여서 어느 디시플린에서든 동일한 좌표를 재사용하기 때문입니다 ([[#6. 가능한 축약하지 않고 ==Fullname== 사용|§6 두 트리 원칙]]).

> [!note] 언리얼 엔진에는 `MotionCapture/`·`Sound/`가 생기지 않습니다
> 언리얼 엔진 프로젝트에는 ==시네마틱·에셋 2종만== 존재합니다. 모캡 데이터가 시네마틱에 쓰이면 DCC에서 정리를 거쳐 ==애니메이션으로 반입==되므로, `MotionCapture/` 디렉토리는 언리얼 쪽에 대응물이 없습니다. 컷 WAV 역시 서버측 빌드 입력이며 언리얼에서는 Sound Wave 에셋으로 임포트됩니다 ([[Pipeline Overview]]).

> [!note] `{프로젝트}Cinematic/`은 DCC·언리얼 엔진 공통 루트
> ==`WeaverCinematic/`은 DCC 서버와 언리얼 엔진 프로젝트 양쪽에 존재하는 공통 루트==입니다 (DCC는 `Weaver/WeaverCinematic/`, 언리얼은 `Content/WeaverCinematic/`). 루트는 통일하되, 그 아래에서 DCC는 디시플린 축(`Animation/`·`MotionCapture/`·`Sound/`)으로, 언리얼 엔진은 콘텐츠/에셋 축으로 분기합니다.

> [!question] 확정 예정 — 언리얼 `Content/` 하위 프로젝트명 계층
> 본 절의 두 대조도가 ==서로 다른 언리얼 루트를 씁니다== — 에셋 대역은 `Content/Weaver/Asset/`(프로젝트명 계층 ==있음==), 시네마틱 대역은 `Content/WeaverCinematic/`(==없음==). 볼트의 다른 문서들도 시네마틱은 `Content/WeaverCinematic/`으로 통일되어 있어 ==에셋 대역만 프로젝트명을 한 겹 더 두는== 상태입니다.
> T64 이전부터 존재하던 불일치이며, 어느 쪽으로 통일할지 미확정입니다. 자동화 스크립트의 경로 파싱(`§2` "동일성을 유지하는 이유" 2번)에 직접 영향을 줍니다.

---

## 3. 디렉토리 카테고리 우선순위

> [!note] 디렉토리 카테고리 우선순위
> `ProjectName > Asset > AssetType > AssetName > AssetVariation > Discipline > Publish|Revision`
>
> - `Discipline`: 작업 행위 단위 — `Modeling/`, `Rigging/`, `Surfacing/`, `Layout/`
> - `Publish/` → `v003/` (승인본, 불변·가산). `Revision/` → `v001/` (리뷰 제출, 전체 이력 보존)
> - `Publish/`와 `Revision/`은 같은 번호 공간: `Revision/v003/` 승인 → `Publish/v003/` 생성 (소문자 3자리, +1 증가)
> - 상세 체계는 [[StyleGuide/DirectoryRules/DCCSource/01 Common Rules|DCCSource — Common Rules]] 섹션 3 참조

> [!success]- 적합
> - 일반: `Weaver\Asset\Background\Home\Basic\StaticMesh\...`
> - 언리얼: `game\Weaver\Asset\Background\...`

> [!danger]- 부적합
> - `game\Asset\Weaver\Background\...` (Asset이 ProjectName보다 앞)
> - `game\Weaver\Background\...` (Asset 레벨 누락)

---

## 4. =="Directory"== 용어 사용

| 용어 | 정의 |
|------|------|
| **Directory** | OS의 File System에서 File을 구성하고 관리하는 ==논리적 단위== |
| **Folder** | Directory를 시각적으로 표현하는 GUI 요소 |

> [!note] 코드 작성 시 반드시 **"Directory"**만 사용합니다.

> [!danger]- 부적합 예시
> - `directory_folder_path file`
> - `file_directory_folder_path`

> 스타일 가이드 문서를 포함한 모든 곳에서 ==**"Directory"**만== 사용합니다.

---

## 5. ==기능적 분류== 원칙

[[05 Naming Rules#단수형 이름 사용]]의 공통 원칙을 따릅니다. 근거, 업계 레퍼런스, 예외 조건은 해당 문서를 참조하세요.

> [!note] 핵심
> 디렉토리 이름은 기능적 분류를 명확히 전달해야 합니다. ==가독성이 문법적 일관성보다 우선==합니다.
> - 카테고리 명사: `Material/`, `Texture/`, `Animation/`
> - 작업 행위 (동명사): `Modeling/`, `Rigging/`, `Surfacing/` — Discipline 디렉토리에 사용

> [!danger]- 부적합 예시
> `📁Assets`, `📁Maps`, `📁StaticMeshs`, `📁Materials`, `📁Textures`

---

## 6. 가능한 축약하지 않고 ==Fullname== 사용

**사용하는 이유:**
1. 구체적인 디렉토리 이름이 더 가독성이 좋습니다.
2. Fullname을 사용하여 디렉토리 이름에서 ==모호성을 차단==합니다.
3. 로그 확인 시 해당 경로가 어떤 데이터를 담고 있는지 직관적으로 파악할 수 있습니다.

> [!tip]- 예외
> - 이름 자체가 축약어이지만 풀네임이 더 난해한 경우: `HDRI`
> - 축약어 자체가 고유명사인 경우: `IES`
> - 시네마틱 구분자: `EP01`, `S01`, `C0010`, `CT01` (아래 "두 트리 원칙" 참조)
> - 버전/리비전 카운터: `v003`, `v001` (소문자 — 콘텐츠 PascalCase와 시각적 구분)

> [!note] 두 트리 원칙 — 분류학 트리와 정체성 트리
> 볼트의 디렉토리는 목적이 다른 ==두 가지 트리==로 나뉘며, Fullname 규칙의 적용이 다릅니다.
>
> | 트리 | 기준 디렉토리 | 디렉토리 이름 | 목적 | 예 |
> |------|----------------|--------------|------|-----|
> | ==분류학 트리== (에셋) | `Asset/` | ==Fullname== 분류 | 사람의 탐색 | `Asset/Character/Daehyeon/Basic/` |
> | ==정체성 트리== (시네마틱) | `Animation/`·`MotionCapture/`·`Sound/` | ==토큰 그 자체== | 경로가 곧 주소 — 파일명 토큰과 1:1 | `EP07/S08/C0010/`, `PreDebut/ShortForm/CT01/S01/` |
>
> 어느 디시플린이 어느 트리에 속하는지는 [[#1.2 총괄서버 전체 트리|§1.2 총괄서버 전체 트리]]에서 확인할 수 있습니다.
>
> 정체성 트리에서는 경로의 각 계층이 파일명의 정체성 토큰 하나와 1:1로 대응합니다 (`AS_EP07_S08_C0010_...` ↔ `EP07/S08/C0010/`, `AS_PreDebut_SHF_CT01_S01_C0010_...` ↔ `PreDebut/ShortForm/CT01/S01/C0010/` — 카테고리 풀네임 `ShortForm/`는 파일명에서 3자 약자 `SHF`로 대응). 따라서 시네마틱 트리의 토큰형 디렉토리명은 Fullname 규칙의 위반이 아니라 ==의도된 별도 레짐==입니다. 경계는 ==시네마틱 컷 소스 디시플린 디렉토리==입니다 — DCC 서버에서 `WeaverCinematic/` 아래 `Animation/`·`MotionCapture/`·`Sound/` 하위가 정체성 트리이고, `Asset/` 하위가 분류학 트리입니다. UE 프로젝트에서는 `Content/WeaverCinematic/` 하위가 정체성 트리, `Content/Asset/` 하위가 분류학 트리입니다. 이름형 컨테이너는 ==캠페인 코드네임(`PreDebut/`) + 콘텐츠 카테고리 풀네임(`ShortForm/`)== 구간입니다 — 시리즈의 이름형 컨테이너가 프로젝트 루트(시즌) 그 자체이듯, 캠페인에서는 이 두 계층이 이름형 컨테이너입니다. 경로 문법은 [[05 Naming Rules#부록: 형식 문법 (EBNF)|05 EBNF 부록]] 참조.

---

## 7. 최상위 디렉토리는 ==ProjectName== 사용

프로젝트에 따른 작업 구역을 명확하게 나누어 작업 충돌을 방지합니다.

---

## 8. 하위 디렉토리는 ==상위 디렉토리의 이름을 재사용하지 않습니다==

> [!success]- 적합
> `📁Asset/Character/Daehyeon/Basic/Face`

> [!danger]- 부적합
> - `📁Asset/Character/Daehyeon/DaehyeonBasic/BasicFace` (중복 사용)
> - `📁WeaverCinematic/Animation/EP07/S08/C0010/Animation` (디시플린 이름 재등장) — ==`WeaverCinematic/` 루트 아래 디시플린 분기로 해소==되었습니다. 디시플린이 `WeaverCinematic/` 루트 바로 아래에서 갈라지므로 컷 아래에는 `Publish`/`Revision`이 직접 붙습니다 ([[#1.2 총괄서버 전체 트리|§1.2]]).

**재사용하지 않는 이유:**
1. **정보의 중복**: 디렉토리의 경로는 상위 디렉토리의 맥락을 이미 내포하고 있습니다.
2. **경로 문자열 처리 간소화**: 중복이 없으면 경로 문자열을 더 빠르고 정확하게 조작할 수 있습니다.
3. **명확한 역할 부여**: 각 디렉토리는 상위보다 더 구체적인 하위 카테고리를 담당해야 합니다.

> [!note] 이 규칙의 정확한 범위 — 층위 불변식
> 금지 대상은 직계 계층 간 ==동일 문자열의 재등장==입니다 (부분 포함: `Daehyeon/DaehyeonBasic`). 풀네임↔코드처럼 ==층위가 다른 표현==(`ShortForm/` 디렉토리 ↔ 파일명 `SHF` 토큰)은 재사용이 아니라 ==이중화==입니다.
>
> 이 규칙의 본질은 다음 층위 불변식입니다:
> - ==디렉토리는 무상속== — 각 계층은 자기 축의 값만 말합니다. 정체성 트리의 모든 디렉토리는 자기 축 마커+번호이며(`EP07`·`S08`·`C0010`·`v003`·`CT01`), 어느 것도 부모의 맥락을 이름에 담지 않습니다.
> - ==상속은 파일명의 전담 업무== — 파일명은 조상 토큰을 의도적으로 상속합니다 (`EP07/` 안의 `WEVR_EP07_S08_C0010.wav`, `ShortForm/CT01/` 안의 `AS_PreDebut_SHF_CT01_...`). 이 중복은 낭비가 아니라 ==검증 가능한 이중화==로, VDS의 경로↔파일명 대조 검증이 성립하는 전제입니다.
>
> [[#9. ==Project Code==를 사용하지 않습니다|§9]]("디렉토리는 구조, 파일명은 식별")와 같은 원리의 두 표현입니다.

---

## 9. ==Project Code==를 사용하지 않습니다

> [!note] 역할 분리 원칙
> 디렉토리는 **가독성과 구조**를 담당하고, 파일명은 **고유한 식별**을 담당합니다.

> [!danger]- 부적합
> - `📁WEVR`, `📁FNLP`

---

## 10. 숫자 접두사 사용 금지

> [!danger] 숫자 접두사 사용 금지
> - 서수로 워크플로우의 순서나 선행성을 나타내면, 중간에 워크플로우가 추가될 때 뒤의 모든 번호를 수정해야 하는 막대한 이터레이션이 발생합니다.
> - 컷마다, 경우에 따라 워크플로우의 선행성이 달라지기도 하므로, 숫자로 명확하게 워크플로우 순서를 나누는 데 한계가 있습니다.
> - 일부 스크립트 언어에서 숫자로 시작하는 변수를 사용할 때 구문오류가 발생할 수 있습니다.

> [!danger]- 부적합 예시
> - `📁01_Artwork` → `📁02_Storyboard` → `📁03_Asset` (중간에 단계 추가 시 03 이후 전부 변경)
> - `📁01_Modeling` → `📁02_Rigging` → `📁03_Surfacing` (프랍은 리깅 없이 서피싱이 먼저일 수 있음)

---

## 11. =="Final"== 등 의사결정어 디렉토리명 사용 금지

> [!danger] 의사결정어 금지
> `Final`, `Done`, `Approved` 등 ==의사결정 상태를 나타내는 단어==는 디렉토리명으로 사용하지 않습니다.
> - 디렉토리는 ==카테고리와 구조==를 담당합니다. 의사결정 상태는 디렉토리가 아닌 파이프라인 시스템이 관리해야 합니다 ([[#9. ==Project Code==를 사용하지 않습니다|역할 분리 원칙]] 참조).
> - 작업 과정에서 "최종"은 반복적으로 변경되므로, 디렉토리명에 사용하면 구조가 불안정해집니다.

> [!note] 렌더링 드라이브에도 `Final/`을 두지 않습니다
> 파이널은 디렉토리가 아니라 그 디시플린의 ==`Publish/`==로, 컨펌은 `Revision/` 등록으로 정해집니다. 예전 렌더 드라이브의 `Final/`(유일한 예외)과 `Confirm/` · `Sync/`는 없앴습니다 ([[17 Render Guide]] §6).

---

## 12. `_` 접두사 임의 디렉토리

> [!info] 허용하지만 ==Archive·형상관리 시 일괄 삭제==
> - `_`(언더바) 접두어 사용은 IT, 개발, 3D/VFX 파이프라인 전반에서 매우 일반적인 관례입니다.
> - 언더바 디렉토리는 작업자가 관리하되, 형상관리에서 제외됩니다.
> - Archive는 보존 가치가 있는 최종 결과물을 저장하는 과정이므로, `_` 접두사 디렉토리는 임의 성격을 가지며 최종 작업물이 아닙니다.

---

## 13. `__` (언더바 두 개 이상) 사용 금지

> [!danger] `__` 사용 금지
> 많은 소프트웨어와 라이브러리가 `__`를 사용하여 내부적인 환경 설정이나 메타데이터를 관리합니다(`__pycache__`, `__init__.py` 등). `__`로 시작하는 디렉토리는 소프트웨어 기능에 필수적인 구조적 요소일 가능성이 높으며, Archive 및 형상관리 과정에서 무조건 반영됩니다.

---

## 14. ==AssetVariation== 규칙

### 14.1 Basic이란

==`Basic`==은 에셋의 ==기본 형태==를 나타내는 기본 Variation입니다. 모든 에셋은 반드시 하나의 `Basic/` Variation을 가집니다.

| 개념 | 설명 |
|------|------|
| **정의** | 에셋의 원형(Original). 추가 Variation이 없더라도 항상 존재 |
| **위치** | `AssetName/Basic/` — 항상 첫 번째 Variation 디렉토리 |
| **역할** | 다른 Variation의 ==기준점==. Christmas, Damaged 등은 Basic을 기반으로 조형이 변경된 파생 |

> [!example]- 예시
> ```
> Asset/Background/Home/
> ├── Basic/           ← 기본 형태 (항상 존재)
> ├── Christmas/       ← 크리스마스 장식이 추가된 조형 변경
> └── Damaged/         ← 파괴된 상태의 조형 변경
>
> Asset/Character/Daehyeon/
> ├── Basic/           ← 기본 의상
> └── Suit/            ← 정장 의상 (메시 자체가 다름)
> ```

### 14.2 Variation 디렉토리 생성 기준

> [!note] Variation 디렉토리 생성 기준
> ==조형이나 배경 레이아웃 자체가 변경==되었을 때만 Variation 디렉토리를 생성합니다.

| 변경 유형 | 처리 방식 | 예시 |
|-----------|-----------|------|
| 조형/레이아웃 변경 | Variation ==디렉토리== 생성 | `Home/Basic/`, `Home/Christmas/` |
| 텍스처/머티리얼만 변경 | ==에셋명==에 Variation 포함 | `Apple_Basic_Red`, `Apple_Basic_Green` |

### 14.3 텍스처/머티리얼 변경은 에셋명으로 구분하는 이유

텍스처나 머티리얼만 다른 에셋을 별도 Variation 디렉토리로 분리하지 않는 이유:

1. **메시 중복 방지** — 동일한 StaticMesh/SkeletalMesh를 여러 디렉토리에 복제하면 용량이 낭비되고, 메시 수정 시 모든 Variation을 개별 업데이트해야 합니다.
2. **런타임 전환** — 언리얼 엔진에서는 ==DataTable==과 ==DataAsset==을 활용하여 같은 메시에 다른 머티리얼을 런타임으로 전환할 수 있습니다. 디렉토리를 분리하면 이 전환 메커니즘을 사용할 수 없습니다.
3. **파이프라인 단순화** — 디렉토리 분리 없이 에셋명(`Apple_Basic_Red`, `Apple_Basic_Green`)으로 구분하면, 머티리얼과 텍스처만 교체 가능한 DataTable 레코드로 자연스럽게 관리됩니다.

> [!example]- 예시: 사과 에셋
> ```
> Asset/Prop/Apple/
> └── Basic/
>     ├── StaticMesh/    ← SM_WEVR_PRP_Apple_Basic.fbx (메시는 하나)
>     ├── Material/      ← MI_WEVR_PRP_Apple_Basic_Red, MI_..._Green (에셋명으로 구분)
>     ├── Texture/       ← 색상별 텍스처
>     └── Rig/
> ```
> 색상 Variation은 디렉토리를 만들지 않고, 에셋 이름에서 구분합니다.
> DataTable에 `Red`, `Green` 레코드를 등록하면 런타임에서 머티리얼을 전환할 수 있습니다.

### 14.4 Variation 의사결정 흐름

```
메시(StaticMesh/SkeletalMesh)가 변경되는가?
├── 예 ─────────────────────────── ▶ Variation 디렉토리 생성
│                                     (Basic/, Christmas/, Damaged/, ...)
└── 아니오
    └── 배경 레이아웃(배치)이 변경되는가?
        ├── 예 ─────────────────── ▶ Variation 디렉토리 생성
        │                             (Basic/, NightVersion/, ...)
        └── 아니오
            └── 텍스처/머티리얼만 변경 ▶ 디렉토리 생성 안 함
                                        에셋명으로 구분 + DataTable 런타임 전환
```

> [!note] 판단 기준 요약
> - ==지오메트리(메시)가 달라지면== → 새 Variation 디렉토리
> - ==배경의 오브젝트 배치가 달라지면== → 새 Variation 디렉토리
> - ==표면(텍스처·머티리얼)만 달라지면== → 에셋명으로 구분, 디렉토리 불변
>
> 카테고리별 구체적 사례는 각 카테고리 문서를 참조하세요:
> - [[DirectoryRules/DCCSource/02 Background#4. Variation 케이스|배경 Variation 케이스]]
> - [[DirectoryRules/DCCSource/03 Prop#4. Variation 케이스|프랍 Variation 케이스]]
> - [[DirectoryRules/DCCSource/04 Character#4. Variation 케이스|캐릭터 Variation 케이스]]

---

## 15. Utility 디렉토리

> [!note] Utility 디렉토리
> `Utility/`는 선택적 디렉토리입니다. Discipline 레벨뿐 아니라 `Material/` 내부에서도 사용할 수 있습니다. 머티리얼 파라미터 컬렉션 등 고급 에셋의 위치가 모호해질 때 사용합니다. `Misc`보다 ==`Utility`==가 더 정확한 표현입니다.
