---
tags: [style-guide, directory, file, dcc, background]
aliases: ["DCC 배경 구조"]
roles: [modeler, surfacing, layout]
---

# 🏠 DCC 배경 에셋 구조

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 배경 모델러, 서피싱 아티스트, 레이아웃 아티스트
> **내용:** DCC 작업 환경에서의 배경 에셋 디렉토리 구조 및 파일 명명
> **전제:** [[StyleGuide/DirectoryRules/01 Common Rules]]와 [[StyleGuide/FileRules/01 Common Rules]]의 공통 규칙을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/DirectoryRules/01 Common Rules]] — 디렉토리 공통 명명 규칙
> - [[DirectoryRules/DCCSource/01 Common Rules]] — DCC 디렉토리 공통 규칙
> - [[StyleGuide/FileRules/01 Common Rules]] — 파일 공통 명명 규칙
> - [[DirectoryRules/UnrealEngine/02 Background]] — 언리얼 엔진 배경 구조
> - [[13 Asset Library Management]] — 에셋 라이브러리 관리

---

## 1. 디렉토리 구조

```
Weaver/
└── Asset/
    └── Background/
        └── AssetName/
            └── AssetVariation/        (예: Basic, Christmas)
                ├── Modeling/
                │   ├── MDL_WEVR_BGD_AssetName_Var.ma    ← 작업 파일
                │   ├── Publish/v003/
                │   │   └── SM_WEVR_BGD_AssetName_Var.fbx
                │   └── Revision/v001/
                │       └── SM_WEVR_BGD_AssetName_Var.fbx
                ├── Surfacing/
                │   ├── SUR_WEVR_BGD_AssetName_Var.ma
                │   └── Publish/v003/
                │       ├── T_WEVR_BGD_AssetName_Var_Dif.png
                │       └── T_WEVR_BGD_AssetName_Var_Nrm.png
                └── Layout/            (필수)
                    ├── LAY_WEVR_BGD_AssetName_Var.ma    ← 작업 파일
                    └── Publish/v003/
                        └── LAY_WEVR_BGD_AssetName_Var.ma
```

---

## 2. Discipline 필수 여부

| Discipline | 필수 여부 | 비고 |
|-----------|:--------:|------|
| Modeling | 필수 | |
| Rigging | ==**없음**== | 리깅 필요 요소는 별도 Prop으로 분리 후 Layout에서 참조 |
| Surfacing | 필수 | |
| Layout | ==**필수**== | 배경 전용 Discipline — 다른 카테고리에는 없음 |

> [!tip] ==강조== 표시는 다른 에셋 카테고리와 차이가 있는 Discipline입니다.

---

## 3. 파일 명명

| Discipline | 프리픽스 | 작업 파일 예시 | 퍼블리시 예시 |
|-----------|---------|--------------|-------------|
| Modeling | `MDL_` | `MDL_WEVR_BGD_DanceHall_Basic.ma` | `SM_WEVR_BGD_DanceHall_Basic.fbx` |
| Surfacing | `SUR_` | `SUR_WEVR_BGD_DanceHall_Basic.ma` | `T_WEVR_BGD_DanceHall_Basic_Dif.png` |
| Layout | `LAY_` | `LAY_WEVR_BGD_DanceHall_Basic.ma` | `LAY_WEVR_BGD_DanceHall_Basic.ma` |

> [!note] 작업 파일과 버전
> 작업 파일은 버전을 파일명에 포함하지 않습니다. 버전은 디렉토리 구조(`Publish/v003/`, `Revision/v001/`)가 관리합니다.

> [!info] 파일 명명 상세
> - [[09 Asset Naming]] — 프리픽스/서픽스 전체 리스트
> - [[10 Texture Suffix]] — 텍스처 서픽스 규칙
> - [[FileRules/DCCSource/01 Background]] — DCC 배경 파일 명명 규칙

---

## 4. Variation 케이스

> [!info] 공통 기준
> Variation 디렉토리 생성 기준과 의사결정 흐름은 [[StyleGuide/DirectoryRules/01 Common Rules#14. ==AssetVariation== 규칙|AssetVariation 규칙]]을 참조하세요.

배경 에셋은 ==조형 변경==과 ==레이아웃(배치) 변경== 모두 Variation 디렉토리 생성 사유가 됩니다.

### Variation 디렉토리를 생성하는 경우

| 시나리오 | 변경 내용 | Variation 이름 예시 |
|---------|----------|-------------------|
| 댄스홀에 크리스마스 장식 추가 | 트리, 조명, 화환 등 ==새 지오메트리 추가== | `DanceHall/Christmas/` |
| 건물의 파괴된 버전 | 벽 붕괴, 잔해 등 ==메시 형태 변경== | `Building/Damaged/` |
| 같은 공간의 가구 재배치 | 동일 오브젝트, ==배치 위치 변경== | `LivingRoom/PartySetup/` |

> [!example]- 페르소나: 크리스마스 에피소드
> 레이아웃 아티스트가 "크리스마스 파티 씬"을 위한 댄스홀 버전을 요청받았습니다.
> 기존 댄스홀에 크리스마스 트리, 벽면 화환, 천장 조명이 추가됩니다.
>
> **판단:** 새 지오메트리가 추가되므로 → ==Variation 디렉토리 생성==
> ```
> DanceHall/
> ├── Basic/          ← 기본 댄스홀
> └── Christmas/      ← 크리스마스 장식 추가
>     ├── Modeling/   ← 추가된 장식물 메시 포함
>     ├── Surfacing/
>     └── Layout/     ← 장식물 배치 포함
> ```

### Variation 디렉토리를 생성하지 않는 경우

| 시나리오 | 변경 내용 | 처리 방식 |
|---------|----------|----------|
| 벽 페인트 색상 변경 | ==텍스처만== 변경 | 에셋명으로 구분 (`Wall_Blue`, `Wall_Red`) |
| 바닥 재질 변경 (나무→타일) | ==머티리얼만== 변경 | 에셋명으로 구분 (`Floor_Wood`, `Floor_Tile`) |
| 낮/밤 분위기 전환 | ==라이팅==은 에셋이 아님 | 시퀀서에서 관리, 에셋 Variation 아님 |

> [!example]- 페르소나: 벽지 변경
> 서피싱 아티스트가 거실 벽을 파란색에서 베이지색으로 바꿔달라는 요청을 받았습니다.
> 메시는 동일하고 텍스처만 교체합니다.
>
> **판단:** 텍스처만 변경 → ==디렉토리 생성 안 함==
> ```
> LivingRoom/
> └── Basic/
>     ├── Material/   ← MI_WEVR_BGD_LivingRoom_Basic_Wall_Blue
>     │                  MI_WEVR_BGD_LivingRoom_Basic_Wall_Beige
>     └── Texture/    ← 색상별 텍스처
> ```
> DataTable에 `WallBlue`, `WallBeige` 레코드를 등록하여 런타임 전환합니다.
