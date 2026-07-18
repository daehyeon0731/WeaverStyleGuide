---
tags: [style-guide, directory, file, dcc, character]
aliases: ["DCC 캐릭터 구조"]
roles: [modeler, rigger, surfacing]
---

# 🧑 DCC 캐릭터 에셋 구조

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 캐릭터 모델러, 리거, 서피싱 아티스트
> **내용:** DCC 작업 환경에서의 캐릭터 에셋 디렉토리 구조 및 파일 명명
> **전제:** [[StyleGuide/DirectoryRules/01 Common Rules]]와 [[StyleGuide/FileRules/01 Common Rules]]의 공통 규칙을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/DirectoryRules/01 Common Rules]] — 디렉토리 공통 명명 규칙
> - [[DirectoryRules/DCCSource/01 Common Rules]] — DCC 디렉토리 공통 규칙
> - [[StyleGuide/FileRules/01 Common Rules]] — 파일 공통 명명 규칙
> - [[DirectoryRules/UnrealEngine/04 Character]] — 언리얼 엔진 캐릭터 구조

---

## 1. 디렉토리 구조

```
Weaver/
└── Asset/
    └── Character/
        └── AssetName/
            └── AssetVariation/        (예: Basic, Suit)
                ├── Modeling/
                │   ├── MDL_WEVR_CHR_AssetName_Var.ma    ← 작업 파일
                │   ├── Publish/v003/
                │   │   └── SM_WEVR_CHR_AssetName_Var.fbx
                │   └── Revision/v001/
                │       └── SM_WEVR_CHR_AssetName_Var.fbx
                ├── Rigging/           (필수)
                │   ├── RIG_WEVR_CHR_AssetName_Var.ma
                │   └── Publish/v003/
                │       └── SK_WEVR_CHR_AssetName_Var.fbx
                └── Surfacing/
                    ├── SUR_WEVR_CHR_AssetName_Var.ma
                    └── Publish/v003/
                        ├── T_WEVR_CHR_AssetName_Var_Dif.png
                        └── T_WEVR_CHR_AssetName_Var_Nrm.png
```

---

## 2. Discipline 필수 여부

| Discipline | 필수 여부 | 비고 |
|-----------|:--------:|------|
| Modeling | 필수 | |
| Rigging | ==**필수**== | 캐릭터는 반드시 리깅 필요 — Prop은 선택, Background는 없음 |
| Surfacing | 필수 | |
| Layout | — | 캐릭터에는 Layout 없음 |

> [!tip] ==강조== 표시는 다른 에셋 카테고리와 차이가 있는 Discipline입니다.

---

## 3. 파일 명명

| Discipline | 프리픽스 | 작업 파일 예시 | 퍼블리시 예시 |
|-----------|---------|--------------|-------------|
| Modeling | `MDL_` | `MDL_WEVR_CHR_Daehyeon_Suit.ma` | `SM_WEVR_CHR_Daehyeon_Suit.fbx` |
| Rigging | `RIG_` | `RIG_WEVR_CHR_Daehyeon_Suit.ma` | `SK_WEVR_CHR_Daehyeon_Suit.fbx` |
| Surfacing | `SUR_` | `SUR_WEVR_CHR_Daehyeon_Suit.ma` | `T_WEVR_CHR_Daehyeon_Suit_Dif.png` |

> [!note] 작업 파일과 버전
> 작업 파일은 버전을 파일명에 포함하지 않습니다. 버전은 디렉토리 구조(`Publish/v003/`, `Revision/v001/`)가 관리합니다.

> [!info] 파일 명명 상세
> - [[09 Asset Naming]] — 프리픽스/서픽스 전체 리스트
> - [[10 Texture Suffix]] — 텍스처 서픽스 규칙
> - [[FileRules/DCCSource/03 Character]] — DCC 캐릭터 파일 명명 규칙

---

## 4. Variation 케이스

> [!info] 공통 기준
> Variation 디렉토리 생성 기준과 의사결정 흐름은 [[StyleGuide/DirectoryRules/01 Common Rules#14. ==AssetVariation== 규칙|AssetVariation 규칙]]을 참조하세요.

캐릭터 에셋은 ==의상·헤어 등 메시 형태가 변경==되었을 때 Variation 디렉토리를 생성합니다. 캐릭터는 다른 카테고리보다 Variation이 빈번합니다 — 에피소드별 의상 교체가 일반적이기 때문입니다.

### Variation 디렉토리를 생성하는 경우

| 시나리오 | 변경 내용 | Variation 이름 예시 |
|---------|----------|-------------------|
| 캐릭터의 정장 의상 | ==의상 메시 자체가 다름== | `Daehyeon/Suit/` |
| 캐릭터의 교복 의상 | ==의상 메시 자체가 다름== | `Daehyeon/SchoolUniform/` |
| 모델링된 헤어스타일 변경 | ==헤어 메시 형태 변경== | `Seyeon/PonyTail/` |
| 갑옷/투구 착용 | ==장비 메시 추가== | `Minsu/Armored/` |

> [!example]- 페르소나: 에피소드별 의상 교체
> 캐릭터 대현이 EP01~EP03에서는 캐주얼 복장, EP04부터 정장을 입습니다.
> 캐주얼과 정장은 상의·하의·신발 등 ==의상 메시 전체가 다릅니다==.
>
> **판단:** 메시가 다르므로 → ==Variation 디렉토리 생성==
> ```
> Daehyeon/
> ├── Basic/          ← 캐주얼 복장 (기본)
> │   ├── Modeling/
> │   ├── Rigging/    ← 필수
> │   └── Surfacing/
> └── Suit/           ← 정장
>     ├── Modeling/   ← 별도의 의상 메시
>     ├── Rigging/    ← 의상에 맞는 리깅
>     └── Surfacing/
> ```
> 각 Variation은 독립된 Modeling·Rigging·Surfacing Discipline을 가집니다.
> 의상이 달라지면 리깅도 달라지므로, ==Rigging도 Variation마다 독립==입니다.

### Variation 디렉토리를 생성하지 않는 경우

| 시나리오 | 변경 내용 | 처리 방식 |
|---------|----------|----------|
| 같은 옷의 색상 변경 (셔츠 흰→검정) | ==텍스처만== 변경 | 에셋명으로 구분 (`Vest_White`, `Vest_Black`) |
| 눈 색상 변경 | ==텍스처만== 변경 | 에셋명으로 구분 (`Eye_Brown`, `Eye_Blue`) |
| 피부 상처/흉터 추가 | ==텍스처만== 변경 | 에셋명으로 구분 (`Face_Clean`, `Face_Scarred`) |

> [!example]- 페르소나: 조끼 색상 교체
> 서피싱 아티스트가 대현의 정장 Variation에서 조끼 색상을 검정→회색으로 바꿔달라는 요청을 받았습니다.
> 의상 형태는 동일하고, 조끼 텍스처만 교체합니다.
>
> **판단:** 텍스처만 변경 → ==디렉토리 생성 안 함==
> ```
> Daehyeon/
> └── Suit/
>     └── Surfacing/
>         └── Publish/v003/
>             ├── T_WEVR_CHR_Daehyeon_Suit_Vest_Black_Dif.png
>             └── T_WEVR_CHR_Daehyeon_Suit_Vest_Gray_Dif.png
> ```
> DataTable에 `VestBlack`, `VestGray` 레코드를 등록하여 런타임 전환합니다.

> [!warning] 경계 케이스: 부분 메시 변경
> 캐릭터의 상의만 교체하고 하의·신발은 동일한 경우, ==상의 메시가 변경==되었으므로 Variation 디렉토리를 생성합니다. "부분적 메시 변경"도 메시 변경입니다.
