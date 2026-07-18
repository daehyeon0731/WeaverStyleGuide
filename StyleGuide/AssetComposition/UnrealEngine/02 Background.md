---
tags: [style-guide, composition, unreal, background]
aliases: ["UE 배경 에셋 구성"]
roles: [modeler, lighter, vfx]
---

# 🏠 언리얼 엔진 배경 에셋 구성

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 배경을 구성·결합하는 모델러, 라이터, VFX
> **내용:** 배경(`BGD`) 에셋의 결합 체인 — Texture → Material Instance → Static Mesh → Level
> **전제:** [[StyleGuide/AssetComposition/UnrealEngine/01 Common]]의 구성 공통(토큰 코어·체인·`Share##`·혼재 케이스)을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/AssetComposition/UnrealEngine/01 Common]] — 에셋 구성 공통
> - [[StyleGuide/DirectoryRules/UnrealEngine/02 Background]] — 배경 디렉토리 구조
> - [[StyleGuide/FileRules/UnrealEngine/01 Background]] — 배경 파일 명명
> - [[10 Texture Suffix]] — 텍스처 서픽스

> [!info] 표기 약속
> `<BGName>` = 배경 이름(예: `Home`), `<Variation>` = Variation(예: `Basic`), `<Object>` = 오브젝트 이름(예: `Lamp`).

> [!note] 다이어그램 표기 약속
> 다이어그램은 토큰 코어를 `..._`로 **마스킹**해 리프명·서픽스만 표시합니다 (예: `MI_..._Lamp`, `T_..._Share01_Dif`). `..._` 자리에는 `WEVR_BGD_<BGName>_<Variation>_`가 들어갑니다. 텍스처 서픽스는 Weaver 정본(`Dif`·`Nor`·`Rou` …)을 따릅니다.

---

## 1. 구성 메커니즘 — 토큰 코어

배경은 공간을 구성하는 **다수의 오브젝트**로 이루어집니다. Static Mesh · Texture · Material은 모두 동일한 토큰 코어를 공유하며, 오브젝트 단위로 대응됩니다.

```
공통 토큰 코어:  _WEVR_BGD_<BGName>_<Variation>_<Object>
오브젝트 예시:   _WEVR_BGD_Home_Basic_Lamp
공유 자원 예시:  _WEVR_BGD_Home_Basic_Share01
```

| 토큰 | 의미 | 예시 |
|------|------|------|
| `WEVR` | 프로젝트 코드 | `WEVR` |
| `BGD` | 카테고리 코드 (Background) | `BGD` |
| `<BGName>` | 배경 이름 | `Home` |
| `<Variation>` | Variation | `Basic` |
| `<Object>` | 오브젝트 이름 | `Lamp` |
| `Share##` | 공유 자원 한정어 — `<Object>` 자리를 대체 | `Share01` |

- 오브젝트에 종속되지 않는 **공유 자원**은 `<Object>` 자리에 `Share##` 한정어를 둡니다 (→ [[StyleGuide/AssetComposition/UnrealEngine/01 Common#3. 독립 체인 vs 공유 체인|독립/공유 체인]]).

### 1.1 타입별 명명 규칙

| 타입 | 폴더 | 명명 | 예시 |
|------|------|------|------|
| Static Mesh | `StaticMesh/` (플랫) | `SM_WEVR_BGD_<BGName>_<Variation>_<Object>` | `SM_WEVR_BGD_Home_Basic_Lamp` |
| Material (예외) | `Material/` (플랫) | `M_WEVR_BGD_<BGName>_<Variation>_<Object>` | `M_WEVR_BGD_Home_Basic_Glass` |
| Material Instance | `Material/` (플랫) | `MI_WEVR_BGD_<BGName>_<Variation>_<Object>` | `MI_WEVR_BGD_Home_Basic_Lamp` |
| Texture | `Texture/` (플랫) | `T_WEVR_BGD_<BGName>_<Variation>_<Object>_<Suffix>` | `T_WEVR_BGD_Home_Basic_Lamp_Dif` |

> **Material (예외)** — 기본은 Material Instance입니다. 마스터로 표현할 수 없거나 비용이 과도한 경우에만 개별 Material을 생성합니다 (→ [[StyleGuide/AssetComposition/UnrealEngine/01 Common#6. 머티리얼 구성|머티리얼 구성]]).

---

## 2. 결합 체인

> [!info]
> 배경 에셋은 **Texture → Material Instance → Static Mesh → Level**로 이어지는 결합 체인을 이룹니다. 모든 단계는 동일한 토큰 코어를 공유하며, 마스터 머티리얼은 `Core/`에서 인스턴스에 결합됩니다.

![[BG_AssetChain.drawio.svg]]

| 단계 | 결합 내용 |
|------|----------|
| **Texture** | 한 오브젝트의 여러 채널(`Dif`·`Nor`·`Rou` …)을 Texture Suffix로 묶음 |
| **Material Instance** | `Core/`의 마스터 머티리얼을 인스턴싱하고, 텍스처를 파라미터로 결합 |
| **Static Mesh** | Material Instance를 머티리얼 슬롯에 할당받음 |
| **Level** | Static Mesh를 레벨에 배치 |

---

## 3. 독립 체인 vs 공유 체인

- **독립 체인** — 한 오브젝트가 전용 텍스처 → 전용 Material Instance → 전용 메시를 가집니다 (1:1:1). 이름은 **오브젝트명**을 따릅니다.
- **공유 체인** — 하나의 텍스처/머티리얼을 여러 메시가 공유합니다. 오브젝트명 대신 **`Share##` 한정어**를 부여합니다.

```
독립:  T_WEVR_BGD_Home_Basic_Lamp_Dif      → MI_WEVR_BGD_Home_Basic_Lamp
공유:  T_WEVR_BGD_Home_Basic_Share01_Dif   → MI_WEVR_BGD_Home_Basic_Share01
```

**독립 체인 (1:1:1)** — 한 오브젝트가 전용 텍스처 → 전용 Material Instance → 전용 메시를 가지며, 모든 단계가 오브젝트명(`Lamp`)을 따릅니다.

![[BG_IndependentChain.drawio.svg]]

**공유 체인 ① — 공유 Material Instance** — Material Instance 하나를 여러 메시(`Chair`·`Desk`)가 참조합니다.

![[BG_ShareChain.drawio.svg]]

**공유 체인 ② — 공유 Texture** — `Share##` 텍스처 하나를 여러 (독립) Material Instance가 파라미터로 공유합니다. 머티리얼은 각자 오브젝트명을 유지합니다.

![[BG_ShareTexture.drawio.svg]]

**독립 vs 공유 비교** — 두 체인의 명명·참조 구조 차이를 한눈에 비교합니다.

![[BG_ChainCompare.drawio.svg]]

---

## 4. 혼재 구성 — 전체 케이스

한 배경 안에서 **Texture → Material → Static Mesh → Level** 각 접합부의 모든 공유/직렬화 케이스가 공존할 수 있습니다. 공유 머티리얼은 `MI_Share01`·`MI_Share02` 둘이며, 특히 같은 공유 텍스처(`Share02`)가 한쪽(`MI_Share02`)에는 **직렬화**(토큰 일치)로, 다른 쪽(`MI_Lamp`)에는 **반직렬화**(토큰 불일치·교차)로 동시에 들어가는 다대다를 보여줍니다.

![[BG_MixedChain.drawio.svg]]

| 코드 | 접합 | 케이스 |
|---|---|---|
| `T1` | Texture→Material | 독립 텍스처 → 독립 머티리얼 (전용) |
| `T2` | Texture→Material | 공유 텍스처 세트(`Share01` Dif·Nor) → 공유 머티리얼 `MI_Share01` |
| `직렬화` | Texture→Material | `T_Share02` → `MI_Share02` — 토큰 일치 (**직렬화**) |
| `T3 교차` | Texture→Material | 같은 `T_Share02` → `MI_Lamp` — 토큰 불일치 (**반직렬화**, 다대다) |
| `M1` | Material→Mesh | 독립 머티리얼 → 단일 메시 (전용) |
| `M2` | Material→Mesh | 공유 머티리얼(`Share01`·`Share02`)이 각각 여러 메시로 **공유쌍** (1:N) |
| `M3` | Material→Mesh | 여러 머티리얼(`Wood`+`Metal`) → 한 메시 복수 슬롯 **다중 슬롯**(N:1) |
| `S1` | Mesh→Level | 메시 → 레벨 단일 배치 |
| `S2` | Mesh→Level | 한 메시 → 레벨 다중 배치 **인스턴싱 공유**(1:N) |

- 케이스 코드 공통 정의: [[StyleGuide/AssetComposition/UnrealEngine/01 Common#5. 혼재 케이스 코드|혼재 케이스 코드]]
- `Share##` 번호 부여 원칙: [[StyleGuide/AssetComposition/UnrealEngine/01 Common#4. Share## 불변식|Share## 불변식]]

---

## 5. 접합부 상세

### 5.1 텍스처 결합 → Material Instance

- 한 오브젝트의 여러 텍스처(`Dif` + `Nor` + `Rou` …)를 **Texture Suffix 규칙으로 결합**하여, 마스터 머티리얼을 인스턴싱한 Material Instance로 구성하는 것을 원칙으로 합니다.
- 텍스처는 Material Instance의 **파라미터**로 연결되고, 머티리얼 이름은 텍스처 세트의 **오브젝트명을 따릅니다.**

![[BG_TextureBuild.drawio.svg]]

> 텍스처는 Material Instance의 파라미터입니다. **오브젝트 전용 텍스처**는 해당 인스턴스에만 연결되고, **`Share##` 공유 텍스처**는 여러 인스턴스가 공유합니다.

### 5.2 머티리얼 결합 → Static Mesh

텍스처가 Material Instance로 결합되듯, **Material Instance는 Static Mesh의 머티리얼 슬롯에 할당되어 결합**됩니다.

![[BG_MaterialBuild.drawio.svg]]

> 마스터 머티리얼을 인스턴싱한 Material Instance(`MI_`)와, 예외적으로 생성하는 개별 Material(`M_`)이 Static Mesh의 슬롯에 결합됩니다. **다중 슬롯**(N:1)은 한 메시에 여러 머티리얼을 슬롯별로 결합하고, **공유**(1:N)는 한 머티리얼을 여러 메시가 참조합니다.

- 머티리얼 에셋 종류(마스터/MI/개별)·결합 방식: [[StyleGuide/AssetComposition/UnrealEngine/01 Common#6. 머티리얼 구성|머티리얼 구성]]
- 슬롯 이름은 할당된 머티리얼 이름과 동일하게 둡니다.

---

## 6. 세팅

### 6.1 배경 마스터 머티리얼

배경 Material Instance의 부모가 되는 마스터 머티리얼은 `Core/MaterialLibrary/`에 위치합니다. 현재 배경 마스터는 **2종**입니다.

| 종류 | 용도 |
|------|------|
| **PBR** | 사실적 PBR 셰이딩 |
| **Toon** | 툰 셰이딩 (PBR 채널 일부를 하이잭) |

- 지원 옵션: **Two Sided**(양면 렌더링) · **Masked**(Blend Mode — 알파 컷아웃)

> [!important] 마스터 머티리얼은 Core에만 둡니다
> 마스터 머티리얼은 항상 `Core/`에만 존재하며, 배경 디렉토리(`<BGName>/<Variation>/`) 하위에는 **절대 생성하지 않습니다.** 각 배경은 `Core/`의 마스터를 인스턴싱한 Material Instance만 보유합니다. (→ [[11 Unreal Common#1.2. 코어 콘텐츠 무단 편집 금지|Core 규칙]])

### 6.2 Texture sRGB

| 텍스처 종류 | 채널 | sRGB |
|------------|------|------|
| 색상 텍스처 | `Dif` · `Emi` | **ON** |
| 데이터 텍스처 | `Nor` · `Rou` · `Met` · `AO` · `Mas` · `ORM` · `Alp` | **OFF** |

- 공통 세팅: [[StyleGuide/AssetComposition/UnrealEngine/01 Common#7. 공통 세팅|공통 세팅]]
