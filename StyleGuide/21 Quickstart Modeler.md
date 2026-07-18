---
tags: [style-guide, quickstart, roles/modeler]
aliases: ["모델러 퀵스타트", "모델링 퀵스타트", "텍스처 퀵스타트"]
roles: [modeler, texturer]
---

# 🏗️ 모델링 & 텍스처링 퀵스타트

> [[00 Index|← 목차로 돌아가기]]
> [[01 Quickstart|← 퀵스타트 목록으로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 모델링·텍스처링 담당자 (내부 작업자 및 외주사)
> **내용:** 파이프라인 규칙, 작업 가이드, 납품 포맷

---

> [!info] 관련 문서 (심층 학습)
> - [[05 Naming Rules]] — PascalCase, 허용 문자, 단수형 원칙
> - [[08 Extension Rules]] — 허용 확장자
> - [[09 Asset Naming]] — 언리얼 에셋 Prefix/Suffix 통합표
> - [[10 Texture Suffix]] — 텍스처 용도별 Suffix 목록
> - [[13 Asset Library Management]] — 라이브러리 구조, 이주 절차
> - [[18 Outsourcing Guide]] — 전체 외주 가이드

---

## 공통 준수 사항

### 사용 프로그램

- ==**Maya 2022**==

### Maya–언리얼 단위 설정

> [!note] 언리얼 엔진은 ==1 unit = 1 cm== 기준으로 작동합니다. 마야에서도 반드시 동일 단위로 작업합니다.
>
> 설정 경로: `Window → Setting/Preference → Preference → Setting → Working Units → Linear` → **Centimeter**

### 전방 방향 기준

| 환경 | 카메라 방향 | 캐릭터·오브젝트 방향 |
|------|-------------|----------------------|
| **언리얼** | X+ | X- |
| **마야** | Y+ | Y- |

---

## 모델링 규칙

### Smooth 모드

> [!warning] 마야의 Smooth 모드(3번 키)는 언리얼에서 적용되지 않습니다. Smooth가 필요한 경우 ==반드시 메시에 Smooth를 실제로 적용(Mesh → Smooth)한 뒤 Export==합니다.

### 피벗(Pivot) 위치

- ==캐릭터·프랍==: 작업 완료 후 월드 원점 `(0, 0, 0)`으로 이동
- ==배경==: 공간을 구성하는 가장 큰 단위 메시를 `(0, 0, 0)` 기준으로

언리얼에서는 마야 씬의 절대 월드 위치(0,0,0)에 피벗이 생성되므로, Export 전 반드시 위치를 확인합니다.

### 메시 두께

- 얇은 플레인(Plane) 사용 시 ==약간의 두께==를 줍니다. 두께가 없으면 언리얼 라이팅에서 이슈가 발생할 수 있습니다.

### 토폴로지

- 폴리곤은 ==균일==하게 구성합니다.
- ==삼각형(Triangle)·사각형(Quadrangle)만== 허용합니다. 오각형 이상은 사용하지 않습니다.

### 노말 방향

> [!warning] Export 전 노말이 뒤집혀 있지 않은지 반드시 확인합니다. (Backface Culling 활성화 후 시각 검사)

### Combine Mesh

- 같은 머티리얼을 공유하는 파트는 ==Combine Mesh==로 합칩니다. 드로우콜을 줄여 퍼포먼스를 최적화합니다.
- 머티리얼이 다르거나 별도 제어(애니메이션 등)가 필요한 파트는 분리합니다.

### Freeze Transform / Delete History

- Export 전 반드시 **Freeze Transformations** (`Modify → Freeze Transformations`) 및 **Delete History** (`Edit → Delete All by Type → History`)를 적용합니다.

---

## 텍스처링 규칙

### 해상도

- 기본 해상도: ==**4K (4096 × 4096)**==

### 확장자

> [!danger] ==PNG 확장자만== 허용됩니다. JPG, TGA, EXR 등은 허용하지 않습니다.

### Texture Suffix (서픽스)

텍스처 파일명 끝에 용도를 나타내는 Suffix를 반드시 붙입니다. Suffix는 ==첫 글자만 대문자==입니다.

| 용도 | Suffix | 예시 |
|------|--------|------|
| Diffuse / Base Color | `_Dif` | `T_Apple_Dif` |
| Roughness | `_Rou` | `T_Apple_Rou` |
| Normal | `_Nor` | `T_Apple_Nor` |
| Metallic | `_Met` | `T_Apple_Met` |
| Emissive | `_Emi` | `T_Apple_Emi` |
| Alpha / Opacity | `_Alp` | `T_Apple_Alp` |
| Ambient Occlusion | `_AO` | `T_Apple_AO` |
| ORM (AO + Roughness + Metallic) | `_ORM` | `T_Apple_ORM` |

> [!info] 전체 Suffix 목록 → [[10 Texture Suffix]]

### Constant 색상(맵 없이) 처리 시

> [!tip] Vray, Arnold 머티리얼은 언리얼에서 지원하지 않습니다. 맵 없이 단색 처리가 필요한 경우 아래 마야 기본 머티리얼만 사용합니다.
> `Surface` / `Anisotropic` / `Blinn` / `Lambert` / `Phong` / `Phong E`

### 머티리얼 엘리먼트 순서 지정

머티리얼 슬롯 순서를 지정해야 할 경우 `(*_skin##)` 규칙을 사용합니다.

> [!example]- 예시
> `M_Console_01_skin00` / `M_Console_02_skin01` / `M_Console_03_skin02`

> [!warning] 이 규칙을 사용하는 경우 해당 스태틱 메시의 ==모든 머티리얼 엘리먼트==에 적용해야 합니다. 일부 슬롯에만 적용하면 순서가 뒤틀립니다.

---

## 에셋 명명 규칙 (납품 파일)

에셋명은 ==PascalCase==를 사용하고, 계층 구분에는 `_`(언더바)를 사용합니다. 공백은 허용하지 않습니다.

### 캐릭터

```
Prefix_ProjectCode_CHR_CharacterName_Variation.ext
```

> [!example]- 예시
> - FBX (Modeling 퍼블리시): `SM_WEVR_CHR_Dory_Basic.fbx`
> - Texture: `T_WEVR_CHR_Dory_Basic_Dif.png` / `T_WEVR_CHR_Dory_Basic_Rou.png` / `T_WEVR_CHR_Dory_Basic_Nor.png`

### 프랍

```
Prefix_ProjectCode_PRP_PropName_Variation.ext
```

> [!example]- 예시
> - FBX (Modeling 퍼블리시): `SM_WEVR_PRP_Branch_Basic.fbx`
> - Texture: `T_WEVR_PRP_Branch_Basic_Dif.png`

버전은 파일명이 아닌 디렉토리(`Publish/v003/`)가 관리합니다.

### 언리얼 에셋 Prefix

| 에셋 타입 | Prefix | 예시 |
|-----------|--------|------|
| Static Mesh | `SM_` | `SM_WEVR_PRP_Tree_Basic` |
| Texture | `T_` | `T_WEVR_PRP_Tree_Basic_Dif` |
| Material | `M_` | `M_Tree_Bark` |
| Material Instance | `MI_` | `MI_Tree_Bark_01` |

> [!info] 전체 Prefix 목록 → [[09 Asset Naming]]

---

## Export 디렉토리 구조

작업자서버의 에셋 Export 경로는 아래와 같습니다.

```
WorkerServer/
└── Asset/
    ├── Character/
    │   └── CharacterName/
    │       ├── FBX/      ← 메시 FBX
    │       └── Map/      ← 텍스처 PNG
    ├── Prop/
    │   └── PropName/
    │       ├── FBX/
    │       └── Map/
    └── Background/
        └── BackgroundName/
            ├── FBX/
            └── Map/
```

> [!warning] `FBX/`와 `Map/` 외의 하위 디렉토리를 ==임의로 생성하지 않습니다.==

---

## 에셋 제작 파이프라인 개요

모델링/서피싱은 모든 에셋 카테고리의 ==첫 번째 Discipline==입니다. 모델링이 확정되면 후속 Discipline이 ==병렬로== 진행됩니다.

### Prop

```
Modeling/Surfacing ──┐
                     ├──→ LDS 검증 → 라이브러리 → 시네마틱 이주
(선택) Rigging ──────┘
```

| Discipline | 필수 여부 | 산출물 |
|------------|----------|--------|
| ==Modeling/Surfacing== | 필수 | `SM_WEVR_PRP_Name_Var.fbx`, `T_WEVR_PRP_Name_Var_Dif.png` |
| Rigging | 선택 | `SK_WEVR_PRP_Name_Var.fbx` (리깅 필요 시) |

### Character

```
Modeling/Surfacing ──┐
                     ├──→ LDS 검증 → 라이브러리 → 시네마틱 이주
Rigging ─────────────┘
```

| Discipline | 필수 여부 | 산출물 |
|------------|----------|--------|
| ==Modeling/Surfacing== | 필수 | `SM_WEVR_CHR_Name_Var.fbx`, `T_WEVR_CHR_Name_Var_Dif.png` |
| Rigging | 필수 | `SK_WEVR_CHR_Name_Var.fbx`, `SKEL_`, `ABP_`, `PHY_` |

### Background

```
Modeling/Surfacing ──┐
                     ├──→ LDS 검증 → 라이브러리 → 시네마틱 이주
Layout ──────────────┘
```

| Discipline | 필수 여부 | 산출물 |
|------------|----------|--------|
| ==Modeling/Surfacing== | 필수 | `SM_WEVR_BGD_Name_Part.fbx`, `T_WEVR_BGD_Name_Var_Dif.png` |
| Layout | 필수 | `LAY_WEVR_BGD_Name_Var.ma` (공간 조합 파일) |

> [!note] 병렬 진행
> 모델링이 확정되면 서피싱 작업 중에도 리거(Character/Prop)나 레이아웃 아티스트(Background)가 작업을 시작할 수 있습니다. 모든 Discipline이 완료되어야 LDS 검증으로 넘어갑니다.

> [!note] 라이브러리 커밋
> 라이브러리 작업(UE 임포트 + SVN 커밋)은 프로젝트 내 권한 구성에 따라 담당자가 달라집니다. VDS 자동화가 예정되어 있습니다.

> [!info] 관련 규칙
> - Discipline별 디렉토리 구조 → [[StyleGuide/DirectoryRules/DCCSource/01 Common Rules#1. Discipline 체계]]
> - 라이브러리 프로젝트 구조 → [[13 Asset Library Management]]
> - 카테고리별 Discipline 필수 여부 → [[StyleGuide/DirectoryRules/DCCSource/01 Common Rules#1.1 카테고리별 Discipline 필수 여부]]

---

## 파이프라인 워크플로우 (모델링/서피싱)

```
1. 컨셉아트 · 레퍼런스 확인
        ↓
2. 모델링
   - Maya 2022, 1 cm unit, Y-up
   - 토폴로지 · 노말 · Smooth 적용 여부 확인
        ↓
3. UV 전개
        ↓
4. 텍스처링
   - 4K PNG, Suffix 준수
        ↓
5. Freeze Transformations + Delete History
        ↓
6. Export
   - FBX → WorkerServer/.../FBX/
   - PNG → WorkerServer/.../Map/
        ↓
7. LDS 임포트
   - 에셋명 교정 → 임포트 → 머티리얼 빌드 → 룩 컨펌
        ↓
8. VDS 검증 통과
        ↓
9. 라이브러리 커밋
```

---

## 납품 전 체크리스트

> [!tip] 체크리스트
> - [ ] Maya 단위: 1 unit = 1 cm
> - [ ] 업 축: Y-up
> - [ ] 피벗: 캐릭터·프랍 = (0,0,0) / 배경 = 논리적 기준점
> - [ ] Smooth 모드 → 실제 적용 여부 확인
> - [ ] 노말 방향 확인 (뒤집힘 없음)
> - [ ] 같은 머티리얼 파트 Combine Mesh 적용
> - [ ] Freeze Transformations 적용
> - [ ] Delete History 적용
> - [ ] 텍스처 해상도: 4K (4096 × 4096)
> - [ ] 텍스처 확장자: PNG만
> - [ ] Texture Suffix 적용 (Dif, Rou, Nor 등)
> - [ ] 파일명 PascalCase 준수, 공백 없음
> - [ ] 납품 경로 확인 (FBX/ vs Map/)
