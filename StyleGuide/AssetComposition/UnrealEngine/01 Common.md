---
tags: [style-guide, composition, unreal]
aliases: ["UE 에셋 구성 공통", "에셋 결합 체인"]
roles: [modeler, lighter, vfx]
---

# 🧩 언리얼 엔진 에셋 구성 공통

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 언리얼 엔진에서 에셋을 구성·결합하는 모든 작업자 (모델러, 라이터, VFX)
> **내용:** 에셋이 서로 어떻게 **참조·결합**되는가 — 토큰 코어, 결합 체인(Texture→Material→Mesh→배치), 독립/공유 체인, `Share##`, 혼재 케이스
> **전제:** [[StyleGuide/FileRules/01 Common Rules]]·[[09 Asset Naming]]의 명명 규칙, [[StyleGuide/DirectoryRules/UnrealEngine/01 Common Rules]]의 디렉토리 규칙을 숙지한 상태

---

> [!info] 관련 문서
> - [[09 Asset Naming]] — 프리픽스/서픽스 통합 표
> - [[10 Texture Suffix]] — 텍스처 서픽스 규칙
> - [[11 Unreal Common]] — 언리얼 공통 준수 사항 (Core 편집 제한 등)
> - 카테고리별 적용: [[StyleGuide/AssetComposition/UnrealEngine/02 Background|Background]] · [[StyleGuide/AssetComposition/UnrealEngine/03 Character|Character]] · [[StyleGuide/AssetComposition/UnrealEngine/04 Prop|Prop]]

> [!note] 이 문서의 위치
> [[StyleGuide/DirectoryRules/UnrealEngine/01 Common Rules|DirectoryRules]]는 **폴더 구조**를, [[StyleGuide/FileRules/01 Common Rules|FileRules]]는 **파일명**을 정의합니다. 이 문서는 그 둘로는 표현되지 않는 **에셋 간 결합 관계(구성방식)** 를 정의합니다.

---

## 1. 토큰 코어

모든 에셋 타입(Texture · Material · Mesh)은 동일한 **토큰 코어**를 공유하며, 오브젝트/파트 단위로 서로 대응됩니다. 프리픽스와 (텍스처) 서픽스만 다를 뿐, 가운데 코어는 같습니다.

```
공통 토큰 코어:  _<ProjectCode>_<CategoryCode>_<AssetName>_<Variation>_<Leaf>
예시(배경):      _WEVR_BGD_Home_Basic_Lamp
공유 자원 예시:  _WEVR_BGD_Home_Basic_Share01
```

| 토큰 | 의미 | 예시 |
|------|------|------|
| `<ProjectCode>` | 프로젝트 코드 | `WEVR` |
| `<CategoryCode>` | 카테고리 코드 | `BGD`·`CHR`·`PRP` |
| `<AssetName>` | 에셋(배경/캐릭터/프롭) 이름 | `Home`·`Daehyeon`·`Mic` |
| `<Variation>` | Variation | `Basic` |
| `<Leaf>` | 오브젝트/파트 이름 (또는 `Share##`) | `Lamp`·`Body` |

- 카테고리 코드·정확한 토큰 순서는 카테고리별 [[StyleGuide/FileRules/01 Common Rules|FileRules]]를 정본으로 합니다.
- `<Leaf>` 자리는 **오브젝트/파트 이름**이거나, 특정 오브젝트에 종속되지 않는 **공유 자원**일 때 `Share##` 한정어가 들어갑니다 (→ 3).

---

## 2. 에셋 결합 체인

> [!info] 결합 체인
> 에셋은 **Texture → Material Instance → Mesh → 배치/조립**으로 이어지는 결합 체인을 이룹니다. 모든 단계가 동일한 토큰 코어를 공유하며, **마스터 머티리얼**은 `Core/MaterialLibrary/`에서 인스턴스에 결합됩니다.

| 단계 | 결합 내용 |
|------|----------|
| **Texture** | 한 오브젝트의 여러 채널(`Dif`·`Nor`·`Rou` …)을 [[10 Texture Suffix|Texture Suffix]]로 묶음 |
| **Material Instance** | `Core/`의 마스터 머티리얼을 인스턴싱하고, 텍스처를 파라미터로 결합 |
| **Mesh** | Material Instance를 머티리얼 슬롯에 할당받음 (Static Mesh / Skeletal Mesh) |
| **배치/조립** | 메시를 레벨에 배치하거나(배경·프롭) 블루프린트로 조립(캐릭터) |

- 체인의 **마지막 단계는 카테고리마다 다릅니다**: 배경·프롭은 **Level 배치**, 캐릭터는 **Blueprint 조립**입니다.
- 마스터 머티리얼은 항상 `Core/`에만 두고, 카테고리 디렉토리 하위에는 생성하지 않습니다 ([[11 Unreal Common#1.2. 코어 콘텐츠 무단 편집 금지|Core 규칙]]).

> [!info] 마스터 머티리얼 프리픽스 확정 (2026-06-21)
> 결합 체인은 **마스터 머티리얼 → Material Instance** 참조가 핵심입니다. 마스터 머티리얼 전용 프리픽스로 ==**`MM_`**==를 신설하고, 이름은 ==`MM_{ProjectCode}_CORE_{Category}`==로 정합니다. 두 프로젝트 모두 `CORE` 고정 리터럴 + 풀 카테고리명. 예: `MM_WEVR_CORE_Character`, `MM_MANU_CORE_Prop`. CategoryCode(CHR/PRP 등)는 텍스처·에셋 파일명 전용. 위치는 ==`Core/MaterialLibrary/`==. 프로젝트별 패턴은 플러그인 config `MasterMaterialNamePattern`에서 선언합니다. [[09 Asset Naming#Material]] 참조.

---

## 3. 독립 체인 vs 공유 체인

에셋 체인은 한 오브젝트 전용으로 구성되거나, 자원을 여러 오브젝트가 공유합니다.

- **독립 체인** — 한 오브젝트가 전용 텍스처 → 전용 Material Instance → 전용 메시를 가집니다 (1:1:1). 이름은 **오브젝트명**을 따릅니다.
- **공유 체인** — 하나의 텍스처/머티리얼을 여러 오브젝트가 공유합니다. 공유 자원은 특정 오브젝트에 종속되지 않으므로, 오브젝트명 대신 **`Share##` 한정어**(관계 한정어)를 부여합니다.

```
독립:  T_WEVR_BGD_Home_Basic_Lamp_Dif      → MI_WEVR_BGD_Home_Basic_Lamp
공유:  T_WEVR_BGD_Home_Basic_Share01_Dif   → MI_WEVR_BGD_Home_Basic_Share01
```

> [!note] 다이어그램 표기 약속
> 카테고리별 다이어그램에서 공유 자원(`Share##`)은 해당 타입 색을 **한 톤 진하게** 표현하여 독립 자원과 구분합니다.

---

## 4. Share## 불변식

> [!important] Share## 번호는 레벨별 로컬 인덱스입니다 (전역 직렬화 불가)
> `Share##`는 체인 전체를 관통하는 직렬 번호가 아니라, **에셋 타입(레벨)별로 독립 부여되는 공유 그룹 인덱스**입니다. 텍스처의 `Share##`와 머티리얼의 `Share##`는 **별개 네임스페이스**입니다.
>
> - **불변식**: 한 `Share##` 번호 = 정확히 하나의 공유 그룹(공유 범위). 같은 그룹은 같은 번호, 다른 그룹은 다른 번호.
> - **번호 = 공유 범위** 기준으로 부여합니다.
>
> | 텍스처의 공유 범위 | Share 번호 |
> |---|---|
> | 공유 머티리얼과 **동일**(같은 메시 집합) | 머티리얼과 **같은 번호** (전용 케이스) |
> | 공유 머티리얼과 **상이**(다른 집합·여러 독립 머티리얼이 공유) | 텍스처에 **독립 번호** (불일치 정상) |
>
> 텍스처↔머티리얼 공유는 본질적으로 **다대다(many-to-many)** 관계라, 전 체인을 관통하는 단일 직렬 번호는 일반적으로 성립하지 않습니다. **전역 일치를 강제하지 말고**, 레벨별로 "번호 = 공유 범위"만 지킵니다.

---

## 5. 혼재 케이스 코드

한 에셋(배경·캐릭터·프롭) 안에서 **Texture → Material → Mesh → 배치/조립** 각 접합부의 모든 공유/직렬화 케이스가 공존할 수 있습니다. 다이어그램의 케이스 코드를 공통으로 정의합니다.

| 코드 | 접합 | 케이스 |
|---|---|---|
| `T1` | Texture→Material | 독립 텍스처 → 독립 머티리얼 (전용) |
| `T2` | Texture→Material | 공유 텍스처 세트(`Share01`) → 공유 머티리얼 `MI_Share01` |
| `직렬화` | Texture→Material | `T_Share02` → `MI_Share02` — 토큰 일치 (**직렬화**) |
| `T3 교차` | Texture→Material | 같은 `T_Share02` → 독립 머티리얼 — 토큰 불일치 (**반직렬화**, 다대다) |
| `M1` | Material→Mesh | 독립 머티리얼 → 단일 메시 (전용) |
| `M2` | Material→Mesh | 공유 머티리얼이 각각 여러 메시로 **공유쌍** (1:N) |
| `M3` | Material→Mesh | 여러 머티리얼 → 한 메시 복수 슬롯 **다중 슬롯**(N:1) |
| `S1` / `조립` | Mesh→배치/조립 | 메시 → 레벨 단일 배치(배경·프롭) 또는 캐릭터 Blueprint 조립 |
| `S2` | Mesh→Level | 한 메시 → 레벨 다중 배치 **인스턴싱 공유**(1:N) |

- **직렬화** = 텍스처와 머티리얼의 토큰(`Share##`)이 일치하는 결합, **반직렬화** = 같은 텍스처가 토큰이 다른 머티리얼로도 교차 결합되는 다대다 케이스.

---

## 6. 머티리얼 구성

머티리얼을 구성하는 에셋은 다음과 같습니다.

| 에셋 | 프리픽스 | 설명 |
|------|--------|------|
| **마스터 머티리얼** | `MM_` | `Core/MaterialLibrary/`에 위치하는 부모 머티리얼. Material Instance가 이를 인스턴싱합니다. 이름: `MM_{ProjectCode}_CORE_{Category}`(예: `MM_WEVR_CORE_Character`). ([[09 Asset Naming#Material]]) |
| **Material Instance** | `MI_` | 기본형. 마스터 머티리얼을 인스턴싱하여 파라미터만 조정합니다 |
| **개별 Material** | `M_` | 예외형. 마스터로 표현 불가하거나 비용이 과도할 때만 단독 생성합니다 |

메시에 결합하는 방식은 두 가지입니다.

| 방식 | 관계 | 설명 |
|------|------|------|
| **다중 슬롯** | N : 1 | 한 메시가 여러 머티리얼 슬롯을 가지며, 슬롯마다 서로 다른 머티리얼을 할당합니다 |
| **공유** | 1 : N | 하나의 Material Instance를 여러 메시가 동일하게 참조합니다 (`Share##`) |

> [!note] 슬롯 이름 = 할당 머티리얼 이름
> 메시의 머티리얼 **슬롯 이름**은 해당 슬롯에 할당된 **Material Instance(또는 Material)의 이름과 동일하게** 설정합니다.

> [!info] 개별 Material은 예외적으로만 생성합니다
> 기본은 Material Instance입니다. 다음의 경우에 한해 마스터 머티리얼 대신 개별 Material(`M_`)을 생성합니다.
> - 마스터로 **표현할 수 없는** 셰이딩이 필요한 경우
> - 마스터로 처리하면 **오히려 비용·복잡도가 과도해지는** 경우

---

## 7. 공통 세팅

### 7.1 Texture sRGB

| 텍스처 종류 | 채널 | sRGB |
|------------|------|------|
| 색상 텍스처 | `Dif` · `Emi` | **ON** |
| 데이터 텍스처 | `Nor` · `Rou` · `Met` · `AO` · `Mas` · `ORM` · `Alp` | **OFF** |

- 텍스처 서픽스 정본: [[10 Texture Suffix]]

### 7.2 Material Instance 파라미터

- Material Instance가 **고유 텍스처 없이 마스터의 기본 텍스처를 그대로 사용**하는 경우, 텍스처 파라미터를 오버라이드하지 않고 **일반 스칼라 파라미터**로 값을 제어합니다.
- 즉, 별도 텍스처 세트가 필요 없는 단순 오브젝트는 마스터의 기본 텍스처를 유지한 채 스칼라(값) 파라미터만 조정합니다.
