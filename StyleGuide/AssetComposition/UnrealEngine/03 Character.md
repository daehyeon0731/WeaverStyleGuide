---
tags: [style-guide, composition, unreal, character]
aliases: ["UE 캐릭터 에셋 구성"]
roles: [modeler, lighter, animator]
---

# 🧑 언리얼 엔진 캐릭터 에셋 구성

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 캐릭터를 구성·결합하는 모델러, 라이터, 애니메이터
> **내용:** 캐릭터(`CHR`) 에셋의 결합 체인 — Texture → Material Instance → Skeletal Mesh → Blueprint(조립)
> **전제:** [[StyleGuide/AssetComposition/UnrealEngine/01 Common]]의 구성 공통(토큰 코어·체인·`Share##`·혼재 케이스)을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/AssetComposition/UnrealEngine/01 Common]] — 에셋 구성 공통
> - [[StyleGuide/DirectoryRules/UnrealEngine/04 Character]] — 캐릭터 디렉토리 구조
> - [[StyleGuide/FileRules/UnrealEngine/03 Character]] — 캐릭터 파일 명명
> - [[10 Texture Suffix]] — 텍스처 서픽스

> [!info] 표기 약속
> `<CHName>` = 캐릭터 이름(예: `Daehyeon`), `<Variation>` = Variation(예: `Basic`, `Suit`), `<Part>` = 파트 이름(예: `Body`, `Hair`, `Cloth`).

> [!note] 다이어그램 표기 약속
> 다이어그램은 토큰 코어를 `..._`로 **마스킹**해 리프명·서픽스만 표시합니다 (예: `MI_..._Body`, `T_..._Share01_Dif`). `..._` 자리에는 `WEVR_CHR_<CHName>_<Variation>_`가 들어갑니다. 텍스처 서픽스는 Weaver 정본(`Dif`·`Nor`·`Rou` …)을 따릅니다.

---

## 1. 구성 메커니즘 — 토큰 코어

캐릭터는 **여러 파트**(Body · Hair · Cloth …)로 이루어집니다. Skeletal Mesh · Texture · Material은 모두 동일한 토큰 코어를 공유하며, 파트 단위로 대응됩니다.

```
공통 토큰 코어:  _WEVR_CHR_<CHName>_<Variation>_<Part>
파트 예시:       _WEVR_CHR_Daehyeon_Basic_Body
공유 자원 예시:  _WEVR_CHR_Daehyeon_Basic_Share01
```

| 토큰 | 의미 | 예시 |
|------|------|------|
| `WEVR` | 프로젝트 코드 | `WEVR` |
| `CHR` | 카테고리 코드 (Character) | `CHR` |
| `<CHName>` | 캐릭터 이름 | `Daehyeon` |
| `<Variation>` | Variation (의상 세트) | `Basic` |
| `<Part>` | 파트 이름 | `Body` |
| `Share##` | 공유 자원 한정어 — `<Part>` 자리를 대체 | `Share01` |

- 파트에 종속되지 않는 **공유 자원**은 `<Part>` 자리에 `Share##` 한정어를 둡니다 (→ [[StyleGuide/AssetComposition/UnrealEngine/01 Common#3. 독립 체인 vs 공유 체인|독립/공유 체인]]).
- 캐릭터가 **단일 Skeletal Mesh**일 때 `SK_`는 `<Part>`를 생략합니다(`SK_WEVR_CHR_Daehyeon_Basic`). **모듈러**(파트별 분할 메시)일 때만 `<Part>`를 붙입니다.

### 1.1 타입별 명명 규칙

| 타입 | 폴더 | 명명 | 예시 |
|------|------|------|------|
| Skeletal Mesh | `Rig/` | `SK_WEVR_CHR_<CHName>_<Variation>[_<Part>]` | `SK_WEVR_CHR_Daehyeon_Basic` |
| Material (예외) | `Material/` (플랫) | `M_WEVR_CHR_<CHName>_<Variation>_<Part>` | `M_WEVR_CHR_Daehyeon_Basic_Eye` |
| Material Instance | `Material/` (플랫) | `MI_WEVR_CHR_<CHName>_<Variation>_<Part>` | `MI_WEVR_CHR_Daehyeon_Basic_Body` |
| Texture | `Texture/` (플랫) | `T_WEVR_CHR_<CHName>_<Variation>_<Part>_<Suffix>` | `T_WEVR_CHR_Daehyeon_Basic_Body_Dif` |

> **Material (예외)** — 기본은 Material Instance입니다. 마스터로 표현할 수 없거나 비용이 과도한 경우(예: 특수 눈동자 셰이딩)에만 개별 Material을 생성합니다 (→ [[StyleGuide/AssetComposition/UnrealEngine/01 Common#6. 머티리얼 구성|머티리얼 구성]]).

---

## 2. 결합 체인

> [!info]
> 캐릭터 에셋은 **Texture → Material Instance → Skeletal Mesh → Blueprint(조립)**으로 이어지는 결합 체인을 이룹니다. 모든 단계는 동일한 토큰 코어를 공유하며, 마스터 머티리얼은 `Core/`에서 인스턴스에 결합됩니다. 조립된 Blueprint는 배경 레벨에 배치됩니다.

![[CH_AssetChain.drawio.svg]]

| 단계 | 결합 내용 |
|------|----------|
| **Texture** | 한 파트의 여러 채널(`Dif`·`Nor`·`Rou` …)을 Texture Suffix로 묶음 |
| **Material Instance** | `Core/`의 마스터 머티리얼을 인스턴싱하고, 텍스처를 파라미터로 결합 |
| **Skeletal Mesh** | Material Instance를 머티리얼 슬롯에 할당받음 (`Rig/`) |
| **Blueprint** | 파트 메시를 캐릭터로 조립 → 배경 레벨에 배치 |

> [!note] 캐릭터 체인의 종점은 Blueprint 조립입니다
> 배경·프롭은 메시를 레벨에 직접 배치하지만, 캐릭터는 여러 파트 메시를 **하나의 캐릭터 Blueprint로 조립**한 뒤 레벨에 배치합니다. 조립 메커니즘(파트 슬롯·런타임 교체 등)의 구체 구현은 엔진/프로젝트별 사안으로, 본 가이드 범위 밖입니다.

---

## 3. 독립 체인 vs 공유 체인

- **독립 체인** — 한 파트가 전용 텍스처 → 전용 Material Instance → 전용 메시를 가집니다 (1:1:1). 이름은 **파트명**을 따릅니다.
- **공유 체인** — 하나의 텍스처/머티리얼을 여러 파트·메시가 공유합니다. 파트명 대신 **`Share##` 한정어**를 부여합니다.

```
독립:  T_WEVR_CHR_Daehyeon_Basic_Body_Dif      → MI_WEVR_CHR_Daehyeon_Basic_Body
공유:  T_WEVR_CHR_Daehyeon_Basic_Share01_Dif   → MI_WEVR_CHR_Daehyeon_Basic_Share01
```

**독립 체인 (1:1:1)** — 한 파트가 전용 텍스처 → 전용 Material Instance → 전용 메시를 가지며, 모든 단계가 파트명(`Body`)을 따릅니다.

![[CH_IndependentChain.drawio.svg]]

**공유 체인 ① — 공유 Material Instance** — Material Instance 하나를 여러 메시(`Body`·`Cloth`·`Hair`)가 참조합니다.

![[CH_ShareChain.drawio.svg]]

**공유 체인 ② — 공유 Texture** — `Share##` 텍스처 하나를 여러 (독립) Material Instance가 파라미터로 공유합니다. 머티리얼은 각자 파트명을 유지합니다.

![[CH_ShareTexture.drawio.svg]]

**독립 vs 공유 비교** — 두 체인의 명명·참조 구조 차이를 한눈에 비교합니다.

![[CH_ChainCompare.drawio.svg]]

---

## 4. 혼재 구성 — 전체 케이스

한 캐릭터 안에서 **Texture → Material → Skeletal Mesh → Blueprint** 각 접합부의 모든 공유/직렬화 케이스가 공존할 수 있습니다. 공유 머티리얼은 `MI_Share01`·`MI_Share02` 둘이며, 특히 같은 공유 텍스처(`Share02`)가 한쪽(`MI_Share02`)에는 **직렬화**(토큰 일치)로, 다른 쪽(`MI_Body`)에는 **반직렬화**(토큰 불일치·교차)로 동시에 들어가는 다대다를 보여줍니다.

![[CH_MixedChain.drawio.svg]]

| 코드 | 접합 | 케이스 |
|---|---|---|
| `T1` | Texture→Material | 독립 텍스처 → 독립 머티리얼 (전용) |
| `T2` | Texture→Material | 공유 텍스처 세트(`Share01` Dif·Nor) → 공유 머티리얼 `MI_Share01` |
| `직렬화` | Texture→Material | `T_Share02` → `MI_Share02` — 토큰 일치 (**직렬화**) |
| `T3 교차` | Texture→Material | 같은 `T_Share02` → `MI_Body` — 토큰 불일치 (**반직렬화**, 다대다) |
| `M1` | Material→Mesh | 독립 머티리얼 → 단일 메시 (전용) |
| `M2` | Material→Mesh | 공유 머티리얼(`Share01`·`Share02`)이 각각 여러 메시로 **공유쌍** (1:N) |
| `M3` | Material→Mesh | 여러 머티리얼(`Skin`+`Cloth`) → 한 메시 복수 슬롯 **다중 슬롯**(N:1) |
| `조립` | Mesh→Blueprint | 파트 메시들을 한 캐릭터 Blueprint로 **조립** (N:1) |

- 케이스 코드 공통 정의: [[StyleGuide/AssetComposition/UnrealEngine/01 Common#5. 혼재 케이스 코드|혼재 케이스 코드]]
- `Share##` 번호 부여 원칙: [[StyleGuide/AssetComposition/UnrealEngine/01 Common#4. Share## 불변식|Share## 불변식]]

---

## 5. 접합부 상세

### 5.1 텍스처 결합 → Material Instance

- 한 파트의 여러 텍스처(`Dif` + `Nor` + `Rou` …)를 **Texture Suffix 규칙으로 결합**하여, 마스터 머티리얼을 인스턴싱한 Material Instance로 구성하는 것을 원칙으로 합니다.
- 텍스처는 Material Instance의 **파라미터**로 연결되고, 머티리얼 이름은 텍스처 세트의 **파트명을 따릅니다.**

![[CH_TextureBuild.drawio.svg]]

> 텍스처는 Material Instance의 파라미터입니다. **파트 전용 텍스처**는 해당 인스턴스에만 연결되고, **`Share##` 공유 텍스처**는 여러 인스턴스가 공유합니다.

### 5.2 머티리얼 결합 → Skeletal Mesh

텍스처가 Material Instance로 결합되듯, **Material Instance는 Skeletal Mesh의 머티리얼 슬롯에 할당되어 결합**됩니다.

![[CH_MaterialBuild.drawio.svg]]

> 마스터 머티리얼을 인스턴싱한 Material Instance(`MI_`)와, 예외적으로 생성하는 개별 Material(`M_`)이 Skeletal Mesh의 슬롯에 결합됩니다. **다중 슬롯**(N:1)은 한 메시에 여러 머티리얼을 슬롯별로 결합하고, **공유**(1:N)는 한 머티리얼을 여러 메시가 참조합니다.

- 머티리얼 에셋 종류(마스터/MI/개별)·결합 방식: [[StyleGuide/AssetComposition/UnrealEngine/01 Common#6. 머티리얼 구성|머티리얼 구성]]
- 슬롯 이름은 할당된 머티리얼 이름과 동일하게 둡니다.

---

## 6. 세팅

### 6.1 캐릭터 마스터 머티리얼

캐릭터 Material Instance의 부모가 되는 마스터 머티리얼은 `Core/MaterialLibrary/`에 위치합니다. 캐릭터는 일반적으로 **툰(Toon) 셰이딩**을 사용하며, 필요에 따라 용도별(피부·머리카락·의상 등)로 마스터를 분리할 수 있습니다.

- 지원 옵션: **Two Sided**(양면 렌더링) · **Masked**(Blend Mode — 알파 컷아웃)

> [!important] 마스터 머티리얼은 Core에만 둡니다
> 마스터 머티리얼은 항상 `Core/`에만 존재하며, 캐릭터 디렉토리(`<CHName>/<Variation>/`) 하위에는 **절대 생성하지 않습니다.** 각 캐릭터는 `Core/`의 마스터를 인스턴싱한 Material Instance만 보유합니다. (→ [[11 Unreal Common#1.2. 코어 콘텐츠 무단 편집 금지|Core 규칙]])

### 6.2 Texture sRGB

| 텍스처 종류 | 채널 | sRGB |
|------------|------|------|
| 색상 텍스처 | `Dif` · `Emi` | **ON** |
| 데이터 텍스처 | `Nor` · `Rou` · `Met` · `AO` · `Mas` · `ORM` · `Alp` | **OFF** |

- 공통 세팅: [[StyleGuide/AssetComposition/UnrealEngine/01 Common#7. 공통 세팅|공통 세팅]]
