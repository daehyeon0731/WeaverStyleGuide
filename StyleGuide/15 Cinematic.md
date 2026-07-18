---
tags: [style-guide, cinematic, unreal]
aliases: ["시네마틱"]
roles: [animator, lighter, vfx, compositor]
---

# 🎬 시네마틱

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 애니메이터, 라이팅 아티스트, VFX 아티스트, 합성 아티스트
> **내용:** 시네마틱 프로젝트의 콘텐츠 브라우저 구조, EP/S/C 디렉토리 구조, 레벨 네이밍, 에셋 사용 범위 규칙, 시퀀서 명명법

---

> [!info] 관련 문서
> - [[11 Unreal Common]] — 언리얼 엔진 공통 규칙 (Developers, Core, BP)
> - [[13 Asset Library Management]] — 에셋 라이브러리 관리 프로젝트
> - [[05 Naming Rules]] — PascalCase 및 명명 규칙
> - [[StyleGuide/DirectoryRules/01 Common Rules]] — 서버별 디렉토리 구조
> - [[DirectoryRules/UnrealEngine/05 Cinematic]] — UE 시네마틱 Content 구조
> - [[FileRules/UnrealEngine/04 Cinematic]] — UE 시네마틱 파일(시퀀서·레벨) 명명
> - [[DirectoryRules/WeaverCinematic/01 Campaign]] — 캠페인 콘텐츠 규칙 (캠페인·카테고리·번호)
> - [[16 Sequencer Color]] — 시퀀서 컬러 가이드
> - [[14 Media Rules]] — 미디어 에셋 관리
> - [[19 Glossary]] — MSEQ, CSEQ, SSEQ 정의

---

## 1. 시네마틱 프로젝트 개요

시네마틱 프로젝트는 ==포스트 프로덕션 작업==을 위한 프로젝트입니다. 에셋(캐릭터, 프랍, 배경 등)은 모두 라이브러리 관리 프로젝트에서 이주합니다.

> [!info] 라이브러리 관리 프로젝트
> 에셋 제작 및 관리는 [[13 Asset Library Management]]를 참조하세요. 라이브러리 관리 프로젝트(BackgroundVFX, CharacterProp)에서 완성된 에셋만 시네마틱 프로젝트로 이주됩니다.

### 1.1. Content/ 최상위 구조

```
Content/
├── 📁Weaver/                     ← 이주 에셋 루트 (라이브러리와 경로 동일)
│   └── 📁Asset/
│       ├── 📁Character/ ...
│       ├── 📁Prop/ ...
│       ├── 📁Background/ ...
│       ├── 📁VFX/
│       └── 📁Core/
├── 📁WeaverCinematic/            ← 시네마틱 작업 루트 (시리즈 + 캠페인 통합)
│   ├── 📁EP07/ ...               ← 시리즈 (에피소드)
│   └── 📁PreDebut/ ...           ← 캠페인 (코드네임)
├── 📁Developers/                                 ← 개인 로컬 에셋
└── (엔진 디폴트 디렉토리: MSPreset 등)              ← 이동 금지
```

> [!note] 두 루트를 분리하는 이유
> 이주 에셋은 `Weaver/`에 보관하여 라이브러리 프로젝트와 ==경로를 동일하게 유지==합니다. 경로가 같아야 이주 시 에셋 참조가 끊기지 않습니다. 시네마틱 작업 구조는 `WeaverCinematic/`에 분리하여 라이브러리 에셋과 시네마틱 고유 에셋을 명확히 구분합니다. 시리즈(`EP##`)와 캠페인(코드네임)이 같은 루트를 공유합니다.

> [!warning] 엔진 디폴트 디렉토리
> ==MSPreset== 등 엔진이 자동 생성하는 디렉토리는 이동하지 않습니다. 폴리지 에셋 등을 다른 디렉토리로 옮기면 참조가 깨지는 경우가 잦기 때문입니다.

> [!info] Developers 규칙
> 서버별 Developers 규칙, 아카이빙 시 삭제 정책 등은 [[11 Unreal Common#1.1. 개인 로컬 에셋 (`📁Developers`)|11 Unreal Common]]을 참조하세요.

---

### 1.2. Asset/ — 이주 에셋

라이브러리 관리 프로젝트의 계층 구조를 ==그대로 유지==하여 이주합니다. Core, VFX 등 라이브러리 프로젝트의 모든 디렉토리가 포함됩니다.

```
📁Weaver/
└── 📁Asset/
    ├── 📁Character/
    │   └── 📁CharacterName/
    │       ├── 📁Basic/
    │       └── 📁VariationName/
    ├── 📁Prop/
    │   └── 📁PropName/
    │       ├── 📁Basic/
    │       └── 📁VariationName/
    ├── 📁Background/
    │   └── 📁BackgroundName/
    │       ├── 📁Basic/
    │       └── 📁VariationName/
    ├── 📁VFX/
    │   └── 📁FXName/
    │       └── 📁FXVariation/
    └── 📁Core/
```

> [!quote] 구조 동일 원칙
> 라이브러리와 시네마틱 프로젝트의 에셋 경로가 동일하므로 ==이주 시 에셋의 무결성==을 담보할 수 있습니다.

> [!warning] 이주 방향
> 라이브러리 → 시네마틱 프로젝트 방향이 원칙입니다. 시네마틱 프로젝트 → 라이브러리 방향의 이주는 ==지양==합니다.

> [!info] 상세 구조
> 에셋 카테고리별 에셋 타입 디렉토리 구성은 [[13 Asset Library Management#CharacterProp 콘텐츠 브라우저 구조|라이브러리 관리 프로젝트]]를 참조하세요.

---

## 2. 디렉토리 구조

시네마틱 프로젝트는 콘텐츠 성격에 따라 **시리즈(에피소드 기반)**와 **캠페인(코드네임 기반)** 두 가지 구조로 운영됩니다.

> [!info] 상세 구조 문서
> 디렉토리·파일 명명 전체 규칙은 아래 전용 문서에서 관리합니다.
> - [[DirectoryRules/UnrealEngine/05 Cinematic]] — UE 시네마틱 Content 구조
> - [[FileRules/UnrealEngine/04 Cinematic]] — UE 시네마틱 파일(시퀀서·레벨) 명명
> - [[DirectoryRules/WeaverCinematic/01 Campaign]] — 캠페인 콘텐츠 공통 규칙 (캠페인·카테고리·번호)

> [!note] 공통 규칙
> 두 구조 모두 컷 디렉토리(`C####`) 내부는 동일하게 구성됩니다.
> ```
> C0010/
> ├── 📄CSEQ_...                        컷 시퀀스 (C 바로 아래)
> ├── 📁Animation/                      애니메이션 에셋 (abc, fbx)
> ├── 📁VFX/                            컷 전용 단발성 VFX
> └── 📁Subsequence/                    컷 서브시퀀스 (SSEQ)
>     ├── SSEQ_..._ANIM
>     ├── SSEQ_..._LGT
>     ├── SSEQ_..._CAM
>     ├── SSEQ_..._VFX
>     ├── SSEQ_..._Sound
>     ├── SSEQ_..._LayoutAdjust
>     └── SSEQ_..._Media
> ```

> [!note] 리테이크 관리
> `Animation/` 디렉토리에는 ==현재 Publish 버전의 알렘빅만== 보관합니다.
> 알렘빅 데이터는 에피소드당 30GB 이상 발생하므로, 이전 버전은 서버의 `Revision/` 디렉토리에서 관리하고 UE 프로젝트에는 보관하지 않습니다.
> 리비전 이력은 파일명이 아닌 ==서버 디렉토리 구조==(`Animation/Publish/v003/`, `Revision/v001/`)가 관리합니다.
>
> ```
> Animation/
> └── AS_EP07_S08_C0010_WEVR_CHR_Daehyeon.abc    현재 Publish 버전
> ```

---

### 2.1 시리즈 (에피소드 기반)

*(애니메이션 시리즈 등)*

```
📁WeaverCinematic/
│
└── 📁EP07/                                            에피소드
    ├── 📁S07/                                         씬
    ├── 📁S08/                                         씬
    │   ├── 📄MSEQ_WEVR_EP07_S08                      마스터 시퀀스 (S 바로 아래)
    │   ├── 📁Map/                                     레벨 파일 (ML, SL)
    │   ├── 📁Subsequence/                             씬 전체 서브시퀀스
    │   │   ├── SSEQ_WEVR_EP07_S08_ANIM               씬 단위 애니메이션
    │   │   └── SSEQ_WEVR_EP07_S08_VFX                씬 단위 VFX
    │   ├── 📁VFX/                                     씬 전체 단발성 VFX
    │   ├── 📁C0010/                                   컷
    │   │   ├── 📄CSEQ_WEVR_EP07_S08_C0010            컷 시퀀스
    │   │   ├── 📁Animation/                           애니메이션 에셋
    │   │   ├── 📁VFX/                                 컷 전용 VFX
    │   │   └── 📁Subsequence/                         컷 서브시퀀스
    │   └── 📁C0020/                                   컷
    └── 📁S09/                                         씬
```

> [!note] EP 레벨
> `EP07/` 하위에는 씬 디렉토리(`S##`)만 위치합니다. EP 레벨에 별도 파일은 없습니다.

> [!note] 씬 단위 Subsequence
> `S##/Subsequence/`는 씬 전체에 걸쳐 훅업이 맞아야 하는 요소를 담습니다.
> 씬 전반에 걸친 캐릭터 이동, VFX, MSEQ 미디어 트랙용 서브시퀀스 등이 이에 해당합니다.

---

### 2.2 캠페인 (코드네임 기반)

*(버추얼 아이돌, 스트리머 등)*

캠페인 프로젝트는 ==캠페인 코드네임==을 최상위로 두고, 그 아래에 ==콘텐츠 카테고리 디렉토리==(정식 명칭, `Shorts/`)와 ==콘텐츠 번호 디렉토리==(`CT##`)가 차례로 위치합니다. 시퀀서·파일명에서는 카테고리를 ==3자 코드==(`SRT`)로 표기합니다.

```
📁WeaverCinematic/
│
└── 📁PreDebut/                                        캠페인 코드네임
    └── 📁Shorts/                                      콘텐츠 카테고리 (정식 명칭)
        └── 📁CT01/                                    콘텐츠 번호 (CT##)
            └── 📁S01/                                 씬
                ├── 📄MSEQ_WEVR_PreDebut_SRT_CT01_S01
                ├── 📁Map/
                ├── 📁Subsequence/
                ├── 📁VFX/
                ├── 📁C0010/
                │   ├── 📄CSEQ_WEVR_PreDebut_SRT_CT01_S01_C0010
                │   ├── 📁Animation/
                │   ├── 📁VFX/
                │   └── 📁Subsequence/
                └── 📁C0020/
```

> [!note] 콘텐츠 식별 — 캠페인 3토큰 분리 체계
> 시퀀서·파일명에서 캠페인 콘텐츠는 ==`{캠페인코드네임}_{카테고리코드}_{CT##}` 3개 토큰==으로 식별합니다 (`PreDebut_SRT_CT01`). 구 융합 토큰(`SRT01`)은 ==폐지==되었습니다.
> - 카테고리 코드는 3자(`SRT`), 콘텐츠 번호는 `CT` 마커 + 2자리(`CT01`)이며, 번호는 ==캠페인별×카테고리별==로 `01`부터 순차 부여합니다.
> - 경로와 토큰은 ==완전 1:1==입니다: `PreDebut↔PreDebut` · `Shorts↔SRT`(풀네임↔코드) · `CT01↔CT01` · `S01↔S01` · `C0010↔C0010`.
> - 시리즈는 단일 토큰 `EP07`이 같은 자리를 맡습니다 — 콘텐츠 식별 구간의 토큰 수는 형식별로 다릅니다(시리즈 1 · 캠페인 3).
> - 캠페인 코드네임은 축약 없이 그대로 쓰는 것이 기본이며, 선택 규칙인 ==대문자 4자 축약 코드==(`PDBT`, 전부 아니면 전무 — 디렉토리는 항상 코드네임)는 [[DirectoryRules/WeaverCinematic/01 Campaign|Campaign 규칙]]이 정본입니다. 콘텐츠 제목·공개일은 ==Weaver DB==가 관리합니다.

> [!note] YYYYMMDD 접두 은퇴
> 디렉토리의 `YYYYMMDD_` 날짜 접두는 ==은퇴==했습니다. 충돌 회피와 시계열 정렬은 ==콘텐츠 번호==(발번 순서)가 흡수하고, 공개일은 ==Weaver DB==가 관리합니다. 날짜·제목 토큰은 디렉토리·시퀀서·파일명 어디에도 넣지 않습니다.

> [!note] 레벨별 의미 비교

| 레벨 | 시리즈 | 캠페인 |
|------|--------|----------|
| 1st | `EP07` (에피소드) | 캠페인 코드네임 (`PreDebut`) |
| 2nd | `S08` (씬) | 콘텐츠 카테고리 (`Shorts`) |
| 3rd | `C####` (컷) | 콘텐츠 번호 (`CT01`) |
| 4th | — | `S##` (씬) |
| 5th | — | `C####` (컷) |

---

### 2.3 콘텐츠 카테고리

캠페인 콘텐츠 카테고리는 ==디렉토리 계층이자 파일명 토큰==입니다. 디렉토리에서는 ==정식 명칭==(`Shorts/`, `MusicVideo/` 등)을, 시퀀서·파일명에서는 ==3자 코드==(`SRT`, `MSV` 등)를 사용하며 둘은 1:1로 대응합니다(풀네임↔코드). 카테고리 13종(정식 명칭·코드)과 콘텐츠 번호(`CT##`) 부여 규칙은 [[DirectoryRules/WeaverCinematic/01 Campaign|Campaign 규칙]]에서 관리합니다.

---

## 3. 레벨 구성

라이브러리 관리 프로젝트에서 복제된 ==메인레벨(ML)과 서브레벨(SL)==로 구성됩니다.

**메인레벨(ML):**

```
ML_EP07_S08_BackgroundName_Variation
```

> [!tip] 복수 메인레벨
> 하나의 씬에 메인레벨이 복수 개일 수 있습니다. 씬 구분은 공간(Background) 단위이지만, 회상 장면이나 합성용 그린스크린 등 ==다른 공간이 필요한 경우== 별도의 메인레벨을 추가합니다.

> [!example]- 복수 메인레벨 예시
> ```
> 📁Map/
> ├── 📄ML_EP07_S08_CityStreet_Basic          ← 메인 배경
> ├── 📄ML_EP07_S08_GreenScreen_Basic         ← 합성용 그린스크린
> └── 📄ML_EP07_S08_ChildhoodHome_Basic       ← 회상 장면
> ```

**서브레벨(SL):**

```
SL_EP07_S08_BackgroundName_Variation_Type
```

서브레벨 타입은 라이브러리 관리 프로젝트의 서브레벨을 그대로 사용합니다.

| 타입 | 용도 |
|------|------|
| `_LGT` | 환경 라이팅 |
| `_VFX` | 환경 VFX |
| `_구역이름` | 배경 구역 분할 (대규모 배경) |

> [!example]- 서브레벨 예시
> ```
> 📁Map/
> ├── 📄ML_EP07_S08_CityStreet_Basic
> ├── 📄SL_EP07_S08_CityStreet_Basic_LGT
> ├── 📄SL_EP07_S08_CityStreet_Basic_VFX
> ├── 📄SL_EP07_S08_CityStreet_Basic_Market       ← 시장 구역
> └── 📄SL_EP07_S08_CityStreet_Basic_Alley         ← 골목 구역
> ```

> [!note] 시네마틱 연출 라이팅 — 배치 방식 확정
> 기본 배경 라이트는 `SL_LGT` 서브레벨에, 연출 라이트(키/림/필)는 `SSEQ_LGT`에 ==Spawnable==로 배치하고, 레벨에 이미 있는 라이트·환경 요소의 컷별 조절은 ==Possessable== 트랙으로 제어합니다. 상세 → [[35 Lighting Pipeline]]

---

## 4. 에셋 사용 범위 규칙

시네마틱 프로젝트에서 단발성으로 생성하는 에셋(VFX, Animation 등)은 ==사용 범위에 따라 배치 위치가 결정==됩니다.

| 사용 범위 | 배치 위치 | 예시 |
|-----------|-----------|------|
| ==컷== | `C0010/` 하위 | 해당 컷에서만 사용하는 VFX, Animation |
| ==씬== | `S08/` 하위 | 해당 씬 내 여러 컷에서 공유하는 VFX |
| ==씬 초과== | ❌ 라이브러리로 이주 | 여러 씬에서 사용 → 단발성이 아닌 라이브러리 에셋 |

> [!warning] 씬 경계를 넘지 않는다
> 단발성 에셋이 ==씬을 넘어 사용==되는 경우, 그것은 더 이상 단발성이 아닙니다. 반드시 라이브러리 관리 프로젝트로 이주하여 정식 에셋으로 관리해야 합니다.

> [!note] 사용 범위 기반 배치 원칙
> `Animation/`이 컷별로 `C0010/Animation/`에 분리되어 있듯이, VFX 등 다른 에셋 타입도 동일한 원칙을 따릅니다. 이 원칙의 이유:
> 1. **통일성** — 모든 에셋 타입이 동일한 사용 범위 규칙을 따름
> 2. **정리 안전성** — 컷이 삭제·리테이크될 때 해당 컷의 에셋만 처리하면 됨
> 3. **디렉토리 위치 = 의미** — [[19 Glossary]]의 Animation 배치 원칙과 동일. 위치가 곧 사용 범위를 결정함
> 4. **작업자 편의는 도구로 해결** — 물리적 폴더 구조는 논리적 일관성을 우선하고, 작업자 뷰는 에디터나 CineWeaver에서 제공

> [!tip] 추가 에셋 타입 디렉토리
> `VFX/`와 `Animation/`은 기본 구조에 포함됩니다. 이 외의 에셋 타입이 필요한 경우, 사용 범위에 맞는 위치에 에셋 타입 디렉토리를 추가할 수 있습니다.

> [!example]- 추가 에셋 타입이 필요한 상황 예시
> ```
> 📁S08/
> ├── 📁VFX/                    ← 씬 전체에서 사용하는 VFX
> ├── 📁Media/                  ← 씬 전용 미디어 에셋
> ├── 📁C0010/
> │   ├── 📁Animation/
> │   ├── 📁VFX/                ← 이 컷에서만 사용하는 VFX
> │   ├── 📁Media/              ← 이 컷에서만 사용하는 미디어
> │   └── 📄CSEQ
> ```
> 예: 특정 씬에서만 사용하는 미디어 소스, 컷 전용 애니메이션 몽타주 등. 다만 이러한 경우가 반복된다면 라이브러리 에셋으로 전환을 검토해야 합니다.

---

## 5. 캐릭터 명명법

캐릭터를 지칭할 때에는 제작 인원들의 합의에 따라 이름을 그대로 사용할지, 이니셜을 사용할지 결정합니다.

### 이름을 그대로 사용하는 경우

기본 명명법에 따라 ==PascalCase==를 사용합니다.

> [!example]- 예시
> | 캐릭터 |
> |--------|
> | `Chibi` |
> | `Siru` |
> | `Oing` |

### 이니셜을 사용하는 경우

모든 캐릭터들은 합의된 글자수에 맞추어 ==모두 대문자==로 작성합니다.

> [!example]- 예시
> | 이름 | 이니셜 |
> |------|--------|
> | DoMinSeong | `DMS` |
> | Nida | `NDN` |
> | Ferderic | `FDR` |

---

## 6. 언리얼 시퀀서 명명법

시퀀서 에셋은 역할에 따라 세 가지로 구분합니다. 상세 정의는 [[19 Glossary#3. 언리얼 엔진 시퀀서|용어집]]을 참조하세요.

| 구분 | Prefix | 역할 |
|------|--------|------|
| ==MSEQ== | `MSEQ_` | 씬 전체를 담는 마스터 시퀀스 |
| ==CSEQ== | `CSEQ_` | 컷 단위 시퀀스 |
| ==SSEQ== | `SSEQ_` | 타입별 서브시퀀스 |

### SSEQ 타입

| 타입 | 용도 |
|------|------|
| `ANIM` | 캐릭터·오브젝트 애니메이션 |
| `LGT` | 라이팅 |
| `CAM` | 카메라 |
| `VFX` | 이펙트 |
| `Sound` | 사운드 |
| `LayoutAdjust` | 레이아웃 조정 |
| `Media` | 미디어 트랙 |

### 시리즈 예시

> [!example]- 에피소드 기반
> ```
> MSEQ_WEVR_EP07_S08
> CSEQ_WEVR_EP07_S08_C0010
> SSEQ_WEVR_EP07_S08_C0010_ANIM
> SSEQ_WEVR_EP07_S08_ANIM              ← 씬 단위 SSEQ (Subsequence/ 내)
> ```

### 캠페인 예시

> [!example]- 뮤직비디오
> ```
> MSEQ_WEVR_PreDebut_MSV_CT01_S01
> CSEQ_WEVR_PreDebut_MSV_CT01_S01_C0010
> SSEQ_WEVR_PreDebut_MSV_CT01_S01_C0010_ANIM
> ```

> [!example]- 쇼츠
> ```
> MSEQ_WEVR_PreDebut_SRT_CT01_S01
> CSEQ_WEVR_PreDebut_SRT_CT01_S01_C0010
> SSEQ_WEVR_PreDebut_SRT_CT01_S01_C0010_ANIM
> ```

> [!info] 시퀀서 명명 전체 규칙
> 카테고리 코드 13종, 콘텐츠 식별 구간 구성 원칙 등 시퀀서 명명 전체 규칙은 [[FileRules/UnrealEngine/04 Cinematic]]을 참조하세요.

### 주의 사항

> [!warning] 시퀀서 명명 주의
> - 캐릭터 이니셜이나 테마 등으로 분류하며, `v003` 등 버전 표기는 사용하지 않습니다.
> - 캐릭터 이름을 제외한 모든 이름은 ==줄여서 사용하지 않습니다.==
