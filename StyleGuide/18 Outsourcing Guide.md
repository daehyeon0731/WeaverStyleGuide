---
tags: [style-guide, outsourcing]
aliases: ["외주 가이드"]
roles: [modeler, rigger, animator, pd]
---

# 📦 외주 가이드

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 외주 업체, PD, 외주 관리 담당자
> **내용:** 외주 스타일 가이드, 작업 가이드, 납품 가이드

*작성 시작: 25.05.26*

---

> [!info] 관련 문서
> - [[05 Naming Rules]] — PascalCase, 금지사항
> - [[StyleGuide/FileRules/01 Common Rules]] — Prefix, Suffix 규칙
> - [[08 Extension Rules]] — 허용 확장자

---

## 목차

1. [개요](#1-개요)
2. [스타일 가이드](#2-스타일-가이드)
3. [작업 가이드](#3-작업-가이드)
4. [납품 가이드](#4-납품-가이드)

---

## 1. 개요

### 목적

- 본 문서는 Weaver Studio의 언리얼 작업 전반에 적용되는 스타일 가이드를 명확히 제시하여, 외주 결과물의 일관성과 품질을 확보하는 데 그 목적이 있습니다.
- 본 가이드라인을 준수함으로써 Weaver Studio의 브랜드 아이덴티티를 유지하고, 효율적인 협업 환경을 구축하며, 최종 결과물의 완성도를 높일 수 있습니다.

### 적용 범위

- 본 문서는 Weaver Studio와 협력하는 ==모든 외주사 및 개인==에게 적용되며, 언리얼용 에셋 제작 및 언리얼 시네마틱 관련 작업물에 대한 기준을 제시합니다.

### 중요성

> [!warning] 파이프라인 직접 통합
> 본 문서는 Weaver Studio의 작업 파이프라인에 직접적으로 통합됩니다. 가이드라인 미준수 시 아래와 같은 문제가 발생할 수 있습니다.

1. **불필요한 수정 및 재작업 발생**: 스타일가이드 불일치로 인한 결과물 수정 혹은 재작업에 따른 시간과 비용 증가.
2. **품질 저하**: 일관성 없는 스타일로 최종 결과물의 품질 저하, 브랜드 이미지에 부정적인 영향을 미칠 가능성 증가.
3. **비효율적인 파이프라인**: 스타일 불일치 원인 파악 및 수정 과정으로 인한 불필요한 시간 소모가 발생, 전체 작업 효율성 저해.

### 가이드라인 미준수 시

> [!danger] 미준수 시 조치
> 1. **수정 및 재작업 요청**: 외주 가이드에 부합하지 않는 부분에 대해서는 외주사 측에 수정 및 재작업을 요청드릴 수 있습니다. 이로 인해 발생하는 추가적인 시간과 비용은 원칙적으로 외주사 측의 부담으로 간주될 수 있습니다.
> 2. **검수 보류 및 지급 지연**: 외주 가이드 미준수 사항이 확인될 경우, 해당 작업물에 대한 검수가 보류되거나, 계약 조건에 따른 지급이 지연될 수 있습니다.
> 3. **계약 해지**: 중대한 외주 가이드 위반 또는 반복적인 미준수 사례가 발생할 경우, 부득이하게 계약 해지 절차가 진행될 수 있습니다.

### 예외 처리

> [!tip] 예외 적용이 불가피한 경우, ==사전에 Weaver Studio와 충분한 협의==를 거쳐야 합니다. 사전 협의 없이 진행된 예외 사항은 인정되지 않을 수 있습니다.

---

## 2. 스타일 가이드

### 기본 명명법

#### PascalCase (파스칼 케이스)

공백 대신 대문자를 기입하여 구분합니다.

| 규칙 | 예시 |
|------|------|
| 단어 구분 | `DesertEagle`, `StyleGuide`, `ASeriesOfWords` |
| 약어 처리 (전체 대문자) | `ImportFBXAnimation`, `UseUDIMTexture` |
| 숫자 포함 | `User2Data`, `StyleGuide4You`, `Is4All` |

#### 허용 문자

- 대문자 알파벳: A–Z
- 소문자 알파벳: a–z
- 숫자: 0–9 (**단, ==`00`는 모든 숫자 작성규칙에서 사용하지 않습니다.==**)
- 특수문자: `_` (언더바)

---

### 어셋 네이밍 규칙

> [!note] 어셋 제작 완료 후 Export 시 지켜야하는 네이밍 규칙입니다.

#### 캐릭터

```
ProjectCode_Name_Variation_Variation_TextureType.ext
```

> [!example]- 예시
> - `SM_WEVR_CHR_Dory_Basic`, `SM_WEVR_CHR_Dory_Fashionshow`
> - `T_WEVR_CHR_Dory_Basic_Dif`, `T_WEVR_CHR_Dory_Fashionshow_Hairband_Rou`

#### 프랍

```
ProjectCode_PRP_Name_Variation_TextureType.ext
```

> [!example]- 예시
> - `SM_WEVR_PRP_Branch_Basic`
> - `T_WEVR_PRP_Branch_Basic_Dif`

#### Prefix 리스트 (접두사)

| Asset Type | Prefix |
|:----------:|:------:|
| StaticMesh | `SM` |
| SkeletalMesh | `SK` |
| Skeletal | `SKEL` |
| Texture | `T` |
| Media Texture | `MT` |
| Animation | `AS` |

#### Suffix (접미사)

- ==첫 글자만 대문자==이며 이후는 소문자입니다.

#### Variation 표기 (바리에이션)

> [!success]- 적합
> - `AssetType_MiddleName_01`, `AssetType_MiddleName_Red`

> [!danger]- 부적합
> - `AssetType_MiddleName_A`, `AssetType_MiddleName_B`

- 통상적으로 복수 표기를 하는 명사는 복수 표기합니다.
  - `SM_CharacterName_Shoes`, `SM_CharacterName_Glasses`

---

### 디렉토리 구조

> [!warning] 어셋 디렉토리(Character, Background, Prop) 아래 디렉토리는 ==`FBX`, `Map` 두 가지만== 존재하며 임의로 수정하지 않습니다.

---

## 3. 작업 가이드

### General (공통 사항)

#### 사용 프로그램, 플러그인 및 버전

- ==**Maya 2022**==

#### Maya to Unreal Unit (마야-언리얼 단위 설정)

> [!note] 언리얼 엔진은 실제 크기(==1unit = 1cm==)를 기준으로 작동하므로, 마야에서도 실제와 동일한 크기로 작업해야합니다.

- **Maya 유닛 설정**:
  - `Display - Grid - GridOptions`에서 설정
  - `Window - Setting/Preference - Preference - Setting - Working Units - Linear`를 `Centimeter`로 변경

#### 작업 시 전방 방향 기준

| 환경 | 카메라 방향 | 캐릭터 방향 |
|------|-------------|-------------|
| **언리얼** | ==X+== 방향을 바라봄 | ==X-== 방향을 바라봄 |
| **마야** | Y+ 방향을 바라봄 | Y– 방향을 바라봄 |

#### 바이러스 발생 시

1. 담당 PD에게 연락하여 바이러스 제거 프로그램을 전달 받습니다.

---

### Modeling (모델링)

#### Smooth 모드 (스무드 적용 불가)

> [!warning] 언리얼에서는 마야의 스무드 모드(3번)가 적용되지 않습니다. 스무드 모드를 사용해야 한다면 ==반드시 스무드를 적용==시켜주시기 바랍니다.

#### 피봇 위치

- 언리얼에서는 피봇이 마야 씬에서의 ==절대 월드 위치(0,0,0)==에 생성되므로 캐릭터, 프랍 어셋 제작 완료 후 위치를 `(0,0,0)`으로 맞추어줍니다.
- 배경의 경우 공간을 구성하는 가장 큰 단위의 메쉬 위치를 `(0,0,0)`으로 맞추어줍니다.

#### 메쉬의 두께

- 얇은 플랜을 사용할 경우, 약간의 두께가 있는 것이 언리얼에서 라이팅 이슈가 적습니다.

#### 토폴로지

- 토폴로지는 ==균일==하게 되어있어야합니다.
- 폴리곤의 구성은 ==Triangle, Quadrangle== 기반이여야하며, 오각형은 지원하지 않습니다.

#### 노말 방향

> [!warning] 노말이 뒤집혀있지 않은지 다시 한 번 확인 부탁드립니다.

---

### Texturing (텍스쳐링)

#### 해상도

- 기본 해상도 사이즈는 ==**4K**==입니다.

#### 확장자

> [!danger] ==PNG 확장자만 허용==됩니다.

#### Map 파일 없이 Constant 색상으로만 처리할 경우

> [!tip]- 허용되는 마야 기본 머티리얼
> Vray, Arnold 등은 언리얼에서 지원되지 않습니다. 필요 시 아래 머티리얼을 사용합니다.
> - `Surface`, `Anisotropic`, `Blinn`, `Lambert`, `Phong`, `Phong E`

#### 머티리얼 엘리먼트 순서 지정 방법

명명 규칙 `(*_skin##)`을 사용하여 마야에서 머티리얼의 순서를 지정할 수 있습니다.

> [!example]- 예시
> `M_Console_01_skin00` / `M_Console_02_skin01` / `M_Console_03_skin02`

> [!warning] 명명 규칙 사용 시, 해당 스테틱 메쉬의 ==모든 머티리얼 엘리먼트==에 규칙을 적용해야합니다.

---

### Rigging (리깅)

#### 조인트 네이밍 컨벤션

리깅 조인트명은 ==UE MetaHuman 표준==을 기반으로 한 전용 컨벤션을 따릅니다. 에셋 파일명 규칙(PascalCase, 한정어 결합)의 예외 도메인입니다.

**기본 형식:** `{name}{segment}_{side}`

| 규칙 | 내용 |
|------|------|
| 대소문자 | ==전체 소문자== |
| 구분자 | `_` — 방향 구분에만 사용 |
| 세그먼트 번호 | 이름에 ==직접 붙임== (`spine01`, `index02`) |
| 방향 | `_l` / `_r` suffix — 좌우 뼈에만 적용 |
| 중심 뼈 | 방향 suffix 없음 (`root`, `pelvis`, `head`) |

> [!success]- 기본 조인트 목록
> ```
> # 중심 뼈
> root
> pelvis
> spine01   spine02   spine03
> neck01    head
>
> # 팔 (좌측 예시, 우측은 _r)
> clavicle_l
> upperarm_l   lowerarm_l   hand_l
>
> # 손가락 (좌측 예시)
> thumb01_l    thumb02_l    thumb03_l
> index01_l    index02_l    index03_l
> middle01_l   middle02_l   middle03_l
> ring01_l     ring02_l     ring03_l
> pinky01_l    pinky02_l    pinky03_l
>
> # 다리 (좌측 예시)
> thigh_l   calf_l   foot_l   ball_l
> ```

> [!danger]- 부적합 예시
> ```
> spine_01       ← 숫자를 _로 분리 (한정어 결합 원칙 위반)
> index_01_l     ← 동일
> UpperArm_L     ← PascalCase 사용 금지 (리깅 컨벤션 내 소문자 필수)
> L_upperarm     ← 방향이 prefix에 위치 (suffix 원칙 위반)
> ```

#### 스키닝 규칙

> [!note] 스키닝 준수 사항
> 1. **최대 인플루언스**: 버텍스당 최대 ==4개== 조인트
> 2. **인플루언스 합산**: 각 버텍스의 웨이트 합산은 반드시 ==1.0==
> 3. **잔여 웨이트**: 0.001 미만 인플루언스는 정리합니다
> 4. **언바운드 버텍스**: 모든 버텍스는 반드시 하나 이상의 조인트에 바인딩

> [!warning] 검수 항목
> - Mesh → Skin → Paint Skin Weights에서 웨이트 누락(빨간 버텍스) 없는지 확인
> - Freeze Transformations 후 스키닝 진행
> - 스키닝 완료 후 조인트를 기본 포즈(bind pose)로 복귀

---

### Animating (애니메이팅)

#### Camera — Film Back (카메라 필름백)

> [!note] Camera Aperture 설정
> Camera Aperture(mm)를 ==**23.760 / 13.365**==로 설정하여 Film Aspect Ratio가 **1.78**이 되도록 맞추어주세요.

> [!danger] 반드시 Camera Aperture를 위의 비율로 설정하여 자동으로 맞추어지도록 해주세요. Film Aspect Ratio를 1.78로 강제 설정하면 Camera Aperture의 비율이 달라집니다.

#### Group Hierarchy (그룹 계층)

> [!warning] 카메라는 반드시 ==최상위 계층==에 위치시켜주세요. 그룹 안에 들어있으면 언리얼 임포트 시 X축이 90도로 돌아갑니다.

#### Timeline (타임라인 키 애니)

1. 모든 애니메이션의 시작 프레임은 ==**1001 프레임**==입니다.
2. **절대 root geo같은 그룹의 visibility에 키를 넣으면 안됩니다.**
3. 블렌드 쉐입을 섞어 사용하면 표정이 깨지는 현상이 발생하므로 ==섞어 사용하지 않습니다.==
4. 카메라 애니메이션 키는 시작프레임과 끝프레임 이외에는 지우도록 합니다. (앞뒤 +15프레임까지만 허용)
   - EX: 시작프레임 1001, 끝프레임 1030일때 986~1045 이외에 키가 들어있으면 안됩니다.

---

## 4. 납품 가이드

### 익스포트 방법

> [!warning] Cache Export 시 ==앞뒤 각자 15프레임 추가==해서 뽑아주세요. (Camera, Character FBX, Character Alembic 등)

**수동 Alembic Export 옵션:** 원본 문서 이미지 참고

**FBX Export:**
- `FBX_Anim_Export set`의 하위 joint 모두 선택 후 아래 옵션으로 진행합니다.
- 파일 이름은 네이밍 규칙 참고.

---

### 어셋 개수

> [!note] 납품 어셋 수 검증
> 납품하고자 하는 컷의 추출(Export) 데이터의 갯수는 ==mov에 등장하는 (캐릭터 수) + (프랍의 수)와 정확히 일치==하여야합니다.

한 컷 당 납품 파일의 총 갯수:
```
(캐릭터 수) + (프랍의 수) + (마야 애니 파일 1개) + (애니 mov 1개)
```

> [!tip]- 참고
> 캐릭터 수와 프랍의 수에는 2개 이상의 확장자가 존재할 수 있으며, 언리얼에서 FBX가 지원되지 않는 경우 ABC 파일로 추출해야 하는 경우가 있을 수 있습니다.

---

### 네이밍 규칙

#### Character (캐릭터)

```
EpisodeNumber_SceneNumber_CutNumber_CharacterName_Variation_RetakeNumber.Extension
```

#### Prop (프랍)

```
EpisodeNumber_SceneNumber_CutNumber_ProjectCode_PRP_Name_Variation_RetakeNumber.Extension
```

#### Camera (카메라)

```
EpisodeNumber_SceneNumber_CutNumber_ProjectCode_CAM_RetakeNumber.fbx
```
