---
tags: [style-guide, naming]
aliases: ["명명법", "네이밍"]
roles: [all]
---

# 📛 공통 명명 규칙

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 모든 작업자
> **내용:** 공통 명명법 — PascalCase, 허용 문자, 금지사항
> **목표:** 파일·디렉토리 어디서든 읽어도 혼동 없는 이름을 만드는 공통 원칙

---

## 기본 명명 형식

```
PREFIX_ProjectCode_PascalCase_PascalCase..._Suffix
```

> [!info] 관련 문서
> - [[StyleGuide/FileRules/01 Common Rules]] — 파일명 세부 규칙 (Prefix, Project Code, Suffix)
> - [[StyleGuide/DirectoryRules/01 Common Rules]] — 디렉토리 명명 규칙
> - [[08 Extension Rules]] — 확장자 규칙

---

## 허용되는 문자

| 종류 | 허용 문자 |
|------|-----------|
| 대문자 알파벳 | `A B C D E F G H I J K L M N O P Q R S T U V W X Y Z` |
| 소문자 알파벳 | `a b c d e f g h i j k l m n o p q r s t u v w x y z` |
| 숫자 | `0 1 2 3 4 5 6 7 8 9` |
| 특수문자 | `_` (==언더바만 허용==) |

---

## PascalCase 규칙 (파스칼 케이스)

==공백 대신 대문자==를 기입하여 구분합니다.

| 규칙 | 예시 |
|------|------|
| 단어 구분 | `DesertEagle`, `StyleGuide`, `ASeriesOfWords` |
| 약어 처리 (전체 대문자) | `ImportFBXAnimation`, `UseUDIMTexture` |
| 숫자 포함 | `User2Data`, `StyleGuide4You`, `Is4All` |

---

## 금지 사항

> [!danger] 금지 범위
> 프로젝트, 시스템, 언리얼 엔진, 스크립트 내 변수/함수, 에셋, 디렉토리 등 **어디에서도** 사용하지 않습니다.
> 금지된 문자를 사용하면 ==파이프라인 전반에 치명적인 영향==을 끼칠 수 있습니다.

### 금지 문자 및 형식

| 금지 항목 | 예시 | 비고 |
|-----------|------|------|
| 공백 | `Desert Eagle` | PascalCase로 대체 (`DesertEagle`) |
| 숫자로 시작하는 문자열 | `01_Modeling`, `3DAsset` | 스크립트 구문오류 유발 |
| 역슬래시 `\` | `Asset\Name` | 경로 구분자와 충돌 |
| 특수 기호 | `Asset@Home`, `Item#01` | 언더바(`_`) 외 모든 특수문자 |
| 한글, 한자, 이모티콘 등 | `배경_01`, `🎨Color` | 인코딩 문제 유발 |

### 금지 단어

| 금지 단어 | 대체 |
|-----------|------|
| `Default` | ==`Basic` 사용== |
| `env` | N/A |
| `__` (언더바 두 개) | N/A |
| `admin` | N/A |
| `NULL` | N/A |
| `ROOT` | N/A |
| `SUDO` | N/A |
| 프로그래밍 키워드 | N/A (`class`, `func`, `if`, `else` 등) |

### 단독 숫자/문자 금지 및 한정어 결합 원칙

> [!danger] 단독 문자 금지
> `_A_`, `_1_`, `_A`, `_a`, `_1` 등 단독 문자/숫자 사용 금지

> [!tip]- 예외: 리깅 조인트 네이밍
> 리깅 내부 조인트명은 에셋 파이프라인의 `split('_')` 파싱 대상이 아닙니다. 아래 리깅 전용 컨벤션을 따릅니다:
> - 전체 소문자 (PascalCase 예외)
> - 세그먼트 번호: 한정어에 붙임 — `spine01`, `index01` (한정어 결합 원칙 유지)
> - 방향: `_l` / `_r` suffix — `upperarm_l`, `thigh_l`
> - 중심 뼈: suffix 없음 — `root`, `pelvis`, `head`
>
> 상세 규칙은 [[18 Outsourcing Guide#Rigging (리깅)]] 참조

> [!note] 한정어 결합 원칙
> ==모든 숫자는 반드시 한정어(qualifier)에 붙여 씁니다.== `_`로 분리하지 않습니다.
> `split('_')` 파싱 결과, 모든 토큰은 **자기 자신만으로 의미를 설명할 수 있어야** 합니다.

**이유:**
1. `_01`처럼 숫자가 단독 토큰이 되면 서수인지, Variation인지, 버전인지 ==모호==합니다.
2. 한정어가 붙으면 토큰 하나로 의미가 완결됩니다 — `EP07`(에피소드), `Var01`(베리에이션), `v001`(버전).
3. 파이프라인 스크립트가 토큰을 파싱할 때 한정어를 기준으로 분기 처리할 수 있습니다.

#### 한정어 표기 정책

> [!quote] 핵심 원칙
> 한정어는 ==PascalCase 명사==이며 ==2자리 1-indexed== (`01`~`99`)입니다. ==약어==(전체 대문자, 예: `BGD`·`EP`)와는 ==별도 분류==됩니다.

**한정어 내 분류:**

| 분류 | 멤버 | 부여 주체 |
|------|------|----------|
| **속성 한정어** | `Var`·`Part` | 사용자 의도 |
| **관계 한정어** | `Share` | 자동 분류 카운터 (T53c Asset Weaver) |

==한정어 그룹의 길이·형태 다양성==(`Var`/`Part`/`Share`)은 ==의미 명확성을 우선==하기 위한 의도된 설계입니다. 균일성보다 의미가 우선합니다.

#### 공식 한정어 목록

| 한정어 | 의미 | 자릿수 | 예시 | 비고 |
|--------|------|--------|------|------|
| `EP` | Episode | 2자리 | `EP07` | 시네마틱 (시리즈) |
| `S` | Scene | 2자리 | `S08` | 시네마틱 |
| `C` | Cut | 4자리 | `C0010` | 10 단위 증가. ==분할 컷==은 5 단위(`C0015`). ==콘텐츠(캠페인 `CT##`·시리즈 `EP##`) 안에서 씬을 가로질러 누계== ([[StyleGuide/DirectoryRules/WeaverCinematic/01 Campaign#3.4 씬/컷 계층\|Campaign §3.4]]) |
| `CT` | Content | 2자리 | `CT01` | 캠페인 콘텐츠 번호 — 카테고리 토큰(단독 3자)과 분리, 스코프 캠페인×카테고리. `01`부터 +1 증가(`00` 미사용), ==`91`~`99`는 사업용==(IR 등). 약자 16종은 [[StyleGuide/DirectoryRules/WeaverCinematic/01 Campaign\|Campaign]] 참조 |
| `v` | Version | 3자리 | `v001` | Publish·Revision 디렉토리 카운터 + DCC 퍼블리시 파일명 말미 스탬프 (소문자, v001부터 +1 증가) |
| `Var` | Variation | 2자리 | `Var01` | 에셋 Variation (파일명, 속성 한정어) |
| `Part` | Part | 2자리 | `Part01` | 이름 없는 부위 넘버링 (파일명, 속성 한정어) |
| `Share` | Share | 2자리 | `Share01` | 공유 자원 자동 분류 폴백 (파일명, 관계 한정어) |

> [!note] 번호 토큰 폭 교리
> 번호형 토큰(`EP##`·`S##`·`C####`·`CT##`·`v###`)의 자릿수(폭)는 다음 세 원칙으로 결정합니다.
> 1. ==폭은 토큰 타입당 단일==입니다. 같은 타입 안에서 카테고리·상황별로 폭을 분기하지 않습니다 — 캠페인 콘텐츠 번호는 16종 카테고리 공통 2자리입니다.
> 2. 타입의 폭은 ==스코프당 현실 최대치의 2배 이상==을 수용해야 합니다.
> 3. 폭을 초과하는 블랙스완은 ==폭 확장이 아닌 컨테이너 분할==(시즌 분할·캠페인 분할)로 흡수합니다.
>
> **용량 감사 결과 — 전 토큰 통과:**
>
> | 토큰 | 폭 (상한) | 감사 |
> |------|-----------|------|
> | `EP##` | 2자리 (99) | 시즌=코드네임 원칙으로 현실 상한 26화 → 4~8× 여유 |
> | `S##` | 2자리 (99) | 2~6× 여유 |
> | `C####` | 4자리, 10단위 증가 (실효 999) | 20× 이상 여유 |
> | `CT##` | 2자리 (99) | 시리즈 `EP##`와 동일 폭. 아래 참조 |
> | `v###` | 3자리 (999) | 20× 이상 여유 |

> [!warning] 콘텐츠 번호(`CT##`) 2자리는 ==구조를 강제하는 상한==입니다
> 캠페인 콘텐츠 번호(`CT##`)가 99에 근접한다면, 이는 용량 부족 신호가 아니라 ==구조를 잘못 쓰고 있다는 신호==입니다.
>
> 콘텐츠가 수백 개로 불어나는 상황은 대개 쇼츠 하나하나를 ==`S01`/`C0010` 한 컷짜리 껍데기==로 소비하고 있다는 뜻입니다. 그렇게 되면 씬·컷 계층이 아무 일도 하지 않고, 콘텐츠 번호만 무의미하게 증가합니다.
>
> 이때의 올바른 대응은 폭을 늘리는 것이 아니라 ==운영 전략을 바꾸는 것==입니다.
> - 관련 산출물을 ==하나의 콘텐츠 안에서 여러 씬·컷==으로 구성한다
> - 활동 단위가 실제로 달라졌다면 ==캠페인을 분할==한다 (교리 ③)
>
> 즉 이 상한은 제약이 아니라 ==설계 의도를 지키게 하는 장치==입니다. `EP##`가 "한 프로덕션은 한 시즌"이라는 규율을 강제하는 것과 같은 역할입니다.

> [!success]- 적합
> - `SM_WEVR_PRP_Rock_Var03` → `["SM", "WEVR", "PRP", "Rock", "Var03"]` — 각 토큰이 자기 설명적
> - `T_WEVR_BGD_Brick_Var03_Dif` → `["T", "WEVR", "BGD", "Brick", "Var03", "Dif"]`
> - `AS_WEVR_EP07_S08_C0010_CHR_Daehyeon_Suit` → 시네마틱 에셋도 동일 원칙

> [!danger]- 부적합
> - `SM_WEVR_PRP_Rock_01` → `01`이 단독 숫자 토큰
> - `T_WEVR_BGD_Brick_03_Dif` → `03`이 단독 숫자 토큰
> - `SM_WEVR_PRP_Rock_A` → `A`가 단독 문자 토큰

#### Variation 명명 규칙

> [!quote] 핵심 원칙
> ==설명적 이름을 우선==하되, 대량 Variation이나 미묘한 차이에는 `Var` 한정어를 사용합니다.

| 방식 | 사용 시점 | 예시 |
|------|----------|------|
| **설명적 이름** (권장) | 차이가 명확할 때 | `Rock_MossyWet`, `Face_Emissive` |
| **`Var` 한정어** (허용) | 대량 Variation, 미묘한 차이 | `Rock_Var01`, `Rock_Var15` |
| **단독 숫자** (금지) | — | ~~`Rock_01`~~, ~~`Rock_15`~~ |

> [!warning] 혼용 금지
> 같은 에셋 세트 내에서는 설명적 이름 또는 `Var` 번호 중 ==하나만== 사용합니다.

> [!danger]- 부적합 (혼용)
> ```
> SM_WEVR_PRP_Rock_MossyWet.fbx
> SM_WEVR_PRP_Rock_Var02.fbx      ← Var01이 MossyWet인가?
> SM_WEVR_PRP_Rock_Flat.fbx
> ```

> [!success]- 적합
> ```
> # 설명적 이름으로 통일
> SM_WEVR_PRP_Rock_MossyWet.fbx
> SM_WEVR_PRP_Rock_Flat.fbx
> SM_WEVR_PRP_Rock_RoundSmall.fbx
>
> # 또는 Var 번호로 통일
> SM_WEVR_PRP_Rock_Var01.fbx
> SM_WEVR_PRP_Rock_Var02.fbx
> SM_WEVR_PRP_Rock_Var03.fbx
> ```

> [!note] `Var` vs `Part` vs `Share` vs `v` 구분
> - `v001` = ==Version== — 제출·퍼블리시 버전. **`Publish/`·`Revision/` 디렉토리 카운터** (소문자 3자리, +1 증가. base/패치 구분은 번호가 아닌 Weaver DB가 관리)
> - `Var01` = ==Variation== — 다른 형태의 동종 에셋. **파일명 한정어** (속성 한정어, PascalCase)
> - `Part01` = ==Part== — 이름 없는 부위/구역 넘버링. **파일명 한정어** (속성 한정어, PascalCase)
> - `Share01` = ==Share== — 여러 에셋이 공유하는 자원의 자동 분류 폴백. **파일명 한정어** (관계 한정어, PascalCase, T53c Asset Weaver가 부여)
>
> `v`(소문자)는 디렉토리 경로와 ==DCC 퍼블리시 파일명 말미==(VDS 자동 스탬프)에서 사용하고, `Var`/`Part`/`Share`(PascalCase)는 파일명 본문에서 사용합니다. 렌더 출력물 파일명에는 버전을 붙이지 않습니다 ([[17 Render Guide]]).
>
> `Publish/`와 `Revision/`은 같은 번호 공간을 공유합니다 — `Revision/v003/`이 승인되면 `Publish/v003/`이 생성됩니다.

> [!note] 디렉토리 Variation
> 디렉토리의 AssetVariation은 ==설명적 이름만== 사용합니다 (`Basic`, `Christmas` 등). `Var01` 디렉토리는 허용하지 않습니다. 디렉토리 Variation은 조형/레이아웃이 변경된 경우에만 생성하므로 항상 명확한 이름이 존재합니다 ([[StyleGuide/DirectoryRules/01 Common Rules#14. ==AssetVariation== 규칙|AssetVariation 규칙]] 참조).

> [!warning] 잠정 예외 — 레거시 `숫자+단일문자` 토큰 (`01a`, `02a` 등)
> 일부 레거시 에셋에 `Bench_01a`, `Wall_Light_02a`처럼 ==숫자+단일문자가 결합된 토큰==이 남아 있습니다. 이는 위 "단독 숫자 금지"·"단독 문자 금지"와 충돌하는 ==비정본 형식==이며, 뒤 문자의 의미가 혼재(variant/순번/잔재)되어 일괄 자동 변환이 불가능합니다.
> 정규화 규칙이 확정될 때까지 ==잠정 허용==하되, ==신규 에셋에는 사용하지 않습니다==. 정규화 방향·발견된 함정·미해결 의사결정 게이트는 `ClaudeDocs/Tasks.md`의 **T55**에 정리되어 있습니다.

#### Part 명명 규칙

> [!quote] 핵심 원칙
> 텍스처·머티리얼을 부위별로 분리할 때, ==설명적 이름을 우선==하되 이름을 붙이기 어려운 부위에는 `Part` 한정어를 사용합니다.

| 방식 | 사용 시점 | 예시 |
|------|----------|------|
| **설명적 이름** (권장) | 부위가 명확할 때 | `_Vest`, `_Face`, `_Floor` |
| **`Part` 한정어** (허용) | 부위 구분이 모호하거나 의미 있는 이름이 없을 때 | `_Part01`, `_Part02` |
| **단독 숫자** (금지) | — | ~~`_01`~~, ~~`_02`~~ |

> [!note] `Var`와 `Part`의 차이
> - `Var01` = 동종 에셋의 ==형태 변형==. 에셋 단위의 Variation입니다.
> - `Part01` = 하나의 에셋 내 ==부위/구역 분할==. 텍스처·머티리얼 세트가 다른 영역을 구분합니다.
>
> 예시: `T_WEVR_CHR_Daehyeon_Suit_Part01_Dif.png` — Suit Variation 내에서 이름 없는 첫 번째 부위의 텍스처

> [!warning] 혼용 금지
> `Var`와 동일하게, 같은 에셋 내에서 설명적 부위명과 `Part` 번호를 혼용하지 않습니다.

#### Share 명명 규칙

> [!quote] 핵심 원칙
> ==공유 자원==(여러 에셋이 함께 참조하는 머티리얼·텍스처) 중 ==자동 분류가 본질 토큰을 추출하지 못한 경우==의 폴백 한정어입니다. ==설명적 이름이 추출되면 그쪽이 우선==합니다.

| 방식 | 사용 시점 | 예시 |
|------|----------|------|
| **설명적 이름** (권장) | 자동 분류가 본질을 추출했을 때 | `MI_Wood`, `MI_Stone`, `MI_Brick` |
| **`Share` 한정어** (자동 폴백) | 4단계 정보원(ImportSource → MaterialSlotName → 이름 토큰 → 사용자 입력) 추출 실패 시 자동 부여 | `MI_Share01`, `MI_Share02` |

> [!note] `Part`와 `Share`의 차이
> - `Part01` = ==속성 한정어==. 사용자가 ==하나의 에셋 내 부위 분할==을 의도해 부여
> - `Share01` = ==관계 한정어==. ==T53c Asset Weaver==가 ==공유 자원 자동 분류 시 본질 추출 실패== 케이스에 카운터로 부여
>
> 동일 `01` 표기지만 ==부여 주체와 의미 레이어가 다릅니다==.

> [!tip] 사용자 inline edit 권장
> `Share01`은 자동화 한계 신호입니다. Asset Weaver UI에서 ==빨강 색상==으로 표시되며, 사용자가 ==설명적 이름==(`Wood`, `Stone` 등)으로 교체하는 것이 ==StyleGuide ==설명적 이름 우선== 원칙==과 정합합니다.

> [!info] 공유 자원의 다른 처리 경로
> 단일 폴더 내 N:M 공유는 `Share` 폴백으로 자동 분류되지만, ==전역 공유==(여러 BackgroundName에서 사용)는 ==`Core/MaterialLibrary/`로 이동==하는 것이 우선입니다. [[13 Asset Library Management#공유 자원의 명명 규칙]] 참조.

### 숫자 접두사 금지

> [!danger] 숫자 접두사 금지
> - 파일이름은 그 자체로 해당 파일의 ==고유한 특성==을 담고 있어야 합니다.
> - 파일이름이 숫자로 시작하면 파이프라인 툴에서 정렬 및 검색 능력이 저하됩니다.
> - 일부 스크립트 언어에서 구문오류가 발생할 수 있습니다.

### 하이픈(`-`) 사용 금지

> [!danger] 하이픈 금지
> 리눅스/유닉스 환경에서 파일 경로의 일부로 사용될 경우 옵션이나 명령어 플래그로 해석될 수 있어 시스템 충돌의 위험이 높습니다.
> ==언더스코어(`_`)만이 공식적인 구분자입니다.==

---

## 단수형 이름 사용

> [!note] 핵심 원칙
> 디렉토리 이름은 ==기능적 분류==를 담당합니다. "이 안에 있는 것들이 어떤 범주에 속하는가"를 식별합니다.
> - `Material/` = "Material 범주" ✅
> - `Materials/` = "Material이 여러 개" ❌ (개수 표현 — 디렉토리의 역할이 아님)
>
> 분류의 단위는 카테고리일 수도, 작업 행위일 수도 있습니다. ==가독성이 문법적 일관성보다 우선==합니다.
> - `Modeling/` = "모델링 작업의 분류" ✅ (동명사도 기능적 분류자로 유효)
> - `Model/` vs `Modeling/` — 더 즉각적으로 의미가 전달되는 쪽을 선택합니다.

**단수형을 사용하는 이유:**

1. **스펠링 오류 방지** — 비영어권 작업자가 복수형을 잘못 기입하는 경우(`Materails`, `Textuers`, `StaticMeshs`)가 빈번하여, 동일 목적의 디렉토리가 중복 생성되거나 자동화 파이프라인이 파손됩니다.
2. **복수형 규칙의 복잡성** — 영어 복수형은 `-s`, `-es`, `-ies`, 불규칙(`Children`, `Vertices`, `Mice`) 등 규칙이 다양합니다. 올바르게 표기하지 않는 경우가 많아 단수형으로 일원화합니다.
3. **파이프라인 파싱 일관성** — 단수형이면 `== "Material"` 한 줄로 매칭됩니다. 복수형이면 단수↔복수 변환 로직이 필요합니다.

> [!info] 업계 레퍼런스
> VFX/리니어 콘텐츠 파이프라인에서는 단수형이 표준입니다:
> - **ShotGrid** (구 Shotgun) — `Asset`, `Shot`, `Sequence`, `Task`
> - **USD** (Pixar Universal Scene Description) — `/World/Character/Daehyeon`
> - **AYON** (오픈소스 파이프라인) — `asset/`, `shot/`, `sequence/`
>
> 언리얼 엔진 기본 템플릿(`Characters/`, `Materials/`)은 복수형이지만, 대형 스튜디오는 자체 파이프라인 컨벤션으로 단수형을 덮어쓰는 경우가 많습니다.

### 예외

| 유형 | 처리 | 예시 |
|------|------|------|
| DCC/엔진 자동 생성 디렉토리 | 원본 유지 (변경 불가) | `Developers`, `Megascans`, `MSPresets` |
| 에셋 고유명사가 복수형 | 에셋명 그대로 사용 | `Glasses` (안경), `Pants` (바지), `Scissors` (가위) |

> [!note] 적용 범위
> 단수형 원칙은 ==프로덕션 파이프라인의 디렉토리 및 에셋 파일명==에 적용됩니다. 문서 제목, 코드 주석, UI 라벨 등은 적용 대상이 아닙니다.

---

## 부록: 형식 문법 (EBNF)

> [!info] 이 부록의 목적
> 산문으로 기술된 명명 규칙을 ==기계 판독 가능한 형식 문법==으로 정의합니다. 외부 파이프라인 개발자가 파서·검사기·생성기를 구현할 때 이 문법을 단일 근거로 참조합니다. 모호한 경계 케이스가 발견되면 본 부록을 우선하여 업데이트합니다.
>
> 관련: [[StyleGuide/FileRules/01 Common Rules]] — 콘텐츠 식별 구간 분기 규칙
> 예외 일람: [[19 Glossary#6. 예외 일람]]

### 파일명 문법

```ebnf
(* ============================================================
   Weaver StyleGuide — 파일명 형식 문법 v0.13
   ============================================================ *)

FileName        = AssetFile
                | CinematicAsset
                | SequencerFile
                | SceneFile
                | TakeFile ;

(* --- 일반 에셋 파일 (시리즈/캠페인 무관) --- *)
AssetFile       = Prefix "_" ProjectCode "_" AssetCategory "_" AssetName
                  { "_" Qualifier } [ "_" Suffix ] ;

(* --- 시네마틱 에셋 파일 (EP 또는 캠페인 카테고리 포함) --- *)
CinematicAsset  = Prefix "_" ProjectCode "_" CinematicContext "_" AssetCategory
                  "_" AssetName { "_" Qualifier } [ "_" Suffix ] [ "_" Version ] ;
                  (* Version: DCC 퍼블리시 스탬프, 그리고 UE 캠페인 컷 · 피직스 베이크 · 테이크 애니메이션.
                     캠페인 애니메이션의 Qualifier 첫 자리는 컴포넌트(파트) 이름 — 필수, 바디도 생략하지 않음,
                     의상(Variation)은 넣지 않음 (2026-10-19~20) *)

CinematicContext = SeriesContext | CampaignContext ;
SeriesContext    = Episode "_" ( Scene "_" Cut | Slate ) ;
                   (* 테이크(EP##/TakeRecord 아래)는 Scene · Cut 대신 Slate *)
CampaignContext  = CampaignToken "_" ContentCategory "_" ContentNo "_"
                   ( Scene [ "_" Cut ] | Slate ) ;
                   (* 씬 범위는 Cut 없음, 테이크(TakeRecord 아래)는 Scene · Cut 대신 Slate *)
CampaignId       = ProjectCode "_" CampaignToken "_" ContentCategory "_" ContentNo ;
SeriesId         = ProjectCode "_" Episode ;
ContentId        = CampaignId | SeriesId ;
CampaignToken    = CampaignCodename | CampaignCode ;

(* 파서 분기: ProjectCode 다음 토큰이 EP\d{2} 패턴이면 시리즈, 아니면 캠페인 *)

(* --- 시퀀서 파일 --- *)
SequencerFile   = SeqPrefix "_" ProjectCode
                  "_" ( Episode | CampaignToken "_" ContentCategory "_" ContentNo )
                  "_" Scene
                  [ "_" Cut ]
                  [ "_" SSEQType ] ;
                  (* 버전 토큰 없음 — 시퀀서에 버전을 다는 것은 아래 TSEQ뿐 *)

(* --- 씬 단위 파일 (캠페인 · 시리즈 공통, 에셋 카테고리 없음) --- *)
(* 레벨 ML · SL, 음원 SW, 렌더 큐 MRQ · 프리셋 MRP, 미디어 FMS · MP · MT · MI, 유틸리티 C · CA.
   표준은 Scene(컷 범위 음원은 Cut)에서 끝나고 뒤 덧붙임은 자유입니다.
   SL은 첫 덧붙임이 서브레벨 타입(LGT 등)이며 필수. 레벨에는 Cut이 없습니다(레벨의 최소 범주 = 씬).
   레벨에 배경 이름을 넣지 않습니다 (2026-10-19~20) *)
SceneFile       = Prefix "_" ContentId "_" Scene [ "_" Cut ] { "_" PascalCase } ;
                  (* ContentId — 캠페인(WEVR_PreDebut_CVR_CT03) · 시리즈(WEVR_EP07) 모두. 예: MRQ_WEVR_EP07_S08 *)

(* --- 테이크 파일 (캠페인 CT##/TakeRecord/ · 시리즈 EP##/TakeRecord/ 아래) --- *)
(* TSEQ 테이크 시퀀스 · 카메라 분리, SW 테이크 오디오, MRQ 테이크 렌더 큐는 Version(= 테이크 번호)을,
   TRP 프리셋은 Version 없이 Slate까지, MRP 테이크 프리셋은 "TakeRecord" 리터럴을 씁니다.
   테이크 애니메이션(AS)은 CinematicAsset(CampaignContext · SeriesContext = … Slate)으로 씁니다 *)
TakeFile        = TakeSeqPrefix "_" ContentId "_" Slate "_" Version [ "_" CameraTag ]
                | ( "SW" | "MRQ" ) "_" ContentId "_" Slate "_" Version
                | "TRP" "_" ContentId "_" Slate
                | "MRP" "_" ContentId "_TakeRecord" ;

(* --- 디렉토리 경로 (시네마틱 트리) --- *)
(* 각 경로 계층은 정체성 토큰 하나와 1:1 대응합니다.
   DCC 서버·UE 프로젝트 모두 "{프로젝트 코드네임}Cinematic/" 공통 루트를 씁니다 —
   루트 하위 축만 영역별로 다릅니다(DCC=디시플린 축, UE=콘텐츠/에셋 축).
   콘텐츠 식별 구간 판별: "EP"+숫자 → 시리즈 / PascalCase 코드네임 → 캠페인.
   디렉토리는 항상 코드네임·풀네임 — 축약 코드·3자 약자를 쓰지 않습니다.
   Cut 계층은 선택입니다 — 데이터가 씬 전체에 적용되면 컷 계층이 없고,
   경로↔파일명 1:1에 따라 파일명에도 대응할 Cut 토큰이 없습니다. *)

CinematicRoot   = DCCRoot | UERoot ;                            (* DCC 서버·UE 프로젝트가 공통 루트를 공유합니다 *)
DCCRoot         = ProjectCinematic , Discipline , "/" ;         (* DCC 서버: 공통 루트 하위 디시플린 축 *)
UERoot          = ProjectCinematic ;                            (* UE 프로젝트 Content 하위: 공통 루트, 하위는 콘텐츠/에셋 축 *)
ProjectCinematic = "WeaverCinematic/" ;                         (* DCC·UE 공통 루트 — "{프로젝트 코드네임}Cinematic" 파생 규칙
                                                                   (예: Weaver→WeaverCinematic, IRIS→IRISCinematic).
                                                                   "WeaverCinematic/"은 Weaver 예시 인스턴스.
                                                                   디시플린 축 전체 = Animation·MotionCapture·Sound
                                                                   (렌더는 DCC 디시플린이 아님 — 아래 RenderPath) *)
Discipline      = "Animation" | "MotionCapture" ;               (* 씬·컷 계층을 갖는 시네마틱 컷 소스 디시플린.
                                                                   "Sound"는 평면 배치라 별도 — 아래 SoundPath 참조 *)

SeriesPath      = CinematicRoot , Episode , "/" , Scene , "/" , [ Cut , "/" ] ;
CampaignPath    = CinematicRoot , CampaignCodename , "/" , CategoryFullname , "/" ,
                  ContentNo , "/" , Scene , "/" , [ Cut , "/" ] ;

(* Sound 디시플린은 씬·컷 계층 없는 평면 배치입니다 (위 두 경로 문법과 다름).
   (캠페인은 컷 존재의 정본이 Weaver DB(가편집 컨펌 → 샷 리스트)이고, 사운드 범위는 UE 디렉토리 위치가 정합니다 — 2026-10-20)
   컷 WAV는 컷 목록을 정의하는 "입력"이라 컷 계층보다 먼저 존재해야 하므로,
   씬·컷 계층 없이 콘텐츠(ContentNo)·에피소드(Episode) 직속 평면 배치입니다.
   단 평면 배치라도 Revision/Publish는 존재합니다 — 재퍼블리시는 빌드를 차단하고
   해당 씬·컷을 폐기 후 리빌드합니다. *)
SoundPath       = ProjectCinematic , "Sound/" , ( Episode
                             | CampaignCodename , "/" , CategoryFullname , "/" , ContentNo ) , "/" ;

(* 렌더링 드라이브는 시네마틱 루트 밖의 별도 드라이브입니다.
   드라이브 바로 아래가 렌더 디시플린이고, 그 아래는 콘텐츠 식별 구간 · 씬 · 컷 · Revision/Publish · 버전입니다.
   UE처럼 합쳐 렌더한 것은 Lighting, Effect는 이펙트를 따로 렌더할 때만, Compositing은 합성 컷(합성 재료 포함).
   테이크 렌더(Previs)는 컷 계층 · Revision/Publish 없이 Version이 테이크 번호입니다. *)
RenderPath      = RenderDiscipline , "/" , RenderContent , Scene , "/" , Cut , "/" ,
                  ( "Revision" | "Publish" ) , "/" , Version , "/" ;
TakeRenderPath  = "Previs/" , RenderContent , "TakeRecord/" , Slate , "/" , Version , "/" ;
RenderDiscipline = "Animation" | "Lighting" | "Effect" | "Compositing" ;
RenderContent   = ( Episode | CampaignCodename , "/" , CategoryFullname , "/" , ContentNo ) , "/" ;

(* ============================================================
   토큰 정의
   ============================================================ *)

(* 공통 식별자 *)
Prefix          = UpperLetter , { UpperLetter } ;              (* 대문자 1자 이상 *)
SeqPrefix       = "MSEQ" | "CSEQ" | "SSEQ" ;
TakeSeqPrefix   = "TSEQ" ;                                     (* 테이크 시퀀스 — TakeRecord 아래 전용 *)
ProjectCode     = UpperLetter , UpperLetter , UpperLetter , UpperLetter ;  (* 정확히 4자 *)
AssetCategory   = "CHR" | "PRP" | "BGD" | "VFX" | "CMP" | "MED" ;   (* CMP 합성 · MED 미디어 — 2026-09-26 *)
AssetName       = PascalCase ;
CampaignCodename = PascalCase ;                                (* 캠페인 코드네임 — 디렉토리는 항상 코드네임 *)
CampaignCode    = UpperLetter , UpperLetter , UpperLetter , UpperLetter ;
                                                               (* 축약 코드 — 선택, 전부 아니면 전무. 캠페인 생성 시 1회 확정, 매핑은 Weaver DB 관리 *)

(* 시네마틱 컨텍스트 *)
Episode         = "EP" , Digit , Digit ;                        (* EP00 ~ EP99 *)
Scene           = "S" , Digit , Digit ;                         (* S00 ~ S99 *)
Cut             = "C" , Digit , Digit , Digit , Digit ;         (* C0010 ~ C9990, 10단위 — 분할 컷 5단위(C0015) *)
ContentNo       = "CT" , Digit , Digit ;                        (* CT01 ~ CT99, 00 미사용, CT91~CT99 사업용 *)
Slate           = "SL" , Digit , Digit ;                        (* SL01 ~ SL99, Slate — 촬영 단위(시네마틱 씬과 다름), 촬영 순서 01부터 *)
CameraTag       = "CAM" , Digit , Digit ;                       (* CAM01 ~ CAM99, 테이크 카메라 분리 시퀀스 *)
ContentCategory = "MSV" | "SHF" | "CVR"
                | "CCT" | "PMV" | "TSR" | "TTS" | "PST" | "ALB"
                | "STC" | "MDS" | "ITV" | "BTS" | "GRT" | "BCT"
                | "ITR" ;
                                                                (* 16종 단독 토큰, 확장 시 19 Glossary 업데이트 *)
CategoryFullname = "MusicVideo" | "ShortForm" | "Cover"
                | "Concert" | "PromotionalVideo"
                | "Teaser" | "TitleSequence" | "Poster" | "AlbumArt"
                | "StillCut" | "Merchandise" | "Interview" | "BehindTheScenes"
                | "Greeting" | "Broadcast" | "Intro" ;          (* 16종 풀네임 — 디렉토리 전용 *)
SSEQType        = "ANIM" | "LGT" | "VFX" | "CAM" | "Sound" | "LayoutAdjust" | "Media" ;

(* 한정어 *)
Qualifier       = Variation | Part | Share | DescriptiveQualifier ;
Variation       = "Var" , Digit , Digit ;                       (* Var01 ~ Var99, 속성 한정어 *)
Part            = "Part" , Digit , Digit ;                      (* Part01 ~ Part99, 속성 한정어 *)
Share           = "Share" , Digit , Digit ;                     (* Share01 ~ Share99, 관계 한정어, 자동 분류 카운터 *)
DescriptiveQualifier = PascalCase ;                             (* 예: _MossyWet, _Suit *)

(* Suffix — 텍스처 채널 등 *)
Suffix          = UpperLetter , { UpperLetter | LowerLetter } ; (* 예: Dif, Nrm, Rgh *)

(* ============================================================
   경로·버전 토큰 (Version은 DCC 퍼블리시 파일명 말미에도 등장)
   ============================================================ *)

Version         = "v" , Digit , Digit , Digit ;                 (* v001 ~ v999 *)

(* ============================================================
   기본 문자 집합
   ============================================================ *)

PascalCase      = UpperLetter , { UpperLetter | LowerLetter | Digit } ;
UpperLetter     = "A" | "B" | "C" | "D" | "E" | "F" | "G" | "H" | "I" | "J"
                | "K" | "L" | "M" | "N" | "O" | "P" | "Q" | "R" | "S" | "T"
                | "U" | "V" | "W" | "X" | "Y" | "Z" ;
LowerLetter     = "a" | "b" | "c" | "d" | "e" | "f" | "g" | "h" | "i" | "j"
                | "k" | "l" | "m" | "n" | "o" | "p" | "q" | "r" | "s" | "t"
                | "u" | "v" | "w" | "x" | "y" | "z" ;
Digit           = "0" | "1" | "2" | "3" | "4" | "5" | "6" | "7" | "8" | "9" ;
```

### 정규식 요약 (빠른 참조)

| 토큰 | 정규식 | 예시 |
|------|--------|------|
| Prefix | `[A-Z]+` | `AS`, `MC`, `SM`, `T` |
| ProjectCode | `[A-Z]{4}` | `WEVR` |
| CampaignCodename | `[A-Z][A-Za-z0-9]*` | `PreDebut` |
| CampaignCode | `[A-Z]{4}` | `PDBT` |
| AssetCategory | `(CHR\|PRP\|BGD\|VFX\|CMP\|MED)` | `CHR` |
| Episode | `EP\d{2}` | `EP07` |
| Scene | `S\d{2}` | `S08` |
| Cut | `C\d{4}` | `C0010` |
| ContentCategory | `(MSV\|SHF\|CVR\|CCT\|PMV\|TSR\|TTS\|PST\|ALB\|STC\|MDS\|ITV\|BTS\|GRT\|BCT\|ITR)` | `SHF` |
| ContentNo | `CT\d{2}` | `CT01` |
| Slate | `SL\d{2}` | `SL01` |
| CameraTag | `CAM\d{2}` | `CAM01` |
| Variation | `Var\d{2}` | `Var03` |
| Part | `Part\d{2}` | `Part01` |
| Version | `v\d{3}` | `v001` |
| PascalCase | `[A-Z][A-Za-z0-9]*` | `Daehyeon` |

> [!warning] 문법 정합성
> 이 문법은 **스타일가이드 본문의 규칙을 집약**한 것입니다. 본문과 본 부록이 불일치하면 **본문을 정본**으로 보되, 즉시 이슈로 등록하여 동기화합니다. 예외 조항은 [[19 Glossary#6. 예외 일람]]을 참조합니다.

> [!note] 기계 판독 형식 제공 계획
> Prefix 목록([[09 Asset Naming]])과 Suffix 목록([[10 Texture Suffix]])은 향후 YAML 파일로도 병기하여 도구가 직접 참조할 수 있도록 할 예정입니다. ([[CHANGELOG]])
