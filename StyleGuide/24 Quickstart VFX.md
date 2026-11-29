---
tags: [style-guide, quickstart, roles/vfx]
aliases: ["VFX 퀵스타트", "이펙트 퀵스타트"]
roles: [vfx]
---

# ✨ VFX 퀵스타트

> [[00 Index|← 목차로 돌아가기]]
> [[01 Quickstart|← 퀵스타트 목록으로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** VFX 아티스트 (내부 작업자)
> **내용:** VFX 소속 분류, 폴더 구조, 에셋 명명, 파이프라인 워크플로우

---

> [!info] 관련 문서 (심층 학습)
> - [[11 Unreal Common]] — VFX 소속 규칙 (BackgroundVFX vs CharacterProp)
> - [[13 Asset Library Management]] — VFX 폴더 구조 (Niagara)
> - [[Cinematic Structure]] — 일회성 VFX 사용 범위 규칙 (씬 vs 컷)
> - [[Sequencer Naming and Color]] — 시퀀서 VFX 트랙 컬러

---

## VFX 소속 분류

VFX 에셋은 성격에 따라 두 라이브러리 관리 프로젝트 중 하나에 소속됩니다.

| 프로젝트 | 소속 VFX |
|---------|----------|
| ==BackgroundVFX== | 배경 전용 VFX (불, 비, 안개, 낙엽 등 환경 이펙트) |
| ==CharacterProp== | 캐릭터·프랍 전용 VFX (마법 이펙트, 캐릭터 연기 등) |

> [!warning] 소속 분류는 VFX 제작 시작 전에 확정합니다. 분류에 따라 저장 경로와 이주 대상이 달라집니다.

---

## VFX 폴더 구조

### BackgroundVFX 프로젝트 내 VFX

배경 VFX는 두 위치에 배치됩니다. Variation에 종속된 이펙트는 해당 Variation 하위에, 재사용 가능한 라이브러리 이펙트는 `Asset/VFX/` 카테고리에 배치됩니다.

```
Content/
└── Weaver/
    └── Asset/
        ├── Background/
        │   └── BackgroundName/
        │       ├── Basic/
        │       │   └── VFX/           ← 이 배경의 기본 이펙트
        │       │       └── FXName/
        │       │           ├── Niagara/
        │       │           ├── Material/
        │       │           ├── Texture/
        │       │           └── StaticMesh/ (선택)
        │       └── VariationName/
        │           └── VFX/           ← 해당 Variation 전용 이펙트
        │               └── FXName/
        │                   ├── Niagara/
        │                   ├── Material/
        │                   ├── Texture/
        │                   └── StaticMesh/ (선택)
        └── VFX/                        ← 배경 무관 라이브러리 이펙트
            └── FXName/
                └── FXVariation/
                    ├── Niagara/
                    ├── Material/
                    ├── Texture/
                    └── StaticMesh/ (선택)
```

### CharacterProp 프로젝트 내 VFX

캐릭터·프랍 전용 VFX는 해당 에셋 디렉토리에 귀속됩니다. `Asset/VFX/` 카테고리는 존재하지 않습니다.

```
Content/
└── Weaver/
    └── Asset/
        ├── Character/
        │   └── CharacterName/
        │       ├── Basic/
        │       │   └── VFX/       ← 기본 이펙트 (Variation 무관 포함)
        │       │       └── FXName/
        │       └── VariationName/
        │           └── VFX/       ← 이 Variation 전용 이펙트
        │               └── FXName/
        └── Prop/
            └── PropName/
                ├── Basic/
                │   └── VFX/       ← 기본 이펙트 (Variation 무관 포함)
                │       └── FXName/
                └── VariationName/
                    └── VFX/       ← 이 Variation 전용 이펙트
                        └── FXName/
```

### 에셋 귀속 VFX vs 라이브러리 VFX — 구조 차이

`Asset/VFX/` 카테고리에는 `FXName/FXVariation/` 계층이 있지만, 에셋 하위(`Background/Name/Basic/VFX/`)에는 ==`FXName/` 까지만== 존재합니다.

| 위치 | VFX의 역할 | 깊이 |
|------|-----------|------|
| `Asset/VFX/` | ==에셋 카테고리== — Background, Character, Prop과 동급 | `FXName/FXVariation/` |
| `Background/Name/Basic/VFX/` | ==에셋 타입 디렉토리== — StaticMesh, Material과 동급 | `FXName/` |

> [!note] 왜 에셋 귀속 VFX에는 Variation 레벨이 없는가?
> 에셋 하위의 `VFX/`는 `StaticMesh/`, `Material/`과 같은 ==에셋 타입 디렉토리==입니다. StaticMesh/ 아래에 Variation 레벨이 없듯이, VFX/ 아래에도 Variation 레벨이 없는 것이 일관된 구조입니다. 같은 배경 안에서 이펙트 변형이 필요하면 ==이름으로 구분==합니다 (`Rain_Light`, `Rain_Heavy`).

> [!tip] 실무 판단 기준
> 대부분의 환경 이펙트(비, 안개, 불 등)는 다른 배경에서도 재사용할 수 있으므로, ==`Asset/VFX/`에 라이브러리 에셋으로 배치==하는 것이 일반적입니다. 에셋 하위 VFX(`Background/Name/Basic/VFX/`)는 해당 배경에서만 의미가 있는 ==고유한 이펙트==에 한해 사용합니다.
> - 라이브러리 VFX → `Asset/VFX/Rain/Heavy/` (어디서든 사용 가능)
> - 에셋 귀속 VFX → `Background/Volcano/Basic/VFX/LavaGlow/` (이 배경에서만 의미 있는 이펙트)

---

## 에셋 명명 규칙

VFX 에셋명은 ==PascalCase==를 사용합니다.

| 에셋 타입 | Prefix | 예시 |
|-----------|--------|------|
| Niagara System | `NS_` | `NS_Rain_Heavy` |
| Niagara Emitter | `NE_` | `NE_RainDrop_Burst` |
| Niagara Sim Cache | `NSC_` | `NSC_Smoke_Ground` |
| Niagara Parameter Collection | `NPC_` | `NPC_Wind_Global` |

> [!info] 전체 Prefix 목록 → [[09 Asset Naming]]

---

## 일회성 VFX vs 라이브러리 VFX

| 구분 | 위치 | 설명 |
|------|------|------|
| **라이브러리 VFX** | BackgroundVFX / CharacterProp 프로젝트 | 재사용 가능한 VFX. 라이브러리에 등록 후 시네마틱으로 이주 |
| **일회성 VFX** | 시네마틱 프로젝트 내 컷/씬 범위 | 해당 씬·컷에서만 사용. 범위 초과 시 라이브러리 이주 검토 |

> [!note] 여러 씬에서 사용되거나 재활용 가능성이 있는 VFX는 처음부터 라이브러리 프로젝트에서 제작합니다.

---

## 전체 파이프라인에서의 위치

```
에셋 제작 → 라이브러리 → 시네마틱 이주 → 애니메이팅 → ██ VFX ██ → 라이팅 → 합성
```

VFX는 ==라이브러리 VFX==(재사용 가능)와 ==일회성 VFX==(시네마틱 전용) 두 경로가 있습니다. 라이브러리 VFX는 에셋 제작 파이프라인과 동일한 흐름(제작 → LDS 검증 → 라이브러리 커밋 → 시네마틱 이주)을, 일회성 VFX는 시네마틱 프로젝트에서 직접 제작합니다.

> [!note] 에셋 제작 흐름
> 에셋 제작(모델링/서피싱 + 리깅/레이아웃)은 모델러·리거가 담당합니다. 각 카테고리별 제작 흐름은 [[21 Quickstart Modeler#에셋 제작 파이프라인 개요|모델러 퀵스타트]]를 참조하세요.

---

## 파이프라인 워크플로우 (VFX)

```
1. VFX 소속 확인
   - 배경 전용 → BackgroundVFX
   - 캐릭터·프랍 전용 → CharacterProp
        ↓
2. 라이브러리 프로젝트에서 Niagara System 제작
   - FXName/ 폴더 구조 준수
   - Niagara/, Material/, Texture/ 분리
        ↓
3. 씬 통합 테스트
   - 시네마틱 프로젝트에서 배치·동작 확인
        ↓
4. 컨펌 후 라이브러리 커밋
        ↓
5. 시네마틱 프로젝트로 이주
```

---

## 납품 전 체크리스트

> [!tip] 체크리스트
> - [ ] VFX 소속 확인 (BackgroundVFX vs CharacterProp)
> - [ ] FXName/ 폴더 구조 준수
> - [ ] 에셋명 PascalCase, `NS_` / `NE_` Prefix 확인
> - [ ] 씬 통합 테스트 완료
> - [ ] 라이브러리 커밋 완료
> - [ ] 시네마틱 프로젝트 이주 완료
