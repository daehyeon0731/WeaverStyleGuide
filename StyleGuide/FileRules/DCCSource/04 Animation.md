---
tags: [style-guide, file, dcc, animation]
aliases: ["DCC 애니메이션 파일 규칙"]
roles: [animator]
---

# 🎬 DCC 애니메이션 파일 명명 규칙

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 애니메이터
> **내용:** DCC 작업 환경에서의 시네마틱 애니메이션 파일명 규칙 (시리즈·캠페인)
> **전제:** [[StyleGuide/FileRules/01 Common Rules]]의 공통 규칙을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/FileRules/01 Common Rules]] — 파일 공통 명명 규칙 (시네마틱 에셋 파일명 형식 포함)
> - [[09 Asset Naming]] — 프리픽스/서픽스 리스트
> - [[DirectoryRules/DCCSource/05 Animation]] — DCC 애니메이션 디렉토리 구조
> - [[FileRules/DCCSource/05 MotionCapture]] — DCC 모션캡쳐 파일 명명 규칙
> - [[DirectoryRules/WeaverCinematic/01 Campaign]] — 캠페인 콘텐츠 규칙
> - [[DirectoryRules/UnrealEngine/05 Cinematic]] — 언리얼 엔진 시네마틱 구조

---

## 1. 시네마틱 에셋 파일명 형식

애니메이션은 특정 씬·컷에 종속되므로 ==시네마틱 에셋 파일명 형식==을 따릅니다. 시리즈와 캠페인은 ==콘텐츠 식별 구간만 다릅니다== — 시리즈는 ==1토큰==(`EP##`), 캠페인은 ==3토큰==(`{캠페인토큰}_{카테고리}_{CT##}`)이며, 씬·컷 이하 구조는 동일합니다.

### 시리즈 (에피소드 기반)

```
Prefix_PROJECTCODE_EPXX_SXX_CXXXX_ASSETCATEGORY_AssetName_..._Suffix.ext
```

### 캠페인 (코드네임 기반)

```
Prefix_PROJECTCODE_{캠페인토큰}_{카테고리약자}_CTXX_SXX_CXXXX_ASSETCATEGORY_AssetName_..._Suffix.ext
```

캠페인 콘텐츠 식별 구간은 `{캠페인토큰}_{카테고리약자}_{CT##}` ==3토큰==입니다 (`PreDebut_SHF_CT01`). 구 융합 CID(`SHF01`)는 ==폐지==되었습니다 — 카테고리 3자 약자는 ==단독 토큰==, 콘텐츠 번호는 ==`CT` + 2자리==입니다. 캠페인 토큰은 DCC 파일명에도 ==전면 포함==됩니다 (구 "경로 전담" 완화 폐지 — 캠페인 토큰이 없으면 캠페인 간 파일명 충돌이 보장됨). 콘텐츠 카테고리 약자 16종은 [[DirectoryRules/WeaverCinematic/01 Campaign|Campaign]]을 참조하세요.

### 씬 범위 — 컷 토큰 생략

퍼블리시 계층은 데이터의 ==적용 범위==가 결정합니다 ([[DirectoryRules/DCCSource/05 Animation]] 2절). 경로에 컷 계층이 없으면 ==파일명에도 컷 토큰이 없습니다==. 컷 토큰 외 나머지 토큰과 순서는 그대로입니다.

| 적용 범위 | 경로 | 파일명 |
|-----------|------|--------|
| 캠페인 · 씬 범위 | `.../CT01/S01/Publish/v003/` | `AS_WEVR_PreDebut_SHF_CT01_S01_CHR_Daehyeon_v003.abc` |
| 캠페인 · 컷 범위 | `.../CT01/S01/C0010/Publish/v003/` | `AS_WEVR_PreDebut_SHF_CT01_S01_C0010_CHR_Daehyeon_v003.abc` |
| 시리즈 · 씬 범위 | `Animation/EP07/S08/Publish/v003/` | `AS_WEVR_EP07_S08_CHR_Daehyeon_v003.abc` |
| 시리즈 · 컷 범위 | `Animation/EP07/S08/C0010/Publish/v003/` | `AS_WEVR_EP07_S08_C0010_CHR_Daehyeon_v003.abc` |

> [!note] `Campaign 5.2절` 풀 인코딩 위반이 아닙니다
> 컷 토큰 생략은 [[DirectoryRules/WeaverCinematic/01 Campaign#5.2 전 산출물 풀 인코딩 — 최소 토큰 완화 폐지|Campaign 5.2절]]의 ==위반이 아닙니다==. 풀 인코딩은 =="경로 계층 전부를 파일명에 담는다"==는 뜻이며, ==없는 계층은 담을 것이 없습니다==.
>
> 5.2절이 폐지한 완화는 "컷 경로 안에 있으니 캠페인 토큰을 빼도 된다"는 ==경로 컨텍스트 의존==이었습니다. 씬 범위 파일은 캠페인 토큰부터 씬까지 ==존재하는 전 계층을 그대로 담으므로== 경로를 벗어나도 식별이 유지됩니다. 이는 [[DirectoryRules/WeaverCinematic/01 Campaign#4.1 경로↔파일명 1:1 대응|경로↔파일명 1:1 대응(4.1절)]]의 직접 귀결입니다.

---

## 2. 퍼블리시 파일

| 프리픽스 | 시리즈 예시 | 캠페인 예시 | 확장자 |
|---------|-------------|---------------|--------|
| `ANI_` | `ANI_WEVR_EP07_S08_C0010_CHR_Daehyeon_Suit.ma` | `ANI_WEVR_PreDebut_SHF_CT01_S01_C0010_CHR_Daehyeon.ma` | `.ma` |
| `AS_` | `AS_WEVR_EP07_S08_C0010_CHR_Daehyeon_Suit.abc` | `AS_WEVR_PreDebut_SHF_CT01_S01_C0010_CHR_Daehyeon.abc` | `.abc` |
| `AS_` | `AS_WEVR_EP07_S08_C0010_CAM.fbx` | `AS_WEVR_PreDebut_MSV_CT01_S01_C0010_CAM.fbx` | `.fbx` |

> [!note] 위 예시는 모두 컷 범위입니다
> 표의 예시는 ==컷 범위== 퍼블리시입니다. ==씬 범위==는 같은 프리픽스·같은 순서에서 컷 토큰(`C####`)만 빠집니다 — `ANI_WEVR_EP07_S08_CHR_Daehyeon_Suit.ma`, `AS_WEVR_PreDebut_SHF_CT01_S01_CHR_Daehyeon.abc`, `AS_WEVR_EP07_S08_CAM.fbx`. 판정 기준은 1절 「씬 범위 — 컷 토큰 생략」을 참조하세요.

> [!note] 리테이크 정보
> 리테이크 정보는 파일명이 아닌 디렉토리(`Revision/v001/`)가 관리합니다.

> [!note] 제목·날짜는 파일명에 미포함
> 캠페인 콘텐츠의 ==제목과 공개일은 Weaver DB가 관리==합니다. 파일명·디렉토리 어디에도 적지 않으며, 콘텐츠 식별은 `{캠페인토큰}_{카테고리}_{CT##}` 구간(`PreDebut_SHF_CT01`)이 담당합니다. 구 `YYYYMMDD_Title/` 날짜 디렉토리는 번호제 전환으로 은퇴했습니다 ([[19 Glossary#5. 용어 변경 이력]]).
