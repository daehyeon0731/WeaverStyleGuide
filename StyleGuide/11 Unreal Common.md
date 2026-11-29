---
tags: [style-guide, unreal]
aliases: ["언리얼 공통", "언리얼 규칙"]
roles: [modeler, rigger, animator, vfx, lighter, compositor]
---

# 언리얼 엔진 작업자 공통 준수 사항

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 언리얼 엔진에서 작업하거나 에셋을 올리는 모든 작업자
> **내용:** Developers 규칙, Core/MaterialLibrary 편집 제한, 블루프린트 상속 규칙, 에셋 카테고리 스코핑

---

> [!info] 관련 문서
> - [[StyleGuide/DirectoryRules/01 Common Rules]] — 디렉토리 명명 규칙
> - [[StyleGuide/FileRules/01 Common Rules]] — 파일명 Prefix/Suffix
> - [[Cinematic Structure]] — 시네마틱 프로젝트 구조, 시퀀서 명명법
> - [[13 Asset Library Management]] — 에셋 라이브러리 관리 프로젝트 (BackgroundVFX, CharacterProp)

---

## 1. 공통 규칙

### 1.1. 개인 로컬 에셋 (`📁Developers`)

> [!note] Developers 디렉토리
> 개인 로컬 에셋은 ==`📁Developers`==에 보관합니다.
> - `📁Developers`에서 `📁Asset`으로 에셋이 이동한다면 **스타일 가이드를 준수하여 이동**합니다.

> [!warning] 서버별 Developers 규칙
> | 서버 | 커밋 | 비고 |
> |------|------|------|
> | ==작업자서버== | ✅ 자유 | 커밋·업데이트·에셋 관리 모두 자유 |
> | ==라이브러리서버== | ❌ 거부 | Developers 커밋 자체가 불가 |
> | ==시네마틱 프로젝트== | ⚠️ 가능하지만 주의 | ==프로젝트 에셋이 Developers 에셋에 종속되면 안 됨== — 아카이빙 때 Developers를 지우면 프로젝트가 깨지기 때문입니다. 반대로 ==Developers 에셋이 프로젝트 에셋을 가리키는 것은 허용==합니다(예: 작업자 개인 렌더 큐). 프로젝트는 그 영향을 받지 않고, 생기는 종속성 문제는 작업자 책임입니다 |
>
> 시네마틱 프로젝트에서 Developers로 인해 문제가 발생하면 ==모든 책임은 작업자에게== 있습니다.

> [!danger] 아카이빙 시 삭제
> 프로젝트 아카이빙 과정에서 ==`📁Developers`는 무조건 삭제 후 진행==합니다.

---

### 1.2. 코어 콘텐츠 무단 편집 금지

> [!danger] 무단 편집 금지
> ==`📁Core`==와 ==`📁MaterialLibrary`== 디렉토리 안 콘텐츠 무단 편집을 금지합니다.
> 편집할 경우 이로 인하여 발생한 결과에 대하여 어떠한 지원도 하지 않습니다.

> [!warning] 블루프린트 사용 규칙
> `📁Core` 디렉토리 아래 `📁Public` 내에 있는 블루프린트 사용 시, ==상속하여 사용==합니다.
> 복제하여 사용하면 Core의 부모 클래스를 통해 배포되는 ==업데이트가 전파되지 않습니다==. 복제 콘텐츠에 대한 추가 지원을 하지 않습니다.

---

## 2. 에셋 카테고리 스코핑

에셋은 성격에 따라 4가지 ==에셋 카테고리==로 분류됩니다. 카테고리마다 에셋 타입 디렉토리 구성이 다르며, 라이브러리 관리 프로젝트에서의 소속이 결정됩니다.

### 2.1. 에셋 카테고리

| 카테고리 | 설명 | 에셋 타입 디렉토리 |
|----------|------|-------------------|
| ==Character== | 캐릭터 에셋 | `Rig` `Animation` `Material` `Texture` `Utility`(선택) |
| ==Prop== | 프랍 에셋 | `StaticMesh` `Material` `Texture` `Rig` |
| ==Background== | 배경 에셋 | `StaticMesh` `Material` `Texture` `Utility`(선택) `ExternalAsset`(선택) |
| ==VFX== | 시각 효과 에셋 | `Niagara` `Material` `Texture` `StaticMesh`(선택) `Rig`(선택) |

> [!note] 공통 계층 구조
> 모든 에셋 카테고리는 `AssetName/Variation` 계층을 공유합니다. Variation 아래의 에셋 타입 디렉토리 구성만 카테고리별로 다릅니다.

> [!info] 에셋 타입 디렉토리 상세
> 카테고리별 에셋 타입 디렉토리의 상세 구조와 규칙은 [[13 Asset Library Management]]를 참조하세요.

---

### 2.2. 라이브러리 프로젝트 2분할

라이브러리 관리 프로젝트는 ==리소스 크기 관리==와 ==에셋 성격 차이==를 이유로 두 개의 언리얼 프로젝트로 분리합니다.

| 프로젝트 | 포함 카테고리 | 분류 기준 |
|---------|-------------|----------|
| ==BackgroundVFX== | Background + 환경 VFX | 정적 환경 요소와 환경 이펙트 |
| ==CharacterProp== | Character + Prop + 캐릭터/프랍 VFX | 동적 오브젝트와 오브젝트 이펙트 |

> [!note] 왜 2분할인가?
> 1. **리소스 크기** — 배경 에셋은 대규모 스태틱 메시와 텍스처로 구성되어 프로젝트 용량이 빠르게 증가합니다. 캐릭터/프랍과 분리하면 각 프로젝트의 용량을 관리 가능한 수준으로 유지할 수 있습니다.
> 2. **에셋 성격** — 배경은 레벨 기반 정적 에셋이고, 캐릭터/프랍은 리깅·애니메이션이 수반되는 동적 에셋입니다. 작업 파이프라인과 담당 팀이 다르므로 분리가 자연스럽습니다.
> 3. **독립 Core** — 두 프로젝트는 각각 자체 `📁Core`를 보유합니다. 배경용 마스터 머티리얼·블루프린트와 캐릭터/프랍용 마스터 머티리얼·블루프린트는 성격이 달라 공유하지 않습니다.

---

### 2.3. VFX 소속 규칙

VFX는 단독 카테고리이지만, ==라이브러리에서의 소속은 대상에 따라 결정==됩니다.

| VFX 대상 | 소속 프로젝트 | 디렉토리 위치 |
|----------|-------------|-------------|
| 배경 기본/Variation 전용 VFX | BackgroundVFX | `Background/BackgroundName/Basic\|VariationName/VFX/FXName/` |
| 배경 무관 라이브러리 VFX | BackgroundVFX | `VFX/FXName/FXVariation/` |
| 캐릭터 전용 VFX (기본) | CharacterProp | `Character/CharacterName/Basic/VFX/FXName/` |
| 캐릭터 Variation 전용 VFX | CharacterProp | `Character/CharacterName/VariationName/VFX/FXName/` |
| 프랍 전용 VFX (기본) | CharacterProp | `Prop/PropName/Basic/VFX/FXName/` |
| 프랍 Variation 전용 VFX | CharacterProp | `Prop/PropName/VariationName/VFX/FXName/` |
| 어디서든 사용 가능한 라이브러리 VFX | BackgroundVFX | `VFX/FXName/FXVariation/` |

> [!quote] 소속 판단 기준
> VFX가 ==어디에 부착되는가==가 소속을 결정합니다. 배경(환경)에 부착되면 BackgroundVFX, 캐릭터나 프랍에 부착되면 CharacterProp입니다.

> [!warning] 시네마틱 프로젝트의 단발성 VFX
> 라이브러리에 등록된 VFX가 아닌, 시네마틱 프로젝트에서 일회성으로 생성하는 VFX는 [[Cinematic Structure|에셋 사용 범위 규칙]]에 따라 컷 또는 씬 디렉토리에 배치합니다.
