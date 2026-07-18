---
tags: [style-guide, directory, file, dcc, animation]
aliases: ["DCC 애니메이션 구조"]
roles: [animator]
---

# 🎬 DCC 애니메이션 구조

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 애니메이터
> **내용:** DCC 작업 환경에서의 애니메이션 디렉토리 구조 (리니어·비리니어)
> **전제:** [[StyleGuide/DirectoryRules/01 Common Rules]]와 [[StyleGuide/FileRules/01 Common Rules]]의 공통 규칙을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/DirectoryRules/01 Common Rules]] — 디렉토리 공통 명명 규칙
> - [[DCCSource/Common Rules]] — DCC 디렉토리 공통 규칙
> - [[StyleGuide/FileRules/01 Common Rules]] — 파일 공통 명명 규칙
> - [[DirectoryRules/WeaverCinematic/01 NonLinear]] — 비리니어 콘텐츠 디렉토리 규칙
> - [[UnrealEngine/Cinematic]] — 언리얼 엔진 시네마틱 구조
> - [[15 Cinematic]] — 시네마틱 규칙
> - [[FileRules/DCCSource/04 Animation]] — DCC 애니메이션 파일 명명 규칙

---

## 1. WeaverCinematic 루트

DCC 서버의 애니메이션 작업 공간은 ==`WeaverCinematic/`== 디렉토리에 통합 저장됩니다. 리니어(에피소드 기반)와 비리니어(캠페인 기반)가 같은 루트를 공유합니다.

```
Weaver/
└── WeaverCinematic/
    ├── EP07/                    ← 리니어 (에피소드 접두)
    │   └── S08/C0010/
    └── PreDebut/                ← 비리니어 (캠페인 코드네임)
        └── Shorts/
            └── 20260320_IceBucket/S01/C0010/
```

> [!note] 최상위 구분자
> `EP##`로 시작하면 리니어, PascalCase 캠페인 코드네임으로 시작하면 비리니어입니다.

---

## 2. 리니어 구조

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

## 3. 비리니어 구조

```
Weaver/
└── WeaverCinematic/
    └── PreDebut/                                ← 캠페인 코드네임
        └── Shorts/                              ← 콘텐츠 카테고리
            └── 20260320_IceBucket/              ← YYYYMMDD_Title (충돌 가능 카테고리만)
                └── S01/
                    └── C0010/
                        ├── Publish/v003/
                        │   └── AS_SRTIceBucket_S01_C0010_WEVR_CHR_Daehyeon.abc
                        └── Revision/v001/
```

카테고리별 제목 형식(Title vs YYYYMMDD_Title)은 [[DirectoryRules/WeaverCinematic/01 NonLinear#3.3 콘텐츠 제목|NonLinear 3.3절]]을 참조합니다.

> [!note] 날짜 전담 원칙
> YYYYMMDD 날짜 토큰은 ==디렉토리에만== 존재합니다. 파일명에는 포함하지 않습니다. 상세는 [[DirectoryRules/WeaverCinematic/01 NonLinear#5. 날짜 전담 원칙|NonLinear 5절]] 참조.

---

## 4. 파일 명명

| 프리픽스 | 리니어 예시 | 비리니어 예시 | 확장자 |
|---------|-------------|---------------|--------|
| `ANI_` | `ANI_EP07_S08_C0010_WEVR_CHR_Daehyeon_Suit.ma` | `ANI_SRTIceBucket_S01_C0010_WEVR_CHR_Daehyeon.ma` | `.ma` |
| `AS_` | `AS_EP07_S08_C0010_WEVR_CHR_Daehyeon_Suit.abc` | `AS_SRTIceBucket_S01_C0010_WEVR_CHR_Daehyeon.abc` | `.abc` |
| `AS_` | `AS_EP07_S08_C0010_WEVR_CAM.fbx` | `AS_SRTIceBucket_S01_C0010_WEVR_CAM.fbx` | `.fbx` |

> [!note] 시네마틱 에셋 파일명 형식
> 애니메이션은 특정 씬·컷에 종속되므로 ==콘텐츠 식별자 토큰이 Prefix 바로 뒤==에 위치합니다. 리니어는 `EP07`, 비리니어는 `{카테고리약자}{제목}` 융합 토큰이 들어갑니다.
>
> 파일명 전체 규칙은 [[FileRules/DCCSource/04 Animation]]과 [[StyleGuide/FileRules/01 Common Rules]]을 참조하세요.

> [!note] 작업 파일과 버전
> 작업 파일은 버전을 파일명에 포함하지 않습니다. 버전은 디렉토리 구조(`Publish/v003/`, `Revision/v001/`)가 관리합니다.
