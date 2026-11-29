---
tags: [style-guide, file, unreal, cinematic]
aliases: ["UE 시네마틱 파일 규칙"]
roles: [lighter, animator, compositor]
---

# 🎬 언리얼 엔진 시네마틱 파일 명명 규칙

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 라이터, 애니메이터, 컴포지터
> **내용:** 언리얼 엔진 시네마틱 프로젝트의 파일 명명, 시퀀서 명명법 (시리즈·캠페인)
> **전제:** [[StyleGuide/FileRules/01 Common Rules]]의 공통 규칙, [[11 Unreal Common]]의 공통 준수 사항을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/FileRules/01 Common Rules]] — 파일 공통 명명 규칙
> - [[DirectoryRules/UnrealEngine/05 Cinematic]] — 언리얼 시네마틱 디렉토리 구조
> - [[DirectoryRules/WeaverCinematic/01 Campaign]] — 캠페인 콘텐츠 규칙
> - [[Cinematic Structure]] — 시네마틱 규칙 (레벨 구성)
> - [[Sequencer Naming and Color]] — 시퀀서 컬러 규칙
> - [[17 Render Guide]] — 렌더 출력 파일 명명 규칙

---

## 1. 시퀀서 명명법

시퀀서 에셋은 역할에 따라 네 가지로 구분합니다.

| 구분 | Prefix | 역할 |
|------|--------|------|
| ==MSEQ== | `MSEQ_` | 씬 전체를 담는 마스터 시퀀스 |
| ==CSEQ== | `CSEQ_` | 컷 단위 시퀀스 |
| ==SSEQ== | `SSEQ_` | 타입별 서브시퀀스 |
| ==TSEQ== | `TSEQ_` | 테이크 시퀀스 — TakeRecorder 녹화 시퀀스와 그 카메라 분리 시퀀스 (캠페인 `CT##/TakeRecord/` · 시리즈 `EP##/TakeRecord/` 아래만) |

### 1.1 형식

#### 시리즈 (에피소드 기반)

```
MSEQ_PROJECTCODE_EPXX_SXX
CSEQ_PROJECTCODE_EPXX_SXX_CXXXX
SSEQ_PROJECTCODE_EPXX_SXX_CXXXX_{TYPE}      ← 컷 단위
SSEQ_PROJECTCODE_EPXX_SXX_{TYPE}            ← 씬 단위
TSEQ_PROJECTCODE_EPXX_SLXX_v###             ← 테이크 (EP##/TakeRecord/SL##/v###/)
TSEQ_PROJECTCODE_EPXX_SLXX_v###_CAMXX       ← 카메라 분리 (EP##/TakeRecord/SL##/v###/)
```

#### 캠페인 (코드네임 기반)

```
MSEQ_PROJECTCODE_{캠페인토큰}_{카테고리약자}_CTXX_SXX
CSEQ_PROJECTCODE_{캠페인토큰}_{카테고리약자}_CTXX_SXX_CXXXX
SSEQ_PROJECTCODE_{캠페인토큰}_{카테고리약자}_CTXX_SXX_CXXXX_{TYPE}
SSEQ_PROJECTCODE_{캠페인토큰}_{카테고리약자}_CTXX_SXX_{TYPE}
TSEQ_PROJECTCODE_{캠페인토큰}_{카테고리약자}_CTXX_SLXX_v###          ← 테이크 (CT##/TakeRecord/SL##/v###/)
TSEQ_PROJECTCODE_{캠페인토큰}_{카테고리약자}_CTXX_SLXX_v###_CAMXX    ← 카메라 분리 (CT##/TakeRecord/SL##/v###/)
```

> [!note] 테이크 시퀀스 — `TSEQ_`
> 테이크는 시네마틱 씬이 아니라 ==슬레이트(`SL##`)==에 속하므로 씬 · 컷 토큰 대신 `SL##`를 씁니다. `_v###`는 ==테이크 번호==이고, 카메라 분리 시퀀스는 뒤에 `_CAM##`를 붙입니다. `TSEQ_`는 프리비즈라는 공정이 아니라 테이크라는 대상을 가리킵니다. 그래서 프리비즈에 쓰지 않는 녹화에도 같은 이름을 씁니다.

> [!note] 캠페인 토큰 — 코드네임 또는 축약 코드 (선택, ==전부 아니면 전무==)
> 캠페인 토큰은 기본적으로 ==코드네임 그대로== 씁니다 (`PreDebut`). 원하는 경우 ==대문자 4자 축약 코드==(예: `PDBT`)를 캠페인 생성 시 ==1회 확정==해 사용할 수 있습니다 — 채택한 캠페인은 ==모든 파일명·에셋명에서 코드만==, 미채택 캠페인은 ==코드네임만== 사용하며 혼용은 금지됩니다. 매핑은 Weaver DB가 관리하고 VDS가 혼용을 검증합니다.
> - ==디렉토리는 항상 코드네임==(PascalCase)입니다 — 축약 코드는 파일명·에셋명 전용.
> - 콘텐츠 번호(`CT##`)가 캠페인×카테고리 스코프로 리셋되므로, 캠페인 토큰이 없으면 캠페인 간 이름이 충돌합니다 — ==제거하지 마십시오==. 캠페인 토큰은 DCC 파일명을 포함한 ==모든 파일명==에 들어갑니다. 근거 → [[DirectoryRules/WeaverCinematic/01 Campaign]]

> [!example]- 시리즈 예시
> ```
> MSEQ_WEVR_EP07_S08
> CSEQ_WEVR_EP07_S08_C0010
> SSEQ_WEVR_EP07_S08_C0010_ANIM
> SSEQ_WEVR_EP07_S08_ANIM              ← 씬 단위 SSEQ (Subsequence/ 내)
> ```

> [!example]- 캠페인 예시 (뮤직비디오)
> ```
> MSEQ_WEVR_PreDebut_MSV_CT01_S01
> CSEQ_WEVR_PreDebut_MSV_CT01_S01_C0010
> SSEQ_WEVR_PreDebut_MSV_CT01_S01_C0010_ANIM
> SSEQ_WEVR_PreDebut_MSV_CT01_S01_ANIM
> ```

> [!example]- 캠페인 예시 (쇼츠)
> ```
> MSEQ_WEVR_PreDebut_SHF_CT01_S01
> CSEQ_WEVR_PreDebut_SHF_CT01_S01_C0010
> SSEQ_WEVR_PreDebut_SHF_CT01_S01_C0010_ANIM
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

> [!note] SSEQ 7종은 늘 만듭니다 — 빈 SSEQ = 쓰지 않음
> 컷 · 씬의 SSEQ는 위 7종을 ==늘 모두 만듭니다==. 형식은 채우고, ==비어 있으면 그 컷(씬)에서 쓰지 않는다는 뜻==입니다 — 예: 음원을 씬(`S##/Sound/`)에 둔 컷의 Sound SSEQ.

### 1.3 주의 사항

> [!warning] 시퀀서 명명 주의
> - 캐릭터 이니셜이나 테마 등으로 분류하며, `v003` 등 버전 표기는 사용하지 않습니다. ==예외는 `TakeRecord/` 아래의 `TSEQ_`뿐==이며, 이때 `_v###`는 테이크 번호입니다.
> - 캐릭터 이름을 제외한 모든 이름은 ==줄여서 사용하지 않습니다.== (캠페인 축약 코드는 별도 규칙의 예외 — 위 note 참조)
> - 콘텐츠 카테고리 약자(`MSV`, `SHF` 등)는 ==단독 토큰==이며, 콘텐츠 번호는 별도의 ==`CT##` 토큰==입니다 (`SHF_CT01`). 옛 융합 토큰(`SHF01`)은 ==폐지==되었습니다.

> [!note] 제목·날짜는 시퀀서 이름에 미포함
> 캠페인 콘텐츠의 ==제목과 공개일은 Weaver DB가 관리==합니다. 시퀀서 이름에는 어느 쪽도 포함하지 않으며, 콘텐츠 식별은 `{캠페인토큰}_{카테고리}_{CT##}` 구간이 담당합니다. 구 `YYYYMMDD_Title/` 날짜 디렉토리는 번호제 전환으로 은퇴했습니다 ([[19 Glossary#5. 용어 변경 이력]]).

---

## 2. 레벨 명명

### 2.1 시리즈

**메인레벨(ML):**

```
ML_PROJECTCODE_EPXX_SXX_BackgroundName_Variation
```

**서브레벨(SL):**

```
SL_PROJECTCODE_EPXX_SXX_BackgroundName_Variation_Type
```

### 2.2 캠페인

**메인레벨(ML):**

```
ML_PROJECTCODE_{캠페인토큰}_{카테고리약자}_CTXX_SXX
```

**서브레벨(SL):**

```
SL_PROJECTCODE_{캠페인토큰}_{카테고리약자}_CTXX_SXX_Type[_자유]
```

> [!note] 캠페인 레벨에는 배경 정보를 넣지 않습니다 (2026-10-19)
> - 레벨의 ==정체성은 씬==입니다. 어느 배경을 쓰는지는 씬과 에셋의 ==관계==라 Weaver DB(에셋 사용)가 압니다 — 배경을 바꾸거나 드레싱을 바꿔도 레벨 이름 · 참조가 흔들리지 않습니다. 시퀀서(`MSEQ_…_S01`)와 같은 꼴입니다.
> - 서브레벨은 ==타입(`_LGT` 등)까지가 표준==이고 필수입니다. 그 뒤 덧붙임(`_Day` 등)은 자유입니다.
> - 라이브러리 배경 서브레벨은 씬 폴더로 ==복사하지 않고 그대로 참조==합니다.
> - 레벨의 최소 범주는 ==씬==입니다 — 컷 범위 레벨을 만들지 않습니다.

> [!example]- 캠페인 예시
> ```
> ML_WEVR_PreDebut_MSV_CT01_S01
> SL_WEVR_PreDebut_MSV_CT01_S01_LGT
> SL_WEVR_PreDebut_MSV_CT01_S01_LGT_Day
> SL_WEVR_PreDebut_MSV_CT01_S01_VFX
> ```

### 2.3 서브레벨 타입

서브레벨 타입은 라이브러리 관리 프로젝트의 서브레벨을 그대로 사용합니다.

| 타입 | 용도 |
|------|------|
| `_LGT` | 환경 라이팅 |
| `_VFX` | 환경 VFX |
| `_구역이름` | 배경 구역 분할 (대규모 배경) |
