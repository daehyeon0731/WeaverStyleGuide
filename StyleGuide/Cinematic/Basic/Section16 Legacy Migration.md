---
tags: [style-guide, cinematic, pipeline, legacy]
aliases: ["레거시 이관", "Legacy Migration", "레거시 마이그레이션", "문서 재구성 이력"]
roles: [animator, vfx, lighter, compositor]
---

# ♻️ 레거시 이관 (Basic · 부록)

> [[Cinematic|← 시네마틱 챕터]]

> [!note] 이 노트는 Basic — 형식 무관 공유 규칙입니다
> 여기서 다루는 폐지 규칙·이관 원칙은 시리즈·캠페인 공통입니다. 명명·경로 안의 ==콘텐츠 식별 구간== 자리만 형식이 정하며, 그 토큰열의 정본은 [[Campaign Cinematic|캠페인 콘텐츠 식별 구간]]·[[Episode Cinematic|에피소드 콘텐츠 식별 구간]]입니다.

> [!quote] 이 문서의 대상과 내용
> **대상:** 시네마틱 제작 전 직무(애니메이터·VFX·라이터·컴포지터), 그리고 CineWeaver 도구 갱신 담당자
> **내용:** 번호제·풀 인코딩 이전의 ==구 규칙이 왜 폐지되었는지==와 목표 표기로의 대조표, 그리고 이번 문서 통합·분할의 ==재구성 이력==(구 노트/절 → 신 노트 대응표).

---

> [!info] 관련 문서
> - [[Production SOP|제작 SOP]] — 스텝별 데이터 이동. 본 부록의 대조표 원본(§6)
> - [[Pipeline Overview|파이프라인 개요]] — 서버 소스 구조·빌드 흐름. 폐지된 구 표기의 원본
> - [[Frame Timing|프레임 타이밍]] — 시작 프레임·핸들 정본
> - [[Cinematic Structure|시네마틱 구조]] — UE 시네마틱 디렉토리 구조
> - 형식별 콘텐츠 식별 구간 → [[Campaign Cinematic|캠페인 콘텐츠 식별 구간]] · [[Episode Cinematic|에피소드 콘텐츠 식별 구간]]

---

## 1. 이 부록이 다루는 것

Weaver 시네마틱 명명·디렉토리는 ==번호제==와 ==풀 인코딩==(프로젝트코드부터 컷까지 전 계층을 파일명에 담는 원칙)으로 정착했습니다. 그 이전에 흔했던 표기·폴더 구조는 더 이상 유효하지 않으며, 구 자산·구버전 도구 산출물을 만나는 경우를 위해 ==무엇이 왜 폐지되었는지==와 ==어떤 목표 표기로 옮기는지==를 한곳에 모읍니다. 이 부록은 새 규칙을 창작하지 않으며, [[Production SOP|제작 SOP]]·[[Pipeline Overview|파이프라인 개요]]에 흩어져 있던 폐지 근거를 모아 재서술합니다.

마지막 §4는 규칙이 아니라 ==문서 재구성 이력==입니다 — 이번 통합·분할에서 구 노트/절이 어느 신 노트로 옮겨졌는지의 대응표로, 기존 링크를 추적하는 데 씁니다.

---

## 2. 레거시 안티패턴 → 목표 대조표

번호제·풀 인코딩 이전의 흔한 안티패턴을 목표 표기로 옮기는 대조표입니다(캠페인 커버 예시, 예시 프로젝트코드 `WEVR`). 콘텐츠 식별 구간 자리(`PreDebut_CVR_CT01`)는 형식이 정합니다 → 형식 노트.

| 안티패턴 | 목표 | 원칙 |
|---|---|---|
| `MSEQ_{프로젝트코드}_PreDebut_CVRSongTitle_S01` (곡 제목 융합, `CT` 없음) | `MSEQ_{프로젝트코드}_PreDebut_CVR_CT01_S01` | 카테고리 `CVR`과 번호 `CT01`은 별도 토큰, 제목은 DB |
| `AS_CVRSongTitle_S01_{프로젝트코드}_MemberInitial_Basic` (프로젝트코드 중간, `CT`·컷 토큰 없음) | `AS_{프로젝트코드}_PreDebut_CVR_CT01_S01_CHR_Daehyeon_v001.abc` | 프로젝트코드 선행, 풀 인코딩, 상태 접미사 없음 |
| 날짜 폴더 `20260101_SongTitle/` | `Cover/CT01/` | 날짜 은퇴 — 번호제가 충돌 회피·정렬 흡수 |
| `LayOutAdjust` | `LayoutAdjust` | 정본 표기 |

> [!warning] 이관 핵심
> ①프로젝트코드는 시퀀서·레벨·DCC 파일에서 항상 선행(Prefix 바로 뒤), 누락 금지. ②제목 융합 폐지 — 카테고리·번호는 별도 토큰. ③제목·날짜는 파일명·디렉토리에 넣지 않고 Weaver DB가 관리. ④`Basic` 등 상태 접미사 없음 — 최신 Publish가 곧 파이널.

### 2.1 캠페인 — 실제 제작에 쓰인 UE 데이터 이관 목록 (2026-10-20)

실제 제작에 쓰인 캠페인 UE 데이터를 대조해 나온 이관 대상입니다. 기준 데이터는 정본에 가장 가까운 커버 콘텐츠이며, 목표 정본은 [[09 Asset Naming]] · [[FileRules/UnrealEngine/04 Cinematic]] · [[DirectoryRules/UnrealEngine/05 Cinematic]]입니다. **담당 공정** 열로 각 실이 자기 소관을 추려 볼 수 있습니다.

| 안티패턴 | 목표 | 원칙 | 담당 공정 |
|---|---|---|---|
| 프로젝트코드가 중간에 있거나 없음 (`AS_PreDebut_TSR_…_{프로젝트코드}_CH_…`, `CSEQ_PreDebut_…`) | `AS_{프로젝트코드}_PreDebut_TSR_CT01_…` | 프로젝트코드 선행 | 전 공정 |
| 에셋 카테고리 2자 (`_CH_` · `_PR_`) | `_CHR_` · `_PRP_` | Weaver 에셋 카테고리는 3자 | 전 공정 |
| 컷 애니메이션에 `CHR` 없음 · 컴포넌트 없음 (`…_C0010_{캐릭터}_v001`) | `…_C0010_CHR_{캐릭터}_{컴포넌트}_v001` | 컴포넌트(파트) 이름은 바디도 생략하지 않음, 의상 토큰 없음 | 애니메이션 |
| 피직스 베이크 컴포넌트 중복 (`…_Body_Hair_v001` · `…_Body_Body_v001`) | `…_CHR_{캐릭터}_Hair_v001` | 기준 파트 애니메이션 이름에 컴포넌트를 한 번 더 붙이지 않음 | 애니메이션 |
| Take Recorder 기본 산출물 (`…_Subscenes/Animation · Audio`, `BP_…_Cine_…`, `Audio_…_Channel_#`) | `CT##/TakeRecord/SL##/v###/` 아래 정본 이름 | 테이크 원본도 명명 대상 | 모션캡처 |
| 테이크 위치 `S##/Animation/TakeRecord/v###/` · 씬 `Animation/`의 페이셜 원본 | `CT##/TakeRecord/SL##/v###/` | 테이크는 슬레이트에 속함, 테이크 원본은 TakeRecord 아래 | 모션캡처 |
| 테이크 시퀀스 이름 `v001` · 카메라 분리 `SEQ_…_CAM01` | `TSEQ_…_SL01_v001` · `TSEQ_…_SL01_v001_CAM01` | 테이크 시퀀스 접두 `TSEQ_` | 모션캡처 · 프리비즈 |
| 테이크 렌더 큐 `MRQ_…_S01_TakeRecord` · `MRQ_…_SL01_TakeRecord` · 슬레이트 폴더 바로 아래 | `SL##/v###/MRQ_…_SL01_v###` | 테이크 번호를 담고 `_TakeRecord` 말미 없음 | 프리비즈 |
| TakeRecord 밖 버전 (`PSEQ_…_v001`, 씬 SSEQ `…_S01_v001_ANIM`, `MRP_…_S01_v031`) | 버전 없는 이름 하나 · `PSEQ_` 폐기 | 시퀀서 버전은 `TakeRecord/` 아래 `TSEQ_`만 | 프리비즈 · 애니메이션 · 라이팅 · VFX |
| 렌더 큐 프리셋 `RP_` | `MRP_` | 접두 정본 | 애니메이션 · 라이팅 · VFX |
| 렌더 드라이브 테이크 출력 `TakeRecord/SL##/Revision/v###/` | `TakeRecord/SL##/v###/` | 테이크 렌더에는 Revision · Publish 없음 | 프리비즈 |
| 두 드라이브 구분 (`Rendering/…` · `Compositing/…` 드라이브, 드라이브가 곧 디시플린) | 렌더링 드라이브 하나 + 바로 아래 디시플린 폴더 `Animation/` · `Lighting/` · `Effect/` · `Compositing/` | 렌더 폴더의 Revision · Publish = 그 디시플린의 제출 · 승인, 렌더링은 공정이 아님 | 애니메이션 · 라이팅 · VFX · 합성 |
| 렌더 버전 안 `CompSource/` (합성 재료 EXR) | `Compositing/…/C####/Revision/v###/` | 합성 재료는 합성 결과와 함께, 합성 공정이 받는 자리에 | 라이팅 · 합성 |
| `Rendering/…/TakeRecord/` (테이크 렌더) | `Previs/…/TakeRecord/` | 테이크 렌더는 디시플린과 같은 층의 `Previs/` | 프리비즈 |
| `Confirm/` · `Final/` · `Sync/` 디렉토리 | 컨펌 = 그 디시플린 `Revision/` 등록, 파이널 = `Publish/` | 컨펌 · 파이널은 디렉토리가 아니라 등록으로 정해짐 | 라이팅 · VFX · 합성 |
| 캠페인 레벨에 배경 이름 · 라이브러리 이름 레벨을 씬 폴더에 복사 (`ML_{프로젝트코드}_BG_…`, `SL_{프로젝트코드}_{배경}_…`) | `ML_…_CT##_S##` · `SL_…_CT##_S##_{타입}`, 라이브러리 서브레벨은 참조만 | 레벨의 정체성은 씬 | 레벨 · 라이팅 |
| 타입 없는 씬 서브레벨 (`SL_…_CT04_S01`) | `SL_…_CT04_S01_LGT` 등 | 서브레벨 타입 필수 | 레벨 · 라이팅 |
| 컷 범위 레벨 (`C####/Maps/`) | 씬 `Map/` | 레벨의 최소 범주는 씬 | 레벨 · 라이팅 |
| 컷 Sound SSEQ 없음 | 빈 Sound SSEQ | SSEQ 7종 불변, 빈 SSEQ = 쓰지 않음 | 빌드 |
| File Media Source `MS_` | `FMS_` | 접두 정본 | 합성 · 미디어 |
| 씬 캐릭터 BP (`S##/Data/BP_…_S01_{캐릭터}`) | 없앰 | 씬마다 만들던 캐릭터 BP는 쓰지 않음 | 애니메이션 |
| 라이브러리 이름을 그대로 쓴 씬 에셋 (`MI_{프로젝트코드}_PRP_…`) | 콘텐츠 식별자를 담은 이름 | 씬 · 컷 전용 에셋의 디렉토리 · 이름 꼴은 확정 예정 | 해당 에셋 공정 |
| 스틸 포즈 변형 말미 (`…_v001_A` ~ `_I`) | 쓰지 않음 | 채택하지 않은 표기 | 애니메이션 |
| 대소문자 · 오타 (`Predebut` · `V002` · `physicsbake` · `Maps` · `Accesories`) | `PreDebut` · `v002` · `PhysicsBake` · `Map` · `Accessories` | 정본 표기 · 단수형 | 전 공정 |

---

## 3. 폐지된 구 규칙과 사유

[[Pipeline Overview|파이프라인 개요]]가 서버 소스 구조·버전 체계를 서술하며 폐지한 구 표기들을 근거와 함께 모읍니다.

### 3.1 컷 하위 `Animation/` 디시플린 폴더 폐지

구 표기 `{콘텐츠 식별 구간}/{씬}/{컷}/Animation/Publish/v###/`는 ==더 이상 유효하지 않습니다==. 디시플린(`Animation`)은 통일 루트 `{프로젝트}Cinematic/` 바로 아래의 축이며, `Publish/`·`Revision/`은 ==씬·컷 디렉토리에 직접== 붙습니다.

- 근거: `Animation/{콘텐츠 식별 구간}/…/Animation/`은 [[StyleGuide/DirectoryRules/01 Common Rules|디렉토리 공통 규칙]] §8(상위 디렉토리 이름 재사용 금지) 위반이었습니다.
- ==구 → 목표(DCC 루트 통일)==: 구 정본은 "DCC는 디시플린이 최상위, DCC엔 `{프로젝트}Cinematic/` 루트 없음, `WeaverCinematic`는 UE 전용"이었으나, 이제 ==DCC·UE 모두 `{프로젝트}Cinematic/`로 시작==합니다("루트는 통일, 하위 축만 분기"). 그 아래에서 ==DCC는 디시플린 축==(`Animation`·`MotionCapture`·`Sound`), ==UE는 콘텐츠/에셋 축==으로 갈립니다 — ==디시플린 최상위 원칙은 폐지==됩니다.
- ==스코프==: 이 루트 통일은 ==시네마틱 컷 소스 디시플린(Animation·MotionCapture·Sound)에만== 적용되며, ==에셋 제작 DCC(Background·Prop·Character)와 라이브러리 구조는 그대로==입니다. UE 콘텐츠 경로(`Content/WeaverCinematic/{콘텐츠 식별 구간}/{씬}/{컷}/Animation/`)는 문자열이 그대로이나, 이제 `WeaverCinematic`는 ==UE 전용이 아니라 DCC·UE 공통 루트 명명==입니다. 상세 논의는 [[WayToWeaver]].

### 3.2 `R##`(`_Fin`/`_Pin`) 폴더·`_R##` 토큰 폐지

구버전 CineWeaver의 `R##` 폴더(`_Fin`/`_Pin` 상태)와 파일명 `_R##` 토큰은 ==도구 갱신 대상==입니다.

- 목표: 버전은 단일 `v###`로 통일하고, 파일명 말미에 폴더와 동일한 버전 토큰(`_v###`)을 붙입니다. ==VDS가 퍼브 시점에 자동 스탬프==하며 폴더↔파일명 일치를 검증합니다.
- `_Fin`/`_Pin` 상태 접미사는 없으며 ==최신 Publish가 곧 파이널==입니다 — 이전 버전이 더 나으면 새 번호로 재퍼브합니다.
- 예외: 렌더 드라이브 출력물은 파일명 무버전입니다(이미지 시퀀스 프레임 번호와 충돌 → [[Render Composite and Post|렌더·합성·후처리]]).

| 구 표기 | 목표 |
|---|---|
| `R##` 폴더 + `_Fin`/`_Pin` 상태 + 파일명 `_R##` 토큰 | 단일 `v###` 폴더 + 파일명 말미 `_v###`(VDS 자동 스탬프) |

Fin/Pin 상태 모델의 폐지 배경과 단일 `v###` 전환의 상세 논의는 [[WayToWeaver]]에 있으며, 본 노트에는 위 대조표만 남깁니다.

### 3.3 "외부 사운드 경로"의 모순 해소

구 표기에서는 사운드가 시네마틱 트리(`WeaverCinematic/{콘텐츠 식별 구간}/`) ==안==에 있으면서 "외부 사운드 경로 스캔"이라 불렸습니다 — ==트리 안에 있는 것을 외부라 부르는 모순==이었습니다.

- 목표: `Sound/`를 `Animation/`과 나란한 ==독립 디시플린==으로 분리하고, 컷 WAV를 ==콘텐츠 단위 평면 배치==(`Sound/{콘텐츠 식별 구간}/` 직속)합니다. 지금은 컷 WAV가 실제로 컷 소스 트리 밖에 있어 "외부"가 ==경로상의 사실==입니다.
- 사운드=타이밍 마스터로서의 정본 규칙은 [[Sound Data|사운드 데이터]]에 위임합니다.
- ==구 → 목표(Sound Publish 도입)==: 구 정본은 "사운드는 Publish 없는 적용범위 유일 예외"였으나, 이제 사운드도 ==Revision/Publish가 있습니다==(평면 배치 `{프로젝트}Cinematic/Sound/{콘텐츠 식별 구간}/`는 유지). ==재퍼브 규칙==: 사운드 Publish가 갱신되면(예 `v002`) 툴이 ==빌드를 차단==하며, 반영하려면 ==해당 씬/컷을 폐기 후 전체 재빌드==합니다(부분 패치 불가). 컷 WAV는 여전히 ==컷 존재를 정하는 유일한 기준==입니다.

### 3.4 날짜 폴더 은퇴

구 `YYYYMMDD_Title/` 날짜 폴더(예 `20260101_SongTitle/`)는 은퇴했습니다. 정체성은 물리 데이터(번호·코드)가, 표시명·날짜는 Weaver DB가 관리합니다 — 번호제가 충돌 회피·정렬을 흡수하므로 폴더명에 날짜를 넣을 이유가 사라졌습니다.

---

## 4. 문서 재구성 이력

이번 통합·분할에서 구 노트/절이 어느 신 노트로 옮겨졌는지의 대응표입니다. 규칙이 아니라 ==링크 추적용 이력==입니다. 기존 위키링크는 신 노트 이름으로 갱신했고, 신 노트의 `aliases`에 구 노트 이름을 승계해 두어 남은 구 이름 링크도 신 노트로 해결됩니다. (아래 "구 노트" 열의 이름은 이미 삭제된 노트이므로 링크가 아니라 표기로 적습니다.)

| 구 노트 / 절 | → | 신 노트 | 유형 |
|---|---|---|---|
| `Sequencer Naming` + `Sequencer Color` | → | [[Sequencer Naming and Color\|시퀀서 명명과 컬러]] | 통합 |
| `Sound Color Pipeline` §1 (사운드=타이밍 마스터) | → | [[Sound Data\|사운드 데이터]] | 분할·정본화 |
| `Sound Color Pipeline` §2·§3 (컬러·후처리) + `Render Composite Pipeline` | → | [[Render Composite and Post\|렌더·합성·후처리]] | 통합 |
| `Motion Capture Pipeline` §5 (컷 확정 절차) | → | [[Cut Lock Procedure\|컷 잠금 절차]] | 분할 |
| `Production SOP` §6 (레거시 안티패턴→목표) + `Pipeline Overview` 폐지 note | → | [[Legacy Migration\|레거시 이관]] (본 노트) | 신설(부록) |

> [!note] 유지 노트 (재구성 없음)
> 아래 노트는 이번 재구성에서 이름·역할이 유지됩니다 — [[Cinematic Structure|시네마틱 구조]] · [[Frame Timing|프레임 타이밍]] · [[Level Composition|레벨 구성]] · [[Pipeline Overview|파이프라인 개요]] · [[Production SOP|제작 SOP]] · [[Layout Pipeline|레이아웃 공정]] · [[Animation Pipeline|애니메이션 공정]] · [[Camera Pipeline|카메라 공정]] · [[VFX Pipeline|VFX 공정]] · [[Lighting Pipeline|라이팅 공정]] · [[Motion Capture Pipeline|모션캡처 공정]].

> [!question] 미확정 — 키 애니메이션 씬 일반화
> [[Cut Lock Procedure|컷 잠금 절차]]의 ==키 애니메이션 씬 일반화 미확정== 지점은 확정 예정입니다. 값 창작 금지 — 확정 시 해당 노트가 정본입니다.
