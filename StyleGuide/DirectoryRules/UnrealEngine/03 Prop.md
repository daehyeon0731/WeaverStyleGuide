---
tags: [style-guide, directory, unreal, prop]
aliases: ["UE 프랍 구조"]
roles: [lighter]
---

# 🪑 언리얼 엔진 프랍 에셋 구조

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 라이터
> **내용:** 언리얼 엔진 CharacterProp 프로젝트 내 프랍 에셋의 Content 구조
> **전제:** [[StyleGuide/DirectoryRules/01 Common Rules]]와 [[StyleGuide/FileRules/01 Common Rules]]의 공통 규칙, [[11 Unreal Common]]의 공통 준수 사항을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/DirectoryRules/01 Common Rules]] — 디렉토리 공통 명명 규칙
> - [[DirectoryRules/UnrealEngine/01 Common Rules]] — 언리얼 엔진 디렉토리 공통 규칙
> - [[11 Unreal Common]] — 언리얼 공통 준수 사항
> - [[DirectoryRules/DCCSource/03 Prop]] — DCC 프랍 구조

---

> [!note] 소속 프로젝트
> 프랍 에셋은 ==CharacterProp== 프로젝트에 속합니다. 오브젝트 단위 에셋과 관련 VFX를 함께 묶기 위함입니다.

---

## 1. Content 구조

```
Content/
└── Weaver/
    └── Asset/
        └── Prop/
            └── PropName/
                ├── Basic/
                │   ├── StaticMesh/
                │   ├── Material/
                │   │   └── Utility/ (선택)
                │   ├── Texture/
                │   ├── Rig/
                │   └── VFX/ (선택 — 기본 이펙트)
                │       └── FXName/
                │           ├── Niagara/
                │           ├── Material/
                │           ├── Texture/
                │           └── StaticMesh/ (선택)
                └── VariationName/
                    ├── StaticMesh/
                    ├── Material/
                    │   └── Utility/ (선택)
                    ├── Texture/
                    ├── Rig/
                    └── VFX/ (선택 — 이 Variation 전용 이펙트)
                        └── FXName/
                            ├── Niagara/
                            ├── Material/
                            ├── Texture/
                            └── StaticMesh/ (선택)
```

---

## 2. Variation 케이스

> [!info] Variation 의사결정
> 프랍 에셋의 Variation 디렉토리 생성 기준, 구체적 사례, 페르소나는 DCC 문서를 참조하세요.
> - [[StyleGuide/DirectoryRules/DCCSource/03 Prop#4. Variation 케이스|프랍 Variation 케이스]]
> - [[StyleGuide/DirectoryRules/01 Common Rules#14. ==AssetVariation== 규칙|AssetVariation 공통 규칙]]
>
> DCC에서 Variation 디렉토리를 생성하면, 언리얼 엔진 Content에도 ==동일한 Variation 디렉토리==가 반영됩니다.
