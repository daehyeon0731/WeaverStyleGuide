---
tags: [style-guide, glossary, reference]
aliases: ["용어집", "글로서리"]
roles: [all]
---

# 용어집 (Glossary)

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 모든 작업자
> **내용:** 핵심 용어 정의, 용어 변경 이력

---

> [!info] 이 문서의 목적
> 스타일가이드 전반에서 정의 없이 사용되던 핵심 용어를 한 곳에서 정의합니다.
> ==용어 변경 이력==은 [섹션 5](#5-용어-변경-이력)에서 확인하세요.

---

## 1. 파이프라인 플랫폼 & 도구

### Weaver

==Weaver==는 리니어 콘텐츠 제작 파이프라인을 지원하는 오픈소스 플랫폼입니다.

| 항목 | 설명 |
|------|------|
| 역할 | 프로젝트 파이프라인 관리 (에셋 상태, 스테이터스, 아트웍, 전체 프로젝트 관리) |
| 유형 | 웹서비스 |
| 유사 도구 | Autodesk Shotgrid, Jira |
| 구 명칭 | Wormhole (사내 프로젝트명 → 오픈소스 전환 시 Weaver로 대체) |

> [!note] 플랫폼 범위
> Weaver는 웹서비스 외에 ==CineWeaver를 포함한 DCC 툴 플러그인 생태계 전체==를 아우르는 플랫폼 브랜드이기도 합니다.

---

### CineWeaver (시네위버)

==CineWeaver==는 Weaver 플랫폼의 언리얼 엔진 전용 시네마틱 플러그인입니다.

| 항목 | 설명 |
|------|------|
| 유형 | 언리얼 엔진 플러그인 (C++ 전환 예정) |
| 역할 | 총괄서버에 업로드된 애니메이션 FBX 기반으로 샷을 구성 |
| 개발자 | 전대현 |

**주요 기능:**
- 샷 임포트 및 갱신
- 카메라 포커스 자동화
- MOV 오버레이 (Maya 녹화본)
- 포커스 트래킹 트랙 생성
- 피직스 베이크 (시뮬레이션 베이크)
- VFX 에셋 트랙 스포닝
- 구형 애니메이션 감지
- 알렘빅(Alembic) 데이터 임포트
- 렌더잡 생성

> [!info] 별도 문서
> CineWeaver의 작동 방식은 스타일가이드와 별도로 문서화될 예정입니다.

---

### LDS (LookDevSync)

==LDS==는 에셋의 룩(Look)을 검증하는 언리얼 엔진 프로젝트입니다.

| 항목 | 설명 |
|------|------|
| 유형 | 언리얼 엔진 프로젝트 |
| 역할 | 라이브러리 서버 커밋 전 중간 룩 컨펌 및 리테이크 관리 |
| 위치 | 라이브러리 서버(LibraryServer) 생태계 내 |

**동작 방식:**
1. 라이브러리에서 ==마스터 머티리얼 배포== — 모든 에셋 작업자가 동일한 룩 기준으로 작업
2. 에셋 작업자가 라이브러리 커밋 전 LDS에 에셋 업로드 → 룩 검증
3. 컨펌 통과 시 라이브러리 서버로 이동

> [!note] LDS의 역할
> LDS는 라이브러리로의 ==과도한 커밋을 방지==하고, 중간 컨펌 단계에서 리테이크 로그를 별도 관리합니다.

---

## 2. 서버 명칭

| 공식 명칭 | 약칭 | 구 명칭 | 역할 |
|-----------|------|---------|------|
| WorkerServer | — | Prism | 작업자 서버. 프로젝트별 실무 작업 공간 |
| ValidationServer | VDS | — | 벨리데이션 서버. 에셋 검증 및 클린업 |
| LibraryServer | — | Fennel | 라이브러리 서버. 파이널 에셋 중앙 저장소 |

> [!info] 상세 설명
> 각 서버의 역할과 에셋 흐름은 [[12 Server Management]]에서 다룹니다.

---

## 3. 언리얼 엔진 시퀀서

언리얼 엔진 시퀀서 에셋은 클래스가 모두 `LevelSequence`로 동일하지만, ==파이프라인 내 역할에 따라 세 가지로 구분==합니다.

| 약칭 | 풀네임 | Prefix | 역할 |
|------|--------|--------|------|
| ==MSEQ== | Master Sequence | `MSEQ_` | Scene 안의 Cut들을 모아둔 최상위 시퀀서 |
| ==CSEQ== | Cut Subsequence | `CSEQ_` | Cut 안의 Anim·Light·VFX·Camera 서브시퀀스를 모아둔 시퀀서 |
| ==SSEQ== | Sub Sequence | `SSEQ_` | MSEQ와 CSEQ 내부에 존재하는 타입별 서브시퀀서 (ANIM, LIGHT, VFX, CAM) |

**계층 구조:**
```
MSEQ (Scene 전체)
└── CSEQ (Cut 단위)
    ├── SSEQ_ANIM
    ├── SSEQ_LIGHT
    ├── SSEQ_FX
    └── SSEQ_CAM
```

> [!example]- 예시
> - `MSEQ_WEVR_S01` — Weaver 프로젝트의 Scene 1 마스터 시퀀서
> - `CSEQ_WEVR_S01_C0010` — Scene 1, Cut 0010의 컷 서브시퀀서
> - `SSEQ_WEVR_S01_C0010_ANIM` — 해당 컷의 애니메이션 서브시퀀서

---

## 4. 명명법 & 구조

### ProjectName

==ProjectName==은 디렉토리 최상위에 사용하는 프로젝트 이름(코드네임)입니다.

| 항목 | 설명 |
|------|------|
| 형식 | PascalCase. 콘텐츠/IP와 무관한 ==코드네임== |
| 규칙 | 각 프로덕션(시즌, 영화 등)이 고유한 코드네임을 가짐 |
| 이유 | 콘텐츠 파생 이름은 지역별 제목 변경, IP 확장 시 혼란 유발. 코드네임은 불변 |
| 구 명칭 | ProjectFullname (시즌 접미사 제거로 "Full" 불필요) |

> [!note] 코드네임 기반 프로젝트 관리
> 시즌·속편 등 동일 IP의 다른 프로덕션은 ==각각 별도 코드네임==을 부여합니다. 코드네임-시즌 매핑은 Weaver 플랫폼 또는 어드민이 관리하며, 파일시스템에는 반영하지 않습니다.

> [!example]- 예시
> - 올바름: `Weaver\Asset\...`
> - 잘못됨: `WEVR\Asset\...` (Project Code 사용)
> - 잘못됨: `Weaver_Season01\Asset\...` (시즌 접미사 불필요)

---

### AssetVariation & Basic

==AssetVariation==은 동일 에셋의 다양한 상태나 테마를 구분하는 디렉토리 레벨입니다.

| 항목 | 설명 |
|------|------|
| 위치 | `AssetName` 하위 디렉토리 레벨 |
| 기본 상태 이름 | ==`Basic`== — 기본/원본 상태의 확립된 이름 |
| 변형 상태 이름 | 구체적이고 설명적인 이름 사용 (예: `Christmas`, `Summer`) |

> [!example]- 예시
> ```
> Home/
> ├── Basic/        ← ML_WEVR_Home_Basic
> └── Christmas/    ← ML_WEVR_Home_Christmas
> ```

> [!note] 베리에이션 구분 방식
> 에피소드 번호 suffix 대신 AssetVariation 디렉토리로 구분합니다. 디렉토리 기반 구분은 에셋 이름의 일관성을 유지하고, 에피소드 수 증가에도 네이밍 체계가 확장 가능합니다.

> [!note] Variation 디렉토리 생성 기준
> ==조형이나 배경 레이아웃 자체가 변경==되었을 때만 Variation 디렉토리를 생성합니다. 텍스처/머티리얼만 바뀌는 경우(예: 사과 색상 변경) 디렉토리를 만들지 않고, 에셋 이름에 Variation을 포함합니다 (예: `Apple_Basic_Red`). 색상 전환은 언리얼 엔진의 DataTable과 DataAsset을 활용합니다.
>
> 상세 규칙은 [[StyleGuide/DirectoryRules/01 Common Rules#11.6 AssetVariation 디렉토리 규칙|DirectoryRules — Common Rules 섹션 11.6]]을 참조하세요.

---

### Var (Variation 한정어)

==Var==은 파일명에서 동종 에셋의 형태 Variation을 구분하는 한정어입니다.

| 항목 | 설명 |
|------|------|
| 형식 | `Var` + 2자리 숫자 (`Var01`, `Var15`) |
| 용도 | 대량 Variation이나 미묘한 차이로 설명적 이름이 어려울 때 사용 |
| 구분 | `v001`(Version, `Publish/`·`Revision/` 디렉토리 카운터)과 혼동 주의 — `Var`(파일명 한정어) ≠ `v`(디렉토리 카운터) |

> [!note] 사용 원칙
> - 설명적 이름(`_MossyWet`, `_Red`)을 ==우선== 사용합니다.
> - 같은 에셋 세트 내에서 설명적 이름과 `Var` 번호를 혼용하지 않습니다.
> - 디렉토리 Variation에는 `Var`을 사용하지 않습니다 — 디렉토리는 설명적 이름만 허용합니다.
>
> 상세 규칙은 [[05 Naming Rules#단독 숫자/문자 금지 및 한정어 결합 원칙]]을 참조하세요.

---

### Part (부위 한정어)

==Part==은 파일명에서 텍스처·머티리얼의 부위/구역을 구분하는 한정어입니다. 설명적 이름을 붙이기 어려운 부위에 사용합니다.

| 항목 | 설명 |
|------|------|
| 형식 | `Part` + 2자리 숫자 (`Part01`, `Part02`) |
| 용도 | 하나의 에셋 내에서 이름 없는 부위/구역을 넘버링할 때 사용 |
| 구분 | `Var01`(에셋 형태 Variation) ≠ `Part01`(에셋 내 부위 분할) |

> [!note] `Var`와 `Part`의 차이
> - `Var` = 동종 에셋의 ==형태 변형== (에셋 단위). 예: `Rock_Var01`, `Rock_Var02`
> - `Part` = 하나의 에셋 내 ==부위/구역 분할== (텍스처·머티리얼 단위). 예: `Daehyeon_Suit_Part01`, `Daehyeon_Suit_Part02`
>
> 설명적 부위명(`_Vest`, `_Face`)을 사용할 수 있으면 `Part`보다 우선합니다.
>
> 상세 규칙은 [[05 Naming Rules#단독 숫자/문자 금지 및 한정어 결합 원칙]]을 참조하세요.

---

### Share (공유 자원 한정어)

==Share==는 파일명에서 ==여러 에셋이 공유하는 자원==(머티리얼·텍스처)을 자동 분류 시 ==본질 토큰을 추출하지 못한 경우==의 폴백 한정어입니다. ==설명적 이름이 우선==이며, 자동화 한계 신호로서 사용자 inline edit이 권장됩니다.

| 항목 | 설명 |
|------|------|
| 형식 | `Share` + 2자리 숫자 (`Share01`, `Share02`) |
| 분류 | 관계 한정어 (`Var`·`Part`는 속성 한정어) |
| 부여 주체 | T53c Asset Weaver 자동 분류 카운터 (사용자 의도가 아님) |
| 적용 케이스 | 한 폴더 내 Material Instance가 여러 StaticMesh에 N:M으로 할당되며 정보원 4단계(ImportSource → MaterialSlotName → 이름 토큰 → 사용자 입력) 추출 실패 시 |

> [!note] `Part`와 `Share`의 차이
> - `Part` = ==속성 한정어==. 사용자가 ==하나의 에셋 내 부위 분할==을 의도해 부여
> - `Share` = ==관계 한정어==. T53c Asset Weaver가 ==공유 자원의 본질 추출 실패== 케이스에 카운터로 부여
>
> 동일 `01` 숫자 표기지만 ==부여 주체와 의미 레이어가 다릅니다==.

> [!tip] 전역 공유는 별도 경로
> 단일 폴더 내 N:M 공유는 `Share` 폴백으로 처리하지만, ==전역 공유==(여러 BackgroundName에서 사용)는 ==`Core/MaterialLibrary/`로 이동==이 우선입니다. [[13 Asset Library Management#공유 자원의 명명 규칙]] 참조.
>
> 상세 규칙은 [[05 Naming Rules#Share 명명 규칙]]을 참조하세요.

---

## 5. 용어 변경 이력

> [!info] 아래 용어들은 현재 스타일가이드에서 사용하지 않습니다. 변경 사유를 함께 기록합니다.

| 이전 용어 | 현재 용어 | 변경 사유 |
|-----------|-----------|-----------|
| `ProjectCodeFullname` | `ProjectName` | "Code"가 포함되어 Project Code를 경로에 포함해야 하는 것으로 오해 유발 → ProjectFullname으로 변경 → 코드네임 전환 시 시즌 접미사 제거로 "Full" 불필요하여 ProjectName으로 최종 변경 |
| `EP00` | `AssetVariation/Basic` | 에피소드 번호로 기본 에셋을 표기하면 실제 에피소드와 혼동되고, 에피소드 수 증가 시 네이밍 체계가 불안정. 디렉토리 기반 구분이 더 명확하고 확장 가능 |
| `EPXX` suffix | `AssetVariation` 디렉토리 | 동일 사유. 베리에이션은 디렉토리 레벨로 표현하여 에셋 이름의 일관성 유지 |
| `Prism` | `WorkerServer` | 사내 고유 닉네임으로 외부 사용자가 의미를 파악할 수 없음. 역할이 명확한 범용 명칭으로 전환 |
| `Fennel` | `LibraryServer` | 동일 사유. 서버 역할을 이름에서 즉시 파악할 수 있도록 개선 |
| `Wormhole` | `Weaver` | 오픈소스 전환에 맞춰 플랫폼 브랜드명으로 통일. DCC 플러그인 생태계 전체를 아우르는 이름 |
| `ProjectFullname` | `ProjectName` | 코드네임 기반 전환으로 시즌 접미사(`_Season01`) 제거. 복합명이 아니므로 "Full" 불필요 |
| `WeaverProject_Season01` | `Weaver` (코드네임) | 콘텐츠 파생 프로젝트명에서 코드네임 기반으로 전환. 각 프로덕션이 고유 코드네임을 가짐 |
| `WVPR` | `WEVR` | 코드네임 전환에 따른 4자 Project Code 변경 |
| `Season` 한정어 | 폐기 | 시즌 접미사가 코드네임 체계에서 불필요. 시즌 매핑은 플랫폼/어드민 영역 |

---

## 6. 예외 일람

> [!info] 이 섹션의 목적
> 스타일가이드 전반의 예외 조항을 한 곳에 모아 놓습니다. 규칙을 기계적으로 적용하기 전에 이 목록을 대조하여 위반 여부를 판정합니다. 파이프라인 개발자·외부 도입자가 검사기를 구현할 때 단일 근거로 참조합니다.

| 원칙 | 예외 조건 | 근거 |
|------|----------|------|
| 단수형 디렉토리명 | DCC/엔진 자동 생성 디렉토리(`Developers`, `Megascans`, `MSPresets`) — 원본 유지 | [[05 Naming Rules#예외]] |
| 단수형 디렉토리명 | 에셋 고유명사가 복수형인 경우(`Glasses`, `Pants`, `Scissors`) — 에셋명 그대로 | [[05 Naming Rules#예외]] |
| 단독 문자/숫자 금지 | 리깅 조인트 네이밍(`upperarm_l`, `spine01`) — `split('_')` 파싱 대상 아님 | [[05 Naming Rules#단독 숫자문자 금지 및 한정어 결합 원칙]] |
| PascalCase | 리깅 조인트는 **전체 소문자** (`root`, `pelvis`, `head`) | [[05 Naming Rules#단독 숫자문자 금지 및 한정어 결합 원칙]], [[18 Outsourcing Guide]] |
| 숫자 시작 금지 | 비리니어 콘텐츠 제목 디렉토리 `YYYYMMDD_Title` — 시계열 정렬 필요, 디렉토리 레벨만 허용 | [[StyleGuide/DirectoryRules/WeaverCinematic/01 NonLinear#3.3 콘텐츠 제목]] |
| 설명적 이름 우선 | 대량·미묘한 Variation은 `Var01` 한정어 허용 | [[05 Naming Rules#Variation 명명 규칙]] |
| 설명적 이름 우선 | 이름 없는 부위는 `Part01` 한정어 허용 | [[05 Naming Rules#Part 명명 규칙]] |
| 설명적 이름 우선 | 자동 분류가 본질 추출 실패 시 `Share01` 한정어 자동 폴백 (관계 한정어) | [[05 Naming Rules#Share 명명 규칙]] |
| 한정어 vs 약어 분류 | 한정어는 PascalCase (`Var`·`Part`·`Share`), 약어는 전체 대문자 (`BGD`·`EP`·`MSV`) | [[05 Naming Rules#한정어 표기 정책]] |
| 이중 확장자 금지 | 표준 압축 방식(`.tar.gz`, `.tar.bz2`) — 보안 위험 없음 | [[08 Extension Rules#3 이중 확장자 사용 금지]] |
| 한글·이모티콘 금지 | 문서 제목·코드 주석·UI 라벨은 적용 대상 아님 (파이프라인 파일명/디렉토리만 적용) | [[05 Naming Rules#단수형 이름 사용]] |
| 파일명 날짜 토큰 금지 | 디렉토리 레벨에는 `YYYYMMDD` 허용 (날짜 전담 원칙) | [[StyleGuide/DirectoryRules/WeaverCinematic/01 NonLinear#5 날짜 전담 원칙]] |
| 설명적 Variation 디렉토리 원칙 | `Basic`은 공식 기본 상태 이름 (설명적 이름이지만 예약어) | [[19 Glossary#AssetVariation & Basic]] |

> [!warning] 예외 추가 규약
> 신규 예외 조항은 ==반드시 이 표에 등록==하고, 근거 문서에도 명시합니다. 본문에만 적고 이 표에 누락하면 추적 불가능한 예외가 됩니다. 예외 추가는 이슈·PR로 제안하며, 근거와 영향 범위를 함께 제시합니다.

---

## 7. 3자 약자 예약 테이블

> [!info] 이 섹션의 목적
> 파일명·디렉토리에서 사용하는 ==3자 약자 네임스페이스==를 단일 테이블로 관리합니다. 신규 약자 추가 시 반드시 이 표를 대조하여 충돌을 방지합니다.

### 7.1 현재 사용 중인 약자 (17종)

| 약자 | 풀네임 | 용도 | 토큰 위치 | 근거 |
|------|--------|------|-----------|------|
| `CHR` | Character | 에셋 카테고리 | 파일명: ProjectCode 뒤 | [[11 Unreal Common]] |
| `PRP` | Prop | 에셋 카테고리 | 파일명: ProjectCode 뒤 | [[11 Unreal Common]] |
| `BGD` | Background | 에셋 카테고리 | 파일명: ProjectCode 뒤 | [[11 Unreal Common]] |
| `VFX` | Visual Effects | 에셋 카테고리 | 파일명: ProjectCode 뒤 | [[11 Unreal Common]] |
| `MSV` | MusicVideo | 비리니어 콘텐츠 카테고리 | 파일명: Prefix 뒤 (제목 융합) | [[StyleGuide/DirectoryRules/WeaverCinematic/01 NonLinear#3.2 콘텐츠 카테고리]] |
| `SRT` | Shorts | 비리니어 콘텐츠 카테고리 | 파일명: Prefix 뒤 | (상동) |
| `CSG` | CoverSong | 비리니어 콘텐츠 카테고리 | 파일명: Prefix 뒤 | (상동) |
| `CDC` | CoverDance | 비리니어 콘텐츠 카테고리 | 파일명: Prefix 뒤 | (상동) |
| `PRF` | Performance | 비리니어 콘텐츠 카테고리 | 파일명: Prefix 뒤 | (상동) |
| `PMV` | PromotionalVideo | 비리니어 콘텐츠 카테고리 | 파일명: Prefix 뒤 | (상동) |
| `TSR` | Teaser | 비리니어 콘텐츠 카테고리 | 파일명: Prefix 뒤 | (상동) |
| `PST` | Poster | 비리니어 콘텐츠 카테고리 | 파일명: Prefix 뒤 | (상동) |
| `STL` | StillCut | 비리니어 콘텐츠 카테고리 | 파일명: Prefix 뒤 | (상동) |
| `ITW` | Interview | 비리니어 콘텐츠 카테고리 | 파일명: Prefix 뒤 | (상동) |
| `BTS` | BehindTheScenes | 비리니어 콘텐츠 카테고리 | 파일명: Prefix 뒤 | (상동) |
| `DOC` | Documentary | 비리니어 콘텐츠 카테고리 | 파일명: Prefix 뒤 | (상동) |
| `BCT` | Broadcast | 비리니어 콘텐츠 카테고리 | 파일명: Prefix 뒤 | (상동) |

### 7.2 예약어 (사용 금지)

| 약자 | 사유 |
|------|------|
| `ENV`, `TMP`, `LOG` | 시스템 예약어 — 환경변수·임시파일·로그와 혼동 |
| `SYS`, `USR`, `BIN` | Unix/Linux 시스템 디렉토리 관례 충돌 |
| `DEV`, `STG`, `PRD` | 배포 환경 관례(development/staging/production) 충돌 |
| `NUL`, `CON`, `AUX` | Windows 예약 파일명 충돌 |
| `ADM`, `ROT`, `SDO` | 금지 단어(admin/root/sudo)의 3자 축약 연상 |

### 7.3 약자 충돌 판정 규칙

1. **기존 약자와의 중복 금지** — 신규 약자는 [7.1 현재 사용 중](#71-현재-사용-중인-약자-17종) 및 [7.2 예약어](#72-예약어-사용-금지)와 겹칠 수 없습니다.
2. **같은 약자의 다른 의미 금지** — 에셋 카테고리(6번째 토큰)와 비리니어 콘텐츠 카테고리(2번째 토큰)는 위치가 다르지만, ==같은 3자 약자를 다른 의미로 사용하는 것을 금지합니다==. 혼동 원천 차단.
3. **시퀀서 Prefix 영역 회피** — 시퀀서 Prefix(`MSEQ`, `CSEQ`, `SSEQ`)는 4자로 별개 공간이지만, 3자 약자가 이들의 앞 3글자와 겹치지 않도록 합니다 (예: `MSE`, `CSE`, `SSE` 사용 금지 — 파싱 모호성).
4. **SSEQ 서브타입 영역 회피** — SSEQ 서브타입(`ANIM`, `LIGHT`, `VFX`, `CAM`)의 약칭과도 충돌 금지.

> [!warning] 약자 추가 규약
> 신규 약자를 제안하려면 반드시 이 표를 업데이트하는 PR을 동반합니다. PR 없이 본문에만 추가된 약자는 **무효**로 간주합니다.

> [!tip] 확장 여유
> 현재 17종 사용 중, 예약어 14종 제외. 알파벳 3자 조합 = 17,576종 중 남은 공간은 충분하지만, 발음·의미·혼동 가능성을 우선합니다.
