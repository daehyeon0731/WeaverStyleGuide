---
tags: [style-guide, file, dcc, animation]
aliases: ["DCC 애니메이션 파일 규칙"]
roles: [animator]
---

# 🎬 DCC 애니메이션 파일 명명 규칙

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 애니메이터
> **내용:** DCC 작업 환경에서의 시네마틱 애니메이션 파일명 규칙 (리니어·비리니어)
> **전제:** [[StyleGuide/FileRules/01 Common Rules]]의 공통 규칙을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/FileRules/01 Common Rules]] — 파일 공통 명명 규칙 (시네마틱 에셋 파일명 형식 포함)
> - [[09 Asset Naming]] — 프리픽스/서픽스 리스트
> - [[DirectoryRules/DCCSource/05 Animation]] — DCC 애니메이션 디렉토리 구조
> - [[DirectoryRules/WeaverCinematic/01 NonLinear]] — 비리니어 콘텐츠 규칙
> - [[UnrealEngine/Cinematic]] — 언리얼 엔진 시네마틱 구조

---

## 1. 시네마틱 에셋 파일명 형식

애니메이션은 특정 씬·컷에 종속되므로 ==시네마틱 에셋 파일명 형식==을 따릅니다. 리니어와 비리니어는 ==콘텐츠 식별자 토큰만 다르고 구조는 동일==합니다.

### 리니어 (에피소드 기반)

```
Prefix_EPXX_SXX_CXXXX_PROJECTCODE_ASSETCATEGORY_AssetName_..._Suffix.ext
```

### 비리니어 (캠페인 기반)

```
Prefix_{카테고리약자+제목}_SXX_CXXXX_PROJECTCODE_ASSETCATEGORY_AssetName_..._Suffix.ext
```

콘텐츠 카테고리 약자 13종은 [[DirectoryRules/WeaverCinematic/01 NonLinear#3.2 콘텐츠 카테고리|NonLinear 3.2절]]을 참조하세요.

---

## 2. 퍼블리시 파일

| 프리픽스 | 리니어 예시 | 비리니어 예시 | 확장자 |
|---------|-------------|---------------|--------|
| `ANI_` | `ANI_EP07_S08_C0010_WEVR_CHR_Daehyeon_Suit.ma` | `ANI_SRTIceBucket_S01_C0010_WEVR_CHR_Daehyeon.ma` | `.ma` |
| `AS_` | `AS_EP07_S08_C0010_WEVR_CHR_Daehyeon_Suit.abc` | `AS_SRTIceBucket_S01_C0010_WEVR_CHR_Daehyeon.abc` | `.abc` |
| `AS_` | `AS_EP07_S08_C0010_WEVR_CAM.fbx` | `AS_MSVBloomTitleSong_S01_C0010_WEVR_CAM.fbx` | `.fbx` |

> [!note] 리테이크 정보
> 리테이크 정보는 파일명이 아닌 디렉토리(`Revision/v001/`)가 관리합니다.

> [!note] 날짜는 파일명에 미포함
> 비리니어 콘텐츠 디렉토리(`YYYYMMDD_Title/`)의 날짜는 ==파일명에 포함하지 않습니다==. 종속 에셋은 경로 컨텍스트에 의존하여 식별되며, 동일 제목 충돌은 디렉토리 계층에서 격리됩니다.
