---
tags: [style-guide, directory, unreal]
aliases: ["UE 디렉토리 공통 규칙"]
roles: [lighter, animator, vfx, compositor]
---

# 🎮 언리얼 엔진 디렉토리 공통 규칙

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 언리얼 엔진에서 작업하거나 에셋을 올리는 모든 작업자
> **내용:** 언리얼 엔진 프로젝트 내 디렉토리의 공통 규칙 — 에셋 타입 디렉토리, Utility, Core, Developers
> **전제:** [[StyleGuide/DirectoryRules/01 Common Rules]]의 디렉토리 공통 규칙을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/DirectoryRules/01 Common Rules]] — 디렉토리 공통 규칙
> - [[11 Unreal Common]] — 언리얼 공통 준수 사항 (편집 제한, 블루프린트 상속 등)
> - [[13 Asset Library Management]] — 에셋 라이브러리 관리

> [!info] 에셋 카테고리별 구조
> - [[DirectoryRules/UnrealEngine/02 Background]] — 배경
> - [[DirectoryRules/UnrealEngine/03 Prop]] — 프랍
> - [[DirectoryRules/UnrealEngine/04 Character]] — 캐릭터
> - [[DirectoryRules/UnrealEngine/05 Cinematic]] — 시네마틱
> - [[DirectoryRules/UnrealEngine/06 VFX]] — VFX

---

## 1. 에셋 타입 디렉토리

Variation 디렉토리 아래에 에셋 타입별 디렉토리를 생성합니다. 카테고리마다 구성이 다릅니다.

| 디렉토리 | 포함 에셋 | 사용 카테고리 |
|---------|----------|-------------|
| `StaticMesh/` | 스태틱 메시 (`.fbx`, `.uasset`) | Background, Prop, VFX(선택) |
| `Rig/` | 스켈레탈 메시 + 리그 | Character, Prop |
| `Animation/` | 재사용 루프 애니메이션 (Idle, Walk 등) | Character |
| `Material/` | 머티리얼, 머티리얼 인스턴스 | 전체 |
| `Texture/` | 텍스처 | 전체 |
| `Niagara/` | 나이아가라 시스템, 이미터 | VFX |
| `VFX/` | VFX 서브 디렉토리 (에셋 내장 이펙트) | Background, Character, Prop |

> [!note] 단수형 원칙
> 모든 에셋 타입 디렉토리는 ==단수형==을 사용합니다 (`Material/`, `Texture/`). [[StyleGuide/DirectoryRules/01 Common Rules#5. ==기능적 분류== 원칙|기능적 분류 원칙]]에 따릅니다.

> [!warning] 복수형 예외 — 없음
> 언리얼 엔진 기본 템플릿에서 `Textures/`, `Materials/` 등 복수형을 사용하는 경우가 있으나, Weaver 스타일가이드에서는 ==모든 디렉토리를 단수형으로 통일==합니다. 언리얼 기본 구조와 Weaver 구조가 혼재되지 않도록 주의합니다.

---

## 2. Utility 디렉토리

> [!note] Utility의 역할
> `Utility/`는 ==기존 에셋 타입 디렉토리에 분류하기 어려운 에셋==을 보관하는 선택적 디렉토리입니다.

### 2.1 사용 가능 위치

| 위치 | 용도 | 예시 |
|------|------|------|
| `Variation/Utility/` | Variation 레벨의 범용 유틸리티 에셋 | DataTable, DataAsset, Curve |
| `Variation/Material/Utility/` | 머티리얼 전용 유틸리티 | Material Parameter Collection, Material Function |

### 2.2 사용 기준

> [!warning] Utility 남용 금지
> `Utility/`는 ==분류가 모호할 때만== 사용합니다. 아래 경우에는 사용하지 않습니다:
> - 머티리얼 인스턴스 → `Material/`에 배치
> - 텍스처 → `Texture/`에 배치
> - 나이아가라 이미터 → `Niagara/`에 배치

> [!note] Misc보다 Utility
> `Misc/`, `Other/`, `Etc/` 등의 이름은 사용하지 않습니다. ==`Utility`==가 기능적 역할을 더 정확하게 표현합니다.

---

## 3. Core 디렉토리

각 언리얼 프로젝트(BackgroundVFX, CharacterProp, 시네마틱)는 자체 `Core/`를 보유합니다.

```
Content/Weaver/Asset/
└── Core/
    ├── Discard/
    ├── MaterialLibrary/
    │   └── Utility/
    └── Blueprint/
        ├── BlueprintLibrary/
        └── Utility/
```

| 디렉토리 | 역할 |
|---------|------|
| `Discard/` | 삭제 예정 에셋의 임시 보관소. 종속성 정리 후 삭제 |
| `MaterialLibrary/` | 마스터 머티리얼, 공유 머티리얼 함수 |
| `Blueprint/BlueprintLibrary/` | 부모 블루프린트 클래스 |

> [!danger] Core 무단 편집 금지
> `Core/`와 `MaterialLibrary/` 내 콘텐츠의 무단 편집을 금지합니다. 블루프린트는 ==상속하여 사용==합니다. 복제 시 부모 클래스의 업데이트가 전파되지 않습니다. 상세는 [[11 Unreal Common]]을 참조하세요.

---

## 4. Developers 디렉토리

> [!note] 개인 로컬 에셋
> `Content/Developers/작업자명/`에 개인 에셋을 보관합니다. `Asset/`으로 이동 시 스타일가이드를 준수해야 합니다.

| 서버 | 커밋 | 비고 |
|------|:----:|------|
| 작업자서버 | ✅ | 자유 |
| 라이브러리서버 | ❌ | Developers 커밋 거부 |
| 시네마틱 프로젝트 | ⚠️ | 프로젝트 에셋 → `Developers/` 종속 금지. `Developers/` → 프로젝트 에셋은 허용(문제는 작업자 책임) |

> [!danger] 아카이빙 시 삭제
> 프로젝트 아카이빙 과정에서 ==`Developers/`는 무조건 삭제== 후 진행합니다.

---

## 5. ExternalAsset 디렉토리

> [!warning] Background 전용
> `ExternalAsset/`은 ==Background 에셋에서만== 사용합니다. 외부 에셋(마켓플레이스, 외주 납품 등)의 원본 디렉토리 구조를 ==그대로 반영==합니다. 종속성이 꼬이거나 끊어지는 것을 방지하기 위함입니다.
>
> 다른 카테고리(Character, Prop, VFX)에서는 사용하지 않습니다.
