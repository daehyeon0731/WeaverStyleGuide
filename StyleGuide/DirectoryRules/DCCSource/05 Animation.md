---
tags: [style-guide, directory, file, dcc, animation]
aliases: ["DCC 애니메이션 구조"]
roles: [animator]
---

# 🎬 DCC 애니메이션 구조

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 애니메이터
> **내용:** DCC 작업 환경에서의 애니메이션 디렉토리 구조 (시리즈·캠페인)
> **전제:** [[StyleGuide/DirectoryRules/01 Common Rules]]와 [[StyleGuide/FileRules/01 Common Rules]]의 공통 규칙을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/DirectoryRules/01 Common Rules]] — 디렉토리 공통 명명 규칙
> - [[DirectoryRules/DCCSource/01 Common Rules]] — DCC 디렉토리 공통 규칙
> - [[StyleGuide/FileRules/01 Common Rules]] — 파일 공통 명명 규칙
> - [[DirectoryRules/WeaverCinematic/01 Campaign]] — 캠페인 콘텐츠 디렉토리 규칙
> - [[DirectoryRules/UnrealEngine/05 Cinematic]] — 언리얼 엔진 시네마틱 구조
> - [[15 Cinematic]] — 시네마틱 규칙
> - [[FileRules/DCCSource/04 Animation]] — DCC 애니메이션 파일 명명 규칙

---

## 1. WeaverCinematic 루트

DCC 서버의 애니메이션 작업 공간은 ==`WeaverCinematic/`== 디렉토리에 통합 저장됩니다. 시리즈(에피소드 기반)와 캠페인(코드네임 기반)이 같은 루트를 공유합니다.

```
Weaver/
└── WeaverCinematic/
    ├── EP07/                    ← 시리즈 (에피소드 접두)
    │   └── S08/C0010/
    └── PreDebut/                ← 캠페인 (코드네임)
        └── Shorts/CT01/S01/C0010/
```

> [!note] 최상위 구분자
> `EP##`로 시작하면 시리즈, PascalCase 캠페인 코드네임으로 시작하면 캠페인입니다.

---

## 2. 시리즈 구조

```
Weaver/
└── WeaverCinematic/
    └── EP07/
        └── S08/
            └── C0010/
                ├── Publish/v003/
                │   └── AS_EP07_S08_C0010_WEVR_CHR_Daehyeon.abc
                └── Revision/v001/
                    └── AS_EP07_S08_C0010_WEVR_CHR_Daehyeon.abc
```

---

## 3. 캠페인 구조

```
Weaver/
└── WeaverCinematic/
    └── PreDebut/                                ← 캠페인 코드네임
        └── Shorts/                              ← 콘텐츠 카테고리 (풀네임)
            └── CT01/                            ← 콘텐츠 번호 (CT##)
                └── S01/
                    └── C0010/
                        ├── Publish/v003/
                        │   └── AS_PreDebut_SRT_CT01_S01_C0010_WEVR_CHR_Daehyeon_v003.abc
                        └── Revision/v001/
```

콘텐츠 번호(`CT##`) 규칙은 [[DirectoryRules/WeaverCinematic/01 Campaign#3.3 콘텐츠 번호|Campaign 3.3절]]을 참조합니다.

> [!note] 제목은 Weaver DB가 관리
> 콘텐츠 디렉토리는 번호만 사용하며, 제목·공개일은 Weaver DB가 관리합니다. 상세는 [[DirectoryRules/WeaverCinematic/01 Campaign#5. 이름-코드 이원화 원칙|Campaign 5절]] 참조.

---

## 4. 파일 명명

| 프리픽스 | 시리즈 예시 | 캠페인 예시 | 확장자 |
|---------|-------------|---------------|--------|
| `ANI_` | `ANI_EP07_S08_C0010_WEVR_CHR_Daehyeon_Suit.ma` | `ANI_PreDebut_SRT_CT01_S01_C0010_WEVR_CHR_Daehyeon.ma` | `.ma` |
| `AS_` | `AS_EP07_S08_C0010_WEVR_CHR_Daehyeon_Suit.abc` | `AS_PreDebut_SRT_CT01_S01_C0010_WEVR_CHR_Daehyeon_v003.abc` | `.abc` |
| `AS_` | `AS_EP07_S08_C0010_WEVR_CAM.fbx` | `AS_PreDebut_SRT_CT01_S01_C0010_WEVR_CAM_v003.fbx` | `.fbx` |

> [!note] 시네마틱 에셋 파일명 형식
> 애니메이션은 특정 씬·컷에 종속되므로 ==콘텐츠 식별자 토큰이 Prefix 바로 뒤==에 위치합니다. 시리즈는 `EP07` 단일 토큰, 캠페인은 ==`{캠페인토큰}_{CAT}_CT##` 세 토큰==(캠페인·카테고리 약자·콘텐츠 번호)이 들어갑니다 — 캠페인 토큰은 생략하지 않습니다.
>
> 파일명 전체 규칙은 [[FileRules/DCCSource/04 Animation]]과 [[StyleGuide/FileRules/01 Common Rules]]을 참조하세요.

> [!note] 작업 파일과 버전
> 작업 파일은 버전을 파일명에 포함하지 않습니다. 버전은 디렉토리 구조(`Publish/v003/`, `Revision/v001/`)가 관리합니다. 퍼블리시 파일명 말미의 `_v###`는 폴더와 동일한 토큰을 VDS가 자동 스탬프한 것입니다 ([[StyleGuide/DirectoryRules/DCCSource/01 Common Rules|DCC 공통 규칙]] 참조).
