---
tags: [style-guide, directory, cinematic]
aliases: ["비리니어 콘텐츠 디렉토리", "비리니어"]
roles: [animator, lighter, vfx, compositor]
---

# 🎬 비리니어 콘텐츠 디렉토리 규칙

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 애니메이터, 라이터, VFX 아티스트, 합성사
> **내용:** 쇼츠·뮤직비디오·커버곡·방송 등 비에피소드 콘텐츠의 DCC/UE 디렉토리 구조, 콘텐츠 카테고리 약자, 파일 명명 규칙
> **전제:** [[StyleGuide/DirectoryRules/01 Common Rules]]의 공통 규칙을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/DirectoryRules/01 Common Rules]] — 디렉토리 공통 규칙
> - [[15 Cinematic]] — 시네마틱 프로젝트 구조 (리니어)
> - [[05 Naming Rules]] — 기본 명명법
> - [[19 Glossary]] — S, C 등 시네마틱 구분자 정의

---

## 1. WeaverCinematic 디렉토리

비리니어 콘텐츠는 ==`WeaverCinematic`== 디렉토리에 저장됩니다. 리니어 콘텐츠와 동일한 루트 디렉토리를 공유하며, 최상위 계층의 명칭 패턴으로 자동 구분됩니다.

| 영역 | 경로 |
|------|------|
| DCC (WorkerServer) | `WeaverCinematic/` |
| UE (프로젝트 Content) | `Content/WeaverCinematic/` |

> [!note] 리니어와의 공존
> 리니어(에피소드 기반)와 비리니어는 같은 `WeaverCinematic` 루트 아래 공존합니다.
> - 리니어: `EP07/` — 에피소드 접두 계층
> - 비리니어: `PreDebut/`, `HypeUp/` 등 — 캠페인 코드네임 계층

---

## 2. 디렉토리 계층 구조

```
WeaverCinematic/
  {CampaignCodename}/          ← 활동기간 (캠페인 코드네임)
    {ContentCategory}/         ← 콘텐츠 카테고리 (MusicVideo, Shorts, ...)
      {ContentTitle}/          ← 콘텐츠 제목 (충돌 가능 시 YYYYMMDD_Title)
        S01/                   ← 씬
          C0010/               ← 컷
          C0020/
```

DCC 서버(WorkerServer)와 UE 프로젝트(Content)는 이 계층을 ==동일하게== 유지합니다.

---

## 3. 계층별 규칙

### 3.1 활동기간 — 캠페인 코드네임

활동기간은 ==고유한 캠페인 코드네임==을 사용합니다. 프로젝트 코드네임 원칙과 동일합니다.

> [!note] 코드네임 원칙
> - ==PascalCase==
> - 활동마다 고유한 이름 — 번호 접미사 없음
> - 시계열 정렬은 파일시스템이 아닌 Weaver 플랫폼이 관리

| 예시 | 설명 |
|------|------|
| `PreDebut/` | 데뷔 전 활동기간 |
| `Debut/` | 데뷔 활동기간 |
| `HypeUp/` | 컴백 캠페인 코드네임 |
| `Bloom/` | 후속 컴백 코드네임 |

> [!danger] 금지
> - `Comeback01/` — 번호 접미사로 순서 부여 금지 (중간 삽입 시 전체 재번호 문제)
> - `Season01/` — 폐기된 한정어
> - `Era01/` — 대중 공개 마케팅 용어, 내부 파일시스템 사용 부적합

> [!warning] 코드네임 유일성 책임
> 동일 캠페인 유형(Comeback, Single 등)이 반복될 경우, 각 활동은 반드시 고유한 코드네임을 가져야 합니다.
> 코드네임-활동 기간 매핑은 Weaver 플랫폼 또는 어드민이 관리하며 파일시스템에는 반영하지 않습니다.

---

### 3.2 콘텐츠 카테고리

콘텐츠 타입을 PascalCase 고정 명칭으로 분류합니다. 각 카테고리는 ==3자 약자==를 보유하며, 파일명 토큰으로 사용됩니다 ([4. 콘텐츠 카테고리 약자](#4-콘텐츠-카테고리-약자) 참조).

| 디렉토리명               | 약자    | 콘텐츠 타입              |
| ------------------- | ----- | ------------------- |
| `MusicVideo/`       | `MSV` | 뮤직비디오               |
| `Shorts/`           | `SRT` | 쇼츠, 릴스 등 단편 세로형 콘텐츠 |
| `CoverSong/`        | `CSG` | 커버곡 영상              |
| `CoverDance/`       | `CVD` | 커버 댄스               |
| `Performance/`      | `PRF` | 퍼포먼스 영상             |
| `PromotionalVideo/` | `PMV` | 홍보 영상 (PV)          |
| `Teaser/`           | `TSR` | 티저                  |
| `Poster/`           | `PST` | 공식 홍보 포스터 렌더        |
| `StillCut/`         | `STL` | 화보 스틸컷              |
| `Interview/`        | `ITW` | 인터뷰                 |
| `BehindTheScenes/`  | `BTS` | 비하인드 영상             |
| `Documentary/`      | `DOC` | 다큐멘터리               |
| `Broadcast/`        | `BCT` | 방송 출연 영상            |

> [!tip] 콘텐츠 타입 추가
> 위 목록에 없는 타입이 필요한 경우, PD 및 파이프라인 담당자와 협의 후 추가합니다. 추가 시 ==에셋 카테고리(CHR/PRP/BGD/VFX)와 충돌하지 않는 3자 약자==를 부여합니다.

---

### 3.3 콘텐츠 제목

콘텐츠 제목은 기본적으로 ==PascalCase 단일 명칭==을 사용합니다.
단, 동일 제목의 반복 충돌이 예상되는 카테고리에는 ==`YYYYMMDD_Title`== 형식을 적용합니다.

| 카테고리 | 제목 형식 | 이유 |
|---------|----------|------|
| `MusicVideo/` | `Title` | 캠페인당 고유 제목, 충돌 없음 |
| `Shorts/` | `YYYYMMDD_Title` | 동일 곡 챌린지 반복, 활동기간당 고밀도 |
| `CoverSong/` | `YYYYMMDD_Title` | 동일 곡 반복 커버 가능 |
| `CoverDance/` | `YYYYMMDD_Title` | 동일 곡 반복 커버 가능 |
| `Performance/` | `YYYYMMDD_Title` | 라이브·공연 반복 |
| `PromotionalVideo/` | `Title` | 캠페인 내 식별 가능 |
| `Teaser/` | `Title` | 캠페인당 여러 개 가능하나 제목이 구분자 역할 |
| `Poster/` | `Title` | 제목만으로 구분 |
| `StillCut/` | `Title` | 제목만으로 구분 |
| `Interview/` | `YYYYMMDD_Title` | 시점 구분 유의미 |
| `BehindTheScenes/` | `YYYYMMDD_Title` | 시점 구분 유의미 |
| `Documentary/` | `Title` | 제목만으로 구분 |
| `Broadcast/` | `YYYYMMDD_Title` | 방송 회차 반복 |

> [!tip] YYYYMMDD 예외 허용 근거
> ==`YYYYMMDD`== 날짜 접두어는 파일시스템의 알파벳 정렬을 시계열 정렬로 전환합니다.
> 일반 규칙에서는 숫자로 시작하는 디렉토리명을 금지하지만, 다음 두 조건을 동시에 만족하는 경우에 한해 예외를 인정합니다:
> 1. 제목 충돌 회피 수단이 날짜 외에 없음 (같은 곡의 챌린지가 다른 주에 반복)
> 2. 시계열 정렬이 작업 효율에 직접 영향 (활동기간 내 고밀도 콘텐츠)
>
> 이 예외는 ==콘텐츠 제목 레벨에만== 적용됩니다. 상위 계층(활동기간, 카테고리)에는 적용하지 않습니다.

---

### 3.4 씬/컷 계층

리니어 콘텐츠와 동일한 S/C 계층을 사용합니다.

| 레벨 | 형식 | 예시 |
|------|------|------|
| 씬 | `S` + 2자리 | `S01` |
| 컷 | `C` + 4자리, 10단위 증가 | `C0010`, `C0020` |

---

## 4. 콘텐츠 카테고리 약자

콘텐츠 카테고리 약자는 ==파일명의 제목 토큰 앞에 접합==되어, 제목의 맥락을 단일 토큰으로 식별 가능하게 합니다. 리니어의 `EP07`(타입 `EP` + 식별자 `07` 융합) 패턴과 ==동일 원리==입니다.

### 4.1 융합 원칙

```
리니어:   EP07           = [EP] + [07]              (타입 + 번호)
비리니어: SRTIceBucket   = [SRT] + [IceBucket]      (타입 + 제목)
          MSVTitlesong   = [MSV] + [Titlesong]
          CSGWinter      = [CSG] + [Winter]
```

> [!note] 단일 토큰 규칙
> 약자와 제목은 ==밑줄 없이 융합==되어 **하나의 토큰**을 이룹니다. `split('_')` 파싱 시 단일 토큰으로 추출됩니다.

### 4.2 에셋 카테고리와의 구분

콘텐츠 카테고리 약자(`MSV`, `SRT` 등)는 에셋 카테고리(`CHR`, `PRP`, `BGD`, `VFX`)와 ==충돌하지 않도록== 설계되어 있으며, 파일명에서 ==위치가 다릅니다==:

| 토큰 위치 | 역할 | 예시 |
|-----------|------|------|
| 2번째 (Prefix 바로 뒤) | 콘텐츠 카테고리 + 제목 | `AS_**SRTIceBucket**_S00_C0000_...` |
| 6번째 (ProjectCode 뒤) | 에셋 카테고리 | `..._WEVR_**CHR**_Daehyeon` |

위치가 고정되므로 파싱·시각적 혼동 모두 방지됩니다.

---

## 5. 날짜 전담 원칙

> [!quote] 원칙
> ==YYYYMMDD 날짜 토큰은 DCC·UE 양쪽 디렉토리에만 존재한다.==  
> ==DCC 파일명, UE 에셋 이름에는 절대 포함하지 않는다.==

### 5.1 날짜 배치 위치

| 계층 | 날짜 포함 여부 | 역할 |
|------|---------------|------|
| DCC 서버 디렉토리 (`20260320_IceBucket/`) | **포함** | 원본 아카이브 — 모든 버전·시점 공존, 정렬·충돌 격리 |
| UE 프로젝트 디렉토리 (`20260320_IceBucket/`) | **포함** | UE 에셋 참조 격리, 임포트 메타 경로 |
| DCC 알렘빅·퍼블리시 파일명 | **미포함** | 종속 에셋은 경로 컨텍스트에 의존 |
| UE 시퀀서·에셋 이름 | **미포함** | UE 풀 경로 참조가 모호성 해소 |

### 5.2 동일 제목 충돌 격리

동일 제목의 콘텐츠가 서로 다른 시점에 제작될 경우, 디렉토리 계층에서 물리적으로 격리됩니다.

```
WeaverCinematic/PreDebut/Shorts/20260320_IceBucket/S01/C0010/
WeaverCinematic/PreDebut/Shorts/20260810_IceBucket/S01/C0010/
```

UE는 ==임포트 메타에 원본 경로(날짜 포함)==를 저장하므로, 같은 이름의 에셋이 서로 다른 날짜 디렉토리에 공존해도 리임포트·참조 체인이 끊기지 않습니다.

### 5.3 종속 에셋 단독 식별 완화

시퀀서(MSEQ/CSEQ/SSEQ)는 단독 식별 대상이므로 경로 풀 인코딩(캠페인·카테고리·제목·씬·컷)을 유지합니다.
반면 컷 디렉토리에 종속된 에셋(애니메이션 알렘빅, 컷 VFX 등)은 ==경로 컨텍스트에 의존한 식별==을 허용하며, 파일명은 최소 토큰(씬·컷·프로젝트·에셋카테고리·에셋명)만 포함합니다.

---

## 6. 파일 명명

### 6.1 UE 시퀀서

```
마스터 시퀀서:  MSEQ_WEVR_{Campaign}_{카테고리약자+제목}_S##
컷 시퀀서:     CSEQ_WEVR_{Campaign}_{카테고리약자+제목}_S##_C####
서브 시퀀서:   SSEQ_WEVR_{Campaign}_{카테고리약자+제목}_S##_C####_{TYPE}
              SSEQ_WEVR_{Campaign}_{카테고리약자+제목}_S##_{TYPE}        ← 씬 단위
```

> [!example]- 예시
> - `MSEQ_WEVR_PreDebut_SRTIceBucket_S01`
> - `CSEQ_WEVR_PreDebut_SRTIceBucket_S01_C0010`
> - `SSEQ_WEVR_PreDebut_SRTIceBucket_S01_C0010_ANIM`
> - `MSEQ_WEVR_Bloom_MSVTitlesong_S01`
> - `CSEQ_WEVR_Bloom_MSVTitlesong_S01_C0010`

### 6.2 DCC 애니메이션 알렘빅

```
AS_{카테고리약자+제목}_S##_C####_WEVR_{에셋카테고리}_{에셋명}.abc
```

> [!example]- 예시
> - `AS_SRTIceBucket_S01_C0010_WEVR_CHR_Daehyeon.abc`
> - `AS_MSVTitlesong_S01_C0010_WEVR_CHR_Daehyeon_Suit.abc`
> - `AS_SRTIceBucket_S01_C0010_WEVR_CAM.fbx`

> [!note] 리니어 대비 토큰 구성
> 리니어: `AS_EP07_S08_C0010_WEVR_CHR_Daehyeon.abc`
> 비리니어: `AS_SRTIceBucket_S01_C0010_WEVR_CHR_Daehyeon.abc`
> ==리니어의 `EP07` 자리를 비리니어의 `{카테고리약자+제목}` 융합 토큰이 대체==합니다. 토큰 수는 동일합니다.

---

## 7. 전체 예시

> [!example]- DCC 서버 구조 예시
> ```
> WeaverCinematic/
>   PreDebut/
>     Shorts/
>       20260101_IceChallenge/
>         S01/
>           C0010/Animation/Publish/v003/AS_SRTIceChallenge_S01_C0010_WEVR_CHR_Daehyeon.abc
>           C0020/
>       20260108_DanceChallenge/
>         S01/
>           C0010/
>   Debut/
>     MusicVideo/
>       BloomTitleSong/
>         S01/
>           C0010/Animation/Publish/v003/AS_MSVBloomTitleSong_S01_C0010_WEVR_CHR_Daehyeon.abc
>           C0020/
>         S02/
>           C0030/
>     Shorts/
>       20260415_BloomChallenge/
>         S01/
>           C0010/
>     Broadcast/
>       20260501_MusicBank/
>         S01/
>           C0010/
>   HypeUp/
>     CoverSong/
>       20260701_SummerVibes/
>         S01/
>           C0010/
> ```

> [!example]- UE 프로젝트 구조 예시
> ```
> Content/WeaverCinematic/
>   Debut/
>     MusicVideo/
>       BloomTitleSong/
>         S01/
>           MSEQ_WEVR_Debut_MSVBloomTitleSong_S01
>           Map/ML_Debut_MSVBloomTitleSong_S01_DanceHall_Basic
>           C0010/
>             CSEQ_WEVR_Debut_MSVBloomTitleSong_S01_C0010
>             Animation/AS_MSVBloomTitleSong_S01_C0010_WEVR_CHR_Daehyeon
>     Shorts/
>       20260415_BloomChallenge/
>         S01/
>           MSEQ_WEVR_Debut_SRTBloomChallenge_S01
>           C0010/
>             CSEQ_WEVR_Debut_SRTBloomChallenge_S01_C0010
> ```
