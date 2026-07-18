---
tags: [style-guide, directory, unreal, character]
aliases: ["UE 캐릭터 구조"]
roles: [lighter, animator]
---

# 🧑 언리얼 엔진 캐릭터 에셋 구조

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 라이터, 애니메이터
> **내용:** 언리얼 엔진 CharacterProp 프로젝트 내 캐릭터 에셋의 Content 구조
> **전제:** [[StyleGuide/DirectoryRules/01 Common Rules]]와 [[StyleGuide/FileRules/01 Common Rules]]의 공통 규칙, [[11 Unreal Common]]의 공통 준수 사항을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/DirectoryRules/01 Common Rules]] — 디렉토리 공통 명명 규칙
> - [[DirectoryRules/UnrealEngine/01 Common Rules]] — 언리얼 엔진 디렉토리 공통 규칙
> - [[11 Unreal Common]] — 언리얼 공통 준수 사항
> - [[DirectoryRules/DCCSource/04 Character]] — DCC 캐릭터 구조

---

> [!note] 소속 프로젝트
> 캐릭터 에셋은 ==CharacterProp== 프로젝트에 속합니다. 오브젝트 단위 에셋과 관련 VFX를 함께 묶기 위함입니다.

---

## 1. Content 구조

```
Content/
└── Weaver/
    └── Asset/
        └── Character/
            └── CharacterName/
                ├── Basic/
                │   ├── Rig/
                │   ├── Animation/       ← 재사용 루프 애니메이션 (Idle, Walk 등)
                │   ├── Material/
                │   │   └── Utility/ (선택)
                │   ├── Texture/
                │   ├── Utility/ (선택)
                │   └── VFX/ (선택 — 기본 이펙트)
                │       └── VFXName/
                │           ├── Niagara/
                │           ├── Material/
                │           ├── Texture/
                │           └── StaticMesh/ (선택)
                └── VariationName/
                    ├── Rig/
                    ├── Animation/
                    ├── Material/
                    │   └── Utility/ (선택)
                    ├── Texture/
                    ├── Utility/ (선택)
                    └── VFX/ (선택 — 이 Variation 전용 이펙트)
                        └── VFXName/
                            ├── Niagara/
                            ├── Material/
                            ├── Texture/
                            └── StaticMesh/ (선택)
```

---

## 2. Variation 케이스

> [!info] Variation 의사결정
> 캐릭터 에셋의 Variation 디렉토리 생성 기준, 구체적 사례, 페르소나는 DCC 문서를 참조하세요.
> - [[StyleGuide/DirectoryRules/DCCSource/04 Character#4. Variation 케이스|캐릭터 Variation 케이스]]
> - [[StyleGuide/DirectoryRules/01 Common Rules#14. ==AssetVariation== 규칙|AssetVariation 공통 규칙]]
>
> DCC에서 Variation 디렉토리를 생성하면, 언리얼 엔진 Content에도 ==동일한 Variation 디렉토리==가 반영됩니다.

---

## 3. Animation 디렉토리

> [!note] Character Animation
> `Animation/`에는 여러 씬에서 반복 사용하는 ==루프 애니메이션==만 보관합니다 (Idle, Walk 등). 시네마틱 전용 일회성 애니메이션은 작업자서버 `Animation/EP/S/C/` 디렉토리에 위치합니다.
