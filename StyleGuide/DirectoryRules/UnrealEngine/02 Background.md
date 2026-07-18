---
tags: [style-guide, directory, unreal, background]
aliases: ["UE 배경 구조"]
roles: [lighter, vfx]
---

# 🏠 언리얼 엔진 배경 에셋 구조

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 라이터, VFX 아티스트
> **내용:** 언리얼 엔진 BackgroundVFX 프로젝트 내 배경 에셋의 Content 구조
> **전제:** [[StyleGuide/DirectoryRules/01 Common Rules]]와 [[StyleGuide/FileRules/01 Common Rules]]의 공통 규칙, [[11 Unreal Common]]의 공통 준수 사항을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/DirectoryRules/01 Common Rules]] — 디렉토리 공통 명명 규칙
> - [[DirectoryRules/UnrealEngine/01 Common Rules]] — 언리얼 엔진 디렉토리 공통 규칙
> - [[11 Unreal Common]] — 언리얼 공통 준수 사항
> - [[DirectoryRules/DCCSource/02 Background]] — DCC 배경 구조
> - [[DirectoryRules/UnrealEngine/06 VFX]] — VFX 구조

---

> [!note] 소속 프로젝트
> 배경 에셋은 ==BackgroundVFX== 프로젝트에 속합니다. 환경 요소끼리 묶어 참조 관계를 유지하기 위함입니다.

---

## 1. Content 구조

```
Content/
└── Weaver/
    └── Asset/
        └── Background/
            └── BackgroundName/
                ├── Basic/
                │   ├── StaticMesh/
                │   ├── Material/
                │   │   └── Utility/ (선택)
                │   ├── Texture/
                │   ├── Utility/ (선택)
                │   ├── ExternalAsset/ (선택)
                │   └── VFX/ (선택 — 이 배경의 기본 이펙트)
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
                    ├── Utility/ (선택)
                    ├── ExternalAsset/ (선택)
                    └── VFX/ (선택 — 이 Variation 전용 이펙트)
                        └── FXName/
                            ├── Niagara/
                            ├── Material/
                            ├── Texture/
                            └── StaticMesh/ (선택)
```

---

## 2. ExternalAsset 규칙

> [!warning] ExternalAsset 규칙
> - ==Background 전용==입니다. 다른 카테고리에서는 사용하지 않습니다.
> - 외부 에셋의 원본 디렉토리 구조를 ==그대로 반영==합니다. 종속성이 꼬이거나 끊어지는 것을 방지하기 위함입니다.

---

## 3. Core 구조

```
Content/
└── Weaver/
    └── Asset/
        └── Core/
            ├── Discard/
            ├── MaterialLibrary/
            │   └── Utility/
            └── Blueprint/
                ├── BlueprintLibrary/
                └── Utility/
```

> [!note] Core 독립성
> BackgroundVFX 프로젝트는 자체 `Core/`를 보유합니다. 마스터 머티리얼, 블루프린트 부모 클래스, DataTable의 성격이 CharacterProp 프로젝트와 다르기 때문입니다.

---

## 4. Variation 케이스

> [!info] Variation 의사결정
> 배경 에셋의 Variation 디렉토리 생성 기준, 구체적 사례, 페르소나는 DCC 문서를 참조하세요.
> - [[StyleGuide/DirectoryRules/DCCSource/02 Background#4. Variation 케이스|배경 Variation 케이스]]
> - [[StyleGuide/DirectoryRules/01 Common Rules#14. ==AssetVariation== 규칙|AssetVariation 공통 규칙]]
>
> DCC에서 Variation 디렉토리를 생성하면, 언리얼 엔진 Content에도 ==동일한 Variation 디렉토리==가 반영됩니다.
