---
tags: [style-guide, directory, file, dcc, prop]
aliases: ["DCC 프랍 구조"]
roles: [modeler, rigger, surfacing]
---

# 🪑 DCC 프랍 에셋 구조

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 프랍 모델러, 리거, 서피싱 아티스트
> **내용:** DCC 작업 환경에서의 프랍 에셋 디렉토리 구조 및 파일 명명
> **전제:** [[StyleGuide/DirectoryRules/01 Common Rules]]와 [[StyleGuide/FileRules/01 Common Rules]]의 공통 규칙을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/DirectoryRules/01 Common Rules]] — 디렉토리 공통 명명 규칙
> - [[DirectoryRules/DCCSource/01 Common Rules]] — DCC 디렉토리 공통 규칙
> - [[StyleGuide/FileRules/01 Common Rules]] — 파일 공통 명명 규칙
> - [[DirectoryRules/UnrealEngine/03 Prop]] — 언리얼 엔진 프랍 구조

---

## 1. 디렉토리 구조

```
Weaver/
└── Asset/
    └── Prop/
        └── AssetName/
            └── AssetVariation/        (예: Basic, Christmas)
                ├── Modeling/
                │   ├── MDL_WEVR_PRP_AssetName_Var.ma    ← 작업 파일
                │   ├── Publish/v003/
                │   │   └── SM_WEVR_PRP_AssetName_Var.fbx
                │   └── Revision/v001/
                │       └── SM_WEVR_PRP_AssetName_Var.fbx
                ├── Rigging/           (선택 — 리깅이 필요한 Prop만)
                │   ├── RIG_WEVR_PRP_AssetName_Var.ma
                │   └── Publish/v003/
                │       └── SK_WEVR_PRP_AssetName_Var.fbx
                └── Surfacing/
                    ├── SUR_WEVR_PRP_AssetName_Var.ma
                    └── Publish/v003/
                        ├── T_WEVR_PRP_AssetName_Var_Dif.png
                        └── T_WEVR_PRP_AssetName_Var_Nrm.png
```

---

## 2. Discipline 필수 여부

| Discipline | 필수 여부 | 비고 |
|-----------|:--------:|------|
| Modeling | 필수 | |
| Rigging | ==**선택**== | 리깅이 필요한 Prop만 — Character는 필수, Background는 없음 |
| Surfacing | 필수 | |
| Layout | — | 프랍에는 Layout 없음 |

> [!tip] ==강조== 표시는 다른 에셋 카테고리와 차이가 있는 Discipline입니다.

---

## 3. 파일 명명

| Discipline | 프리픽스 | 작업 파일 예시 | 퍼블리시 예시 |
|-----------|---------|--------------|-------------|
| Modeling | `MDL_` | `MDL_WEVR_PRP_Mic_Basic.ma` | `SM_WEVR_PRP_Mic_Basic.fbx` |
| Rigging | `RIG_` | `RIG_WEVR_PRP_Mic_Basic.ma` | `SK_WEVR_PRP_Mic_Basic.fbx` |
| Surfacing | `SUR_` | `SUR_WEVR_PRP_Mic_Basic.ma` | `T_WEVR_PRP_Mic_Basic_Dif.png` |

> [!note] 작업 파일과 버전
> 작업 파일은 버전을 파일명에 포함하지 않습니다. 버전은 디렉토리 구조(`Publish/v003/`, `Revision/v001/`)가 관리합니다.

> [!info] 파일 명명 상세
> - [[09 Asset Naming]] — 프리픽스/서픽스 전체 리스트
> - [[10 Texture Suffix]] — 텍스처 서픽스 규칙
> - [[FileRules/DCCSource/02 Prop]] — DCC 프랍 파일 명명 규칙

---

## 4. Variation 케이스

> [!info] 공통 기준
> Variation 디렉토리 생성 기준과 의사결정 흐름은 [[StyleGuide/DirectoryRules/01 Common Rules#14. ==AssetVariation== 규칙|AssetVariation 규칙]]을 참조하세요.

프랍 에셋은 ==메시 형태가 변경==되었을 때만 Variation 디렉토리를 생성합니다.

### Variation 디렉토리를 생성하는 경우

| 시나리오 | 변경 내용 | Variation 이름 예시 |
|---------|----------|-------------------|
| 우산의 접힌/펼친 상태 | ==메시 형태 자체가 다름== | `Umbrella/Closed/`, `Umbrella/Open/` |
| 기타의 파손 버전 | ==넥 부러짐, 잔해 메시 추가== | `Guitar/Damaged/` |
| 마이크 스탠드 유무 | ==스탠드 지오메트리 추가/제거== | `Mic/Handheld/`, `Mic/WithStand/` |

> [!example]- 페르소나: 우산 에셋
> 모델러가 캐릭터가 실내에서 접은 우산을 들다가, 야외에서 펼치는 장면을 위해 우산 에셋을 제작합니다.
> 접힌 우산과 펼친 우산은 메시 형태가 완전히 다릅니다.
>
> **판단:** 메시가 다르므로 → ==Variation 디렉토리 생성==
> ```
> Umbrella/
> ├── Basic/          ← 접힌 상태 (기본)
> │   ├── Modeling/
> │   └── Surfacing/
> └── Open/           ← 펼친 상태
>     ├── Modeling/   ← 별도의 메시
>     └── Surfacing/
> ```

### Variation 디렉토리를 생성하지 않는 경우

| 시나리오 | 변경 내용 | 처리 방식 |
|---------|----------|----------|
| 같은 머그컵의 색상 변경 | ==텍스처만== 변경 | 에셋명으로 구분 (`Mug_Basic_White`, `Mug_Basic_Black`) |
| 같은 책의 표지 아트 교체 | ==텍스처만== 변경 | 에셋명으로 구분 (`Book_Basic_CoverA`, `Book_Basic_CoverB`) |
| 금속 재질 변경 (크롬→골드) | ==머티리얼만== 변경 | 머티리얼 인스턴스로 구분 |

> [!example]- 페르소나: 대량 바위 에셋
> 모델러가 야외 배경에 배치할 바위를 10종 제작해야 합니다.
> 각 바위는 형태가 다르지만, 하나의 바위 안에서 색상 차이는 없습니다.
>
> **판단:** 각 바위의 ==메시가 다르지만==, 이들은 같은 에셋의 Variation이 아니라 ==동종 에셋의 파일 레벨 Variation==입니다.
> ```
> Rock/
> └── Basic/
>     ├── Modeling/
>     │   └── MDL_WEVR_PRP_Rock_Basic.ma    ← 10종 모두 포함
>     └── Surfacing/
> ```
> 퍼블리시 시 파일명으로 구분합니다:
> `SM_WEVR_PRP_Rock_Var01.fbx`, `SM_WEVR_PRP_Rock_Var02.fbx`, ...
>
> 바위처럼 개별 이름이 무의미한 대량 에셋은 `Var` 한정어를 사용합니다.
> 디렉토리 Variation이 아닌 ==파일명 Variation==인 점에 주의하세요.
