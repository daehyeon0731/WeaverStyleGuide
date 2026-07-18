---
tags: [style-guide, file, unreal, cinematic]
aliases: ["UE 시네마틱 파일 규칙"]
roles: [lighter, animator, compositor]
---

# 🎬 언리얼 엔진 시네마틱 파일 명명 규칙

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 라이터, 애니메이터, 컴포지터
> **내용:** 언리얼 엔진 시네마틱 프로젝트의 파일 명명, 시퀀서 명명법 (리니어·비리니어)
> **전제:** [[StyleGuide/FileRules/01 Common Rules]]의 공통 규칙, [[11 Unreal Common]]의 공통 준수 사항을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/FileRules/01 Common Rules]] — 파일 공통 명명 규칙
> - [[DirectoryRules/UnrealEngine/05 Cinematic]] — 언리얼 시네마틱 디렉토리 구조
> - [[DirectoryRules/WeaverCinematic/01 NonLinear]] — 비리니어 콘텐츠 규칙
> - [[15 Cinematic]] — 시네마틱 규칙 (레벨 구성)
> - [[16 Sequencer Color]] — 시퀀서 컬러 규칙
> - [[17 Render Guide]] — 렌더 출력 파일 명명 규칙

---

## 1. 시퀀서 명명법

시퀀서 에셋은 역할에 따라 세 가지로 구분합니다.

| 구분 | Prefix | 역할 |
|------|--------|------|
| ==MSEQ== | `MSEQ_` | 씬 전체를 담는 마스터 시퀀스 |
| ==CSEQ== | `CSEQ_` | 컷 단위 시퀀스 |
| ==SSEQ== | `SSEQ_` | 타입별 서브시퀀스 |

### 1.1 형식

#### 리니어 (에피소드 기반)

```
MSEQ_PROJECTCODE_EPXX_SXX
CSEQ_PROJECTCODE_EPXX_SXX_CXXXX
SSEQ_PROJECTCODE_EPXX_SXX_CXXXX_{TYPE}      ← 컷 단위
SSEQ_PROJECTCODE_EPXX_SXX_{TYPE}            ← 씬 단위
```

#### 비리니어 (캠페인 기반)

```
MSEQ_PROJECTCODE_{Campaign}_{카테고리약자+제목}_SXX
CSEQ_PROJECTCODE_{Campaign}_{카테고리약자+제목}_SXX_CXXXX
SSEQ_PROJECTCODE_{Campaign}_{카테고리약자+제목}_SXX_CXXXX_{TYPE}
SSEQ_PROJECTCODE_{Campaign}_{카테고리약자+제목}_SXX_{TYPE}
```

> [!example]- 리니어 예시
> ```
> MSEQ_WEVR_EP07_S08
> CSEQ_WEVR_EP07_S08_C0010
> SSEQ_WEVR_EP07_S08_C0010_ANIM
> SSEQ_WEVR_EP07_S08_ANIM              ← 씬 단위 SSEQ (Subsequence/ 내)
> ```

> [!example]- 비리니어 예시 (뮤직비디오)
> ```
> MSEQ_WEVR_Debut_MSVBloomTitleSong_S01
> CSEQ_WEVR_Debut_MSVBloomTitleSong_S01_C0010
> SSEQ_WEVR_Debut_MSVBloomTitleSong_S01_C0010_ANIM
> SSEQ_WEVR_Debut_MSVBloomTitleSong_S01_ANIM
> ```

> [!example]- 비리니어 예시 (쇼츠)
> ```
> MSEQ_WEVR_PreDebut_SRTIceBucket_S01
> CSEQ_WEVR_PreDebut_SRTIceBucket_S01_C0010
> SSEQ_WEVR_PreDebut_SRTIceBucket_S01_C0010_ANIM
> ```

### 1.2 SSEQ 타입

| 타입 | 용도 |
|------|------|
| `ANIM` | 캐릭터·오브젝트 애니메이션 |
| `LGT` | 라이팅 |
| `CAM` | 카메라 |
| `VFX` | 이펙트 |
| `Sound` | 사운드 |
| `LayoutAdjust` | 레이아웃 조정 |
| `Media` | 미디어 트랙 |

### 1.3 주의 사항

> [!warning] 시퀀서 명명 주의
> - 캐릭터 이니셜이나 테마 등으로 분류하며, `v003` 등 버전 표기는 사용하지 않습니다.
> - 캐릭터 이름을 제외한 모든 이름은 ==줄여서 사용하지 않습니다.==
> - 콘텐츠 카테고리 약자(`MSV`, `SRT` 등)와 제목은 ==밑줄 없이 융합==하여 단일 토큰을 이룹니다.

> [!note] 날짜는 시퀀서 이름에 미포함
> 비리니어 콘텐츠 디렉토리(`YYYYMMDD_Title/`)의 날짜는 ==시퀀서 이름에 포함하지 않습니다==. UE 풀 경로 기반 에셋 참조가 동일 이름 에셋 간 모호성을 해소합니다.

---

## 2. 레벨 명명

### 2.1 리니어

**메인레벨(ML):**

```
ML_EPXX_SXX_BackgroundName_Variation
```

**서브레벨(SL):**

```
SL_EPXX_SXX_BackgroundName_Variation_Type
```

### 2.2 비리니어

**메인레벨(ML):**

```
ML_{Campaign}_{카테고리약자+제목}_SXX_BackgroundName_Variation
```

**서브레벨(SL):**

```
SL_{Campaign}_{카테고리약자+제목}_SXX_BackgroundName_Variation_Type
```

> [!example]- 비리니어 예시
> ```
> ML_Debut_MSVBloomTitleSong_S01_DanceHall_Basic
> SL_Debut_MSVBloomTitleSong_S01_DanceHall_Basic_LGT
> SL_Debut_MSVBloomTitleSong_S01_DanceHall_Basic_VFX
> ```

### 2.3 서브레벨 타입

서브레벨 타입은 라이브러리 관리 프로젝트의 서브레벨을 그대로 사용합니다.

| 타입 | 용도 |
|------|------|
| `_LGT` | 환경 라이팅 |
| `_VFX` | 환경 VFX |
| `_구역이름` | 배경 구역 분할 (대규모 배경) |
