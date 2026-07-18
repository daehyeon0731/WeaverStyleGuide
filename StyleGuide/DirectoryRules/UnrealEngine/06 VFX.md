---
tags: [style-guide, directory, unreal, vfx]
aliases: ["UE VFX 구조"]
roles: [vfx]
---

# ✨ 언리얼 엔진 VFX 구조

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** VFX 아티스트
> **내용:** 언리얼 엔진 내 독립 VFX 에셋의 Content 구조 및 VFX 소속 규칙
> **전제:** [[StyleGuide/DirectoryRules/01 Common Rules]]와 [[StyleGuide/FileRules/01 Common Rules]]의 공통 규칙, [[11 Unreal Common]]의 공통 준수 사항을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/DirectoryRules/01 Common Rules]] — 디렉토리 공통 명명 규칙
> - [[DirectoryRules/UnrealEngine/01 Common Rules]] — 언리얼 엔진 디렉토리 공통 규칙
> - [[11 Unreal Common]] — 에셋 카테고리 스코핑, VFX 소속 규칙
> - [[DirectoryRules/UnrealEngine/02 Background]] — 배경 내장 VFX 구조
> - [[DirectoryRules/UnrealEngine/04 Character]] — 캐릭터 내장 VFX 구조
> - [[DirectoryRules/UnrealEngine/03 Prop]] — 프랍 내장 VFX 구조

---

## 1. VFX 소속 규칙

> [!note] 소속 판단 기준
> VFX는 ==사용 맥락==에 따라 소속 프로젝트가 달라집니다.

| VFX 유형                          | 소속 프로젝트       | 위치                                  |
| ------------------------------- | ------------- | ----------------------------------- |
| 배경에 종속된 환경 VFX (불, 비, 안개 등)     | BackgroundVFX | `Background/BGDName/Variation/VFX/` |
| 캐릭터/프랍에 종속된 VFX                 | CharacterProp | `Character/…/VFX/` 또는 `Prop/…/VFX/` |
| 독립 VFX (재사용 가능, 특정 에셋에 종속되지 않음) | BackgroundVFX | `VFX/FXName/FXVariation/`           |

---

## 2. 독립 VFX Content 구조

```
Content/
└── Weaver/
    └── Asset/
        └── VFX/
            └── FXName/
                └── FXVariation/
                    ├── Niagara/
                    ├── Material/
                    ├── Texture/
                    └── StaticMesh/ (선택)
```

---

## 3. 에셋 내장 VFX 구조

에셋에 종속된 VFX는 해당 에셋의 Variation 디렉토리 안에 `VFX/` 디렉토리로 위치합니다. 상세 구조는 각 에셋 카테고리 문서를 참조하세요:
- [[DirectoryRules/UnrealEngine/02 Background]] — 배경 내장 VFX
- [[DirectoryRules/UnrealEngine/04 Character]] — 캐릭터 내장 VFX
- [[DirectoryRules/UnrealEngine/03 Prop]] — 프랍 내장 VFX

---

## 4. VFX의 Basic Variation

> [!warning] 논의 필요 — 미확정
> VFX에서 `Basic`의 역할이 다른 에셋 카테고리(Character, Prop, Background)와 동일한지 추가 논의가 필요합니다.
>
> **미결 사항:**
> - VFX는 "조형"이 아닌 "효과"이므로, Basic이 "기본 강도/형태"를 의미하는지, "기본 설정"을 의미하는지 정의 필요
> - `FXVariation/`이 `Basic/`을 항상 가져야 하는지, 또는 VFX 특성상 Variation 이름 자체가 효과의 강도나 유형을 직접 나타내는 것이 더 적절한지 검토
> - 예: `Rain/Heavy/`, `Rain/Light/` vs `Rain/Basic/`, `Rain/Heavy/`
>
> 이 규칙은 현업 VFX 아티스트 피드백을 반영하여 확정합니다.
