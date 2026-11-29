---
tags: [style-guide, cinematic, unreal]
aliases: ["Cinematic Structure", "시네마틱 구조"]
roles: [animator, lighter, vfx, compositor]
---

# 🎬 시네마틱 구조 (Basic)

> [[Cinematic|← 시네마틱 챕터]]

> [!note] 이 노트는 Basic — 형식 무관 공유 규칙입니다
> 시네마틱 프로젝트의 콘텐츠 브라우저 최상위 구조·이주 에셋·에셋 사용 범위·캐릭터 명명법은 시리즈·캠페인 공통입니다. 형식마다 갈리는 것은 시네마틱 작업 루트 아래 ==콘텐츠 식별 구간 계층==뿐이며, 그 값은 [[Campaign Cinematic|캠페인 콘텐츠 식별 구간]]·[[Episode Cinematic|에피소드 콘텐츠 식별 구간]]에서 정의합니다.

---

> [!info] 관련 정본
> - [[11 Unreal Common]] — 언리얼 엔진 공통 규칙 (Developers, Core, BP)
> - [[13 Asset Library Management]] — 에셋 라이브러리 관리 프로젝트
> - [[05 Naming Rules]] — PascalCase 및 명명 규칙
> - [[19 Glossary]] — 시퀀서·서버 용어
> - [[Sequencer Naming and Color]] · [[Level Composition|레벨 구성]] — 명명·레벨 공유 규칙

---

## 1. 시네마틱 프로젝트 개요

시네마틱 프로젝트는 ==포스트 프로덕션 작업==을 위한 프로젝트입니다. 에셋(캐릭터, 프랍, 배경 등)은 모두 라이브러리 관리 프로젝트에서 이주합니다.

> [!info] 라이브러리 관리 프로젝트
> 에셋 제작 및 관리는 [[13 Asset Library Management]]를 참조하세요. 라이브러리 관리 프로젝트(BackgroundVFX, CharacterProp)에서 완성된 에셋만 시네마틱 프로젝트로 이주됩니다.

---

## 2. Content/ 최상위 구조

시네마틱 프로젝트의 콘텐츠 브라우저는 ==이주 에셋 루트==와 ==시네마틱 작업 루트== 두 개를 분리해 둡니다. 두 루트 모두 프로젝트 코드네임에서 파생합니다 — 이주 에셋은 `{프로젝트코드}/`, 시네마틱 작업은 `{프로젝트코드}Cinematic/`입니다(예시 프로젝트 `Weaver`에서는 `Weaver/`·`WeaverCinematic/`).

```
Content/
├── 📁Weaver/                     ← 이주 에셋 루트 (라이브러리와 경로 동일)
│   └── 📁Asset/
│       ├── 📁Character/ ...
│       ├── 📁Prop/ ...
│       ├── 📁Background/ ...
│       ├── 📁VFX/
│       └── 📁Core/
├── 📁WeaverCinematic/            ← 시네마틱 작업 루트
│   └── (콘텐츠 식별 구간 계층 → 형식별)   ← Identity 노트
├── 📁Developers/                                 ← 개인 로컬 에셋
└── (엔진 디폴트 디렉토리: MSPreset 등)              ← 이동 금지
```

> [!note] 두 루트를 분리하는 이유
> 이주 에셋은 `{프로젝트코드}/`에 보관하여 라이브러리 프로젝트와 ==경로를 동일하게 유지==합니다. 경로가 같아야 이주 시 에셋 참조가 끊기지 않습니다. 시네마틱 작업 구조는 `{프로젝트코드}Cinematic/`에 분리하여 라이브러리 에셋과 시네마틱 고유 에셋을 명확히 구분합니다.

> [!note] 시네마틱 작업 루트는 형식과 무관하게 공유합니다
> 모든 시네마틱 작업이 `{프로젝트코드}Cinematic/` 한 루트를 공유합니다. 루트 바로 아래에서 형식별로 갈리는 ==콘텐츠 식별 구간 계층==(씬·컷까지의 상위 계층)은 각 형식 노트가 정본입니다 → [[Campaign Cinematic|캠페인 콘텐츠 식별 구간]]·[[Episode Cinematic|에피소드 콘텐츠 식별 구간]].

> [!warning] 엔진 디폴트 디렉토리
> ==MSPreset== 등 엔진이 자동 생성하는 디렉토리는 이동하지 않습니다. 폴리지 에셋 등을 다른 디렉토리로 옮기면 참조가 깨지는 경우가 잦기 때문입니다.

> [!info] Developers 규칙
> 서버별 Developers 규칙, 아카이빙 시 삭제 정책 등은 [[11 Unreal Common#1.1. 개인 로컬 에셋 (`📁Developers`)|11 Unreal Common]]을 참조하세요.

### 2.1. DCC 서버와의 루트 통일

시네마틱 컷 소스를 만드는 DCC 서버(Animation·MotionCapture·Sound)도 UE 프로젝트와 ==동일하게 `{프로젝트코드}Cinematic/` 루트에서 시작==합니다. 루트는 통일하고, 그 아래 축만 분기합니다 — ==DCC는 디시플린 축==, ==UE는 콘텐츠/에셋 축==입니다.

```
       DCC 서버 (컷 소스)                    UE 프로젝트
  ─────────────────────────           ─────────────────────────
  📁WeaverCinematic/                   📁WeaverCinematic/
  ├── 📁Animation/                     └── (콘텐츠 식별 구간 계층)
  ├── 📁MotionCapture/                     └── 📁{씬}/
  └── 📁Sound/                                 └── 📁{컷}/

  ↑ 하위 = 디시플린 축                  ↑ 하위 = 콘텐츠/에셋 축
    (Animation·MotionCapture             (콘텐츠 식별 구간 → 씬 → 컷)
     ·Sound)
```

> [!note] 루트는 통일, 하위 축만 분기
> DCC와 UE는 `{프로젝트코드}Cinematic/`라는 ==루트를 공유==합니다. 갈라지는 지점은 루트 바로 아래입니다 — DCC는 디시플린(Animation·MotionCapture·Sound)을 최상위로 두고, UE는 콘텐츠 식별 구간·씬·컷의 콘텐츠/에셋 계층을 둡니다. UE의 "사용 범위 = 배치 위치"와 DCC의 "퍼블리시 계층 = 적용 범위"는 [[Cinematic/Basic/Section01 Cinematic Structure#4. 에셋 사용 범위 규칙|같은 원칙의 양면]]입니다.

> [!info] 이 루트 통일의 적용 범위
> 위 구조는 ==시네마틱 컷 소스 디시플린(Animation·MotionCapture·Sound)에만== 적용됩니다. 에셋을 제작하는 DCC(Background·Prop·Character)와 라이브러리 구조는 이 규칙과 무관하며 [[13 Asset Library Management]]가 정본입니다.

> [!info] 디시플린별 상세
> 렌더는 DCC 디시플린이 아니라 ==렌더링 드라이브==의 디시플린 폴더에 둡니다([[17 Render Guide]]). Sound의 평면 배치와 Revision/Publish는 해당 디시플린 노트, Animation의 퍼블리시 계층은 [[StyleGuide/DirectoryRules/DCCSource/05 Animation]]을 참조하세요.

---

## 3. Asset/ — 이주 에셋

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

## 4. 에셋 사용 범위 규칙

시네마틱 프로젝트에서 단발성으로 생성하는 에셋(VFX, Animation 등)은 ==사용 범위에 따라 배치 위치가 결정==됩니다.

| 사용 범위 | 배치 위치 | 예시 |
|-----------|-----------|------|
| ==컷== | `C0010/` 하위 | 해당 컷에서만 사용하는 VFX, Animation |
| ==씬== | `S08/` 하위 | 해당 씬 내 여러 컷에서 공유하는 VFX, Animation |
| ==씬 초과== | ❌ 라이브러리로 이주 | 여러 씬에서 사용 → 단발성이 아닌 라이브러리 에셋 |

> [!warning] 씬 경계를 넘지 않는다
> 단발성 에셋이 ==씬을 넘어 사용==되는 경우, 그것은 더 이상 단발성이 아닙니다. 반드시 라이브러리 관리 프로젝트로 이주하여 정식 에셋으로 관리해야 합니다.

> [!note] 사용 범위 기반 배치 원칙
> `Animation/`이 사용 범위에 따라 ==컷 범위는 `C0010/Animation/`, 씬 범위는 `S08/Animation/`==에 놓이듯이, VFX 등 다른 에셋 타입도 동일한 원칙을 따릅니다. 이 원칙의 이유:
> 1. **통일성** — 모든 에셋 타입이 동일한 사용 범위 규칙을 따름
> 2. **정리 안전성** — 컷이 삭제·리테이크될 때 해당 컷의 에셋만 처리하면 됨
> 3. **디렉토리 위치 = 의미** — [[19 Glossary]]의 Animation 배치 원칙과 동일. 위치가 곧 사용 범위를 결정함
> 4. **작업자 편의는 도구로 해결** — 물리적 폴더 구조는 논리적 일관성을 우선하고, 작업자 뷰는 에디터나 CineWeaver에서 제공

> [!note] DCC 서버의 대응 원칙
> 본 절(UE)의 "사용 범위가 배치 위치를 결정한다"는 DCC 서버에서 =="퍼블리시 계층 = 적용 범위"==로 나타납니다 — 씬 범위는 `Animation/{콘텐츠 식별 구간}/{씬}/Publish/`, 컷 범위는 `Animation/{콘텐츠 식별 구간}/{씬}/{컷}/Publish/`입니다. **같은 원칙의 양면**이며, 축만 다릅니다(UE는 에셋 타입 디렉토리, DCC는 최상위 디시플린). → [[StyleGuide/DirectoryRules/DCCSource/05 Animation]]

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

## 5. 캐릭터·공통 명명

캐릭터·공통 명명 → [[Sequencer Naming and Color]]
