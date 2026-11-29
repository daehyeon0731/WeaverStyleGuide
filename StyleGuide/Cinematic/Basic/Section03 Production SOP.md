---
tags: [style-guide, cinematic, pipeline, sop]
aliases: ["Production SOP", "제작 SOP", "시네마틱 제작 절차", "데이터 이동 SOP"]
roles: [animator, vfx, lighter, compositor]
---

# 📋 제작 SOP (스텝별 데이터 이동)

> [[Cinematic|← 시네마틱 챕터]]

> [!note] 이 노트는 Basic — 형식 무관 공유 규칙입니다
> 스텝 순서·데이터 이동·프레임·레벨은 시리즈·캠페인 공통입니다. 명명·경로 안의 ==콘텐츠 식별 구간== 자리만 형식이 정하며, 그 토큰열의 정본은 [[Campaign Cinematic|캠페인 콘텐츠 식별 구간]]·[[Episode Cinematic|에피소드 콘텐츠 식별 구간]]입니다.

> [!quote] 이 문서의 대상과 내용
> **대상:** 시네마틱 제작 전 직무 (애니메이터·VFX·라이터·컴포지터)
> **내용:** 콘텐츠 1편을 서버 소스에서 최종 렌더까지 만드는 ==제작 스텝 순서==와, 각 스텝에서 ==데이터 이동==(입력→배치→산출). 작업 방법 상세는 각 공정 문서로 링크.

> [!note] 캠페인의 제작 순서 · 판정은 [[Campaign Production SOP|캠페인 제작 SOP]] (2026-10-20)
> 이 노트는 ==형식 무관 데이터 이동==만 다룹니다. 캠페인의 큰 단계(기획 → 촬영 → 프리비즈 → 샷 리스트 → 빌드 → 컷 공정)와 단계별 판정은 캠페인 제작 SOP가 정본입니다.

---

> [!info] 관련 문서
> - [[Pipeline Overview|파이프라인 개요]] — 빌드 개요·도식·원리 (본 문서의 짝문서)
> - [[Decision SOP|의사결정 SOP]] — 각 스텝 산출물의 제출·리뷰·상태 전이 (데이터 SOP의 짝)
> - [[Cinematic Structure|시네마틱 구조]] — UE 시네마틱 디렉토리 구조
> - 형식별 콘텐츠 식별 구간·디렉토리 계층 → [[Campaign Cinematic|캠페인 콘텐츠 식별 구간]] · [[Episode Cinematic|에피소드 콘텐츠 식별 구간]]
> - [[FileRules/UnrealEngine/04 Cinematic]] — 시퀀서·레벨 명명 규칙
> - [[Sequencer Naming and Color]] — 폴더·트랙 컬러
> - [[17 Render Guide]] — 렌더링 드라이브(디시플린별)·`v` 선행성
> - [[14 Media Rules]] — MOV·미디어 소스 규칙
> - [[19 Glossary]] — MSEQ/CSEQ/SSEQ·서버 3종 용어
> - 공정 상세: [[Layout Pipeline|레이아웃 공정]] · [[Motion Capture Pipeline|모션캡처 공정]] · [[Animation Pipeline|애니메이션 공정]] · [[Camera Pipeline|카메라 공정]] · [[Lighting Pipeline|라이팅 공정]] · [[VFX Pipeline|VFX 공정]] · [[Render Composite and Post|렌더 출력 · 합성 공정]] · [[Sound Data|사운드·컬러 공정]]

---

## 1. 이 문서가 보여주는 것 (스텝 = 데이터 경로)

[[Pipeline Overview|파이프라인 개요]]가 빌드의 ==개요·원리·도식==(왜 이렇게 설계했는가)을 다룬다면, 본 문서는 그 원리를 ==스텝 순서==(S1~S8)에 따라 데이터가 어디서 와서 어디로 가는가로 다시 꿰어 냅니다. 개요와 SOP는 중복이 아니라 ==관점 차이==입니다 — 개요는 "무엇이·왜"의 참조서, SOP는 "언제·어디로"의 작업 순서표입니다. 각 스텝은 작업 방법을 상술하지 않고 [입력:어디서]→[배치:무엇으로]→[산출:어디로]의 데이터 이동만 고정하며, 방법 상세는 해당 공정 문서로 링크합니다. 서술은 ==형식 무관==이며(콘텐츠 식별 구간 자리만 형식이 채웁니다 → [[Campaign Cinematic|캠페인]]·[[Episode Cinematic|에피소드]]), DCC 서버측과 UE측 데이터 이동을 ==양쪽 모두== 다룹니다.

> [!note] 축(Axis)의 차이 — 스텝을 읽을 때의 전제
> 같은 원칙("사용 범위가 배치 위치를 결정한다")이 DCC 서버는 ==디시플린== 축, UE는 ==에셋 타입== 축으로 나타납니다. 루트 `{프로젝트}Cinematic/`는 DCC·UE 공통이며, 콘텐츠 식별 구간~컷 계층(`{콘텐츠 식별 구간}/{씬}/{컷}`)도 양쪽 동일하고 루트 바로 아래 축과 씬 하위만 갈립니다. 축·서버 소스 구조 상세 → [[Pipeline Overview|파이프라인 개요]] §2·§4.

---

## 2. 데이터 이동 전체 지도

서버 소스는 ==프리프로덕션(애니메틱·가편집)==이 컷을 나눠 만든 컷 WAV에서 출발하며, 이후 서버 소스(WorkerServer) → CineWeaver 빌드 → UE 시퀀서 → 렌더 순으로 흐릅니다. 스텝(S1~S8)이 이 흐름의 각 마디입니다.

```mermaid
flowchart LR
  subgraph PRE["프리프로덕션 (SOP 스코프 상류)"]
    direction TB
    EDIT["애니메틱 · 가편집<br/>컷 분할·타이밍 확정"]
  end

  subgraph DCC["DCC 서버 (WorkerServer · {프로젝트}Cinematic/) · 디시플린 축"]
    direction TB
    SND["Sound/<br/>컷 WAV (콘텐츠 직속 평면)<br/>★ 컷 존재를 정하는 유일한 기준"]
    KEY["키 애니메이션<br/>직접 키 작업"]
    MOC["MotionCapture/<br/>취득 원본"]
    ANI["Animation/…/Publish/v###<br/>씬·컷 범위 소스 (abc·fbx)"]
  end

  CW{{"CineWeaver 빌드<br/>씬 1회 + 컷 루프"}}

  subgraph UE["UE (Content/{프로젝트}Cinematic) · 에셋 타입 축"]
    direction TB
    MSEQ["MSEQ — 씬 마스터"]
    CSEQ["CSEQ — 컷"]
    SSEQ["SSEQ 7종<br/>①Sound ②CAM ③ANIM<br/>④VFX ⑤LGT ⑥LayoutAdjust ⑦Media"]
  end

  RND["MSEQ 렌더 → 렌더링 드라이브<br/>Lighting / Effect / Compositing / Final"]

  EDIT -->|"가편집 컷 → 컷 WAV 추출"| SND
  KEY -->|"키 애니 → Publish"| ANI
  MOC -.->|"DCC에서 정리 후"| ANI
  SND -->|"S1 컷 목록·길이 확정"| CW
  ANI -->|"S1 임포트 버전 해석"| CW
  CW -->|"S3 계층 자동 생성"| MSEQ
  MSEQ --> CSEQ --> SSEQ
  SSEQ -->|"S8 렌더 인계"| RND
```

> [!info] 표기 규약 — 콘텐츠 식별 구간
> 명명·경로의 ==콘텐츠 식별 구간== 자리는 형식이 정하는 토큰열입니다. 디렉토리는 코드네임·풀네임, 파일명은 코드를 쓰며, 프로젝트코드(예시 프로젝트 `WEVR`)는 ==맨 앞 선행==. 형식별 토큰열 정의 → [[Campaign Cinematic|캠페인 콘텐츠 식별 구간]]·[[Episode Cinematic|에피소드 콘텐츠 식별 구간]]. 상세 → [[Pipeline Overview|파이프라인 개요]] §2.

> [!note] 경로 골격 (캠페인 커버 `CT01` 예시)
> 아래는 콘텐츠 식별 구간이 에피소드 값(`EP07`)일 때의 골격입니다 — 형식별 값은 각 형식 노트가 정본입니다.
> - **DCC:** `WeaverCinematic/Sound/EP07/` (평면) · `WeaverCinematic/Animation/EP07/S01/Publish/v###/`
> - **UE:** `Content/WeaverCinematic/EP07/S01/` 하위에 `MSEQ`, `Map/`(ML·SL), `Subsequence/`(씬 SSEQ), `Animation/`, `C0010/`(CSEQ + `Subsequence/`)
> - 커버는 안무를 씬 전체가 공유 → 애님이 ==씬 범위==(`S01/Animation/`). 컷 폴더는 `CSEQ`+`Subsequence/`만 갖습니다.

> [!info] 서버 3종 (데이터 이동의 주체)
> `WorkerServer`(소스 원본) / `ValidationServer`(VDS — 검증·클린업·`Publish/v###` 생성) / `LibraryServer`(파이널 에셋 저장소). 상세 → [[12 Server Management]].

---

## 3. 스텝별 데이터 이동

각 스텝은 [입력:어디서]→[배치:무엇으로]→[산출:어디로]로만 고정합니다. 방법 상세는 링크로 넘깁니다. 파일명 예시는 예시 프로젝트 `WEVR` 기준이며, 콘텐츠 식별 구간은 에피소드 형식 값(`EP07`)으로 예시합니다 — 형식별 정본은 [[Campaign Cinematic|캠페인]]·[[Episode Cinematic|에피소드]] 노트입니다.

### 3.1 S1 입력 확인 게이트

빌드가 소비할 소스가 서버에 존재하고 최신 `Publish/`가 유효한지 확인합니다. 컷 목록·길이는 전적으로 컷 WAV로 결정됩니다.

| 구분 | 내용 |
|---|---|
| **입력:어디서** | `WeaverCinematic/Sound/{콘텐츠 식별 구간}/`의 컷 WAV 전체, `WeaverCinematic/Animation/…/Publish/` 최신 `v###` |
| **배치:무엇으로** | 컷 WAV 파일명에서 ==컷 목록 역산==. 임포트 대상 = `Publish/` 최신 `v###` 하나 |
| **산출:어디로** | 확정된 컷 목록 + 컷별 입력 버전 해석표 → S3 빌드 입력 |

> [!quote] 컷 길이는 오디오가 결정한다
> 컷의 존재·길이는 사운드 파일이 결정합니다. 컷 존재를 정하는 유일한 기준 = ==외부 사운드 경로 스캔==. (→ [[Pipeline Overview|파이프라인 개요]] §1.2)

> [!note] 캠페인은 컷 존재의 정본이 샷 리스트(Weaver DB)입니다 — [[Sound Data|사운드 데이터]] §1 캠페인 note

> [!warning] `Revision/`은 입력이 아니다
> 임포트 대상은 `Publish/`의 최신 `v###` 하나뿐. `Revision/v###/`은 항상 제외합니다.

### 3.2 S2 콘텐츠 등록·번호·디렉토리

콘텐츠를 Weaver DB에 등록해 콘텐츠 식별 구간을 확정하고, DCC·UE 양쪽에 디렉토리를 생성합니다. 제목·공개일은 파일명·디렉토리 어디에도 넣지 않습니다.

| 구분 | 내용 |
|---|---|
| **입력:어디서** | Weaver DB 콘텐츠 등록 |
| **배치:무엇으로** | 형식이 정한 스코프에서 콘텐츠 식별 구간 채번·확정 (토큰열 → 형식 노트) |
| **산출:어디로** | DCC = `WeaverCinematic/Animation/{콘텐츠 식별 구간}/…` (디시플린 축), UE = `Content/WeaverCinematic/{콘텐츠 식별 구간}/…` (에셋타입 축) |

> [!note] 같은 계층, 다른 축
> S2 산출 디렉토리는 콘텐츠 계층이 DCC·UE 동일하고 축만 다릅니다 — 구조 상세 → [[Pipeline Overview|파이프라인 개요]] §2. UE에는 `MotionCapture/` 디렉토리가 생기지 않으며, 모캡은 DCC에서 애니메이션으로 정리된 뒤 UE `Animation/`으로 반입됩니다(→ [[Motion Capture Pipeline|모션캡처 공정]]).

> [!quote] 이름-코드 이원화
> 정체성은 물리 데이터(번호·코드), 표시명은 Weaver DB. 구 `YYYYMMDD_Title/` 날짜 폴더는 은퇴했습니다.

### 3.3 S3 CineWeaver 빌드

서버 소스를 읽어 `MSEQ/CSEQ/SSEQ` 계층을 자동 생성합니다. 씬 레벨 1회 + 컷 루프이며 멱등 가드가 있습니다.

| 구분 | 내용 |
|---|---|
| **입력:어디서** | S1의 컷 목록 + `WeaverCinematic/Sound/`·`WeaverCinematic/Animation/…/Publish/v###` 소스 |
| **배치:무엇으로** | 씬 1회 + 컷 루프로 `MSEQ/CSEQ/SSEQ` 자동 생성 (내부 실행 순서 → [[Pipeline Overview\|파이프라인 개요]] §3) |
| **산출:어디로** | `WeaverCinematic/{콘텐츠 식별 구간}/{씬}/`에 `MSEQ`, `C####/CSEQ`, 각 `Subsequence/` SSEQ |

> [!warning] 멱등 가드
> `MSEQ`가 이미 존재하면 정식 빌드는 경고 후 중단. ==프리뷰 빌드==는 별도 모드로 컷 WAV 없이 `MSEQ`를 만들지 않으며(가편집 소재만), 이후 정식 빌드를 막지 않습니다.

> [!example]- 빌드 산출 시퀀서 명명 (WEVR · 에피소드 예시)
> - 씬 마스터 `MSEQ_WEVR_EP07_S01`
> - 컷 `CSEQ_WEVR_EP07_S01_C0010`
> - 컷 SSEQ `SSEQ_WEVR_EP07_S01_C0010_ANIM` · 씬 SSEQ `SSEQ_WEVR_EP07_S01_ANIM`
> 콘텐츠 식별 구간 자리(`EP07`)는 형식이 정합니다 → 형식 노트. 시퀀서명에 버전(`v###`)은 쓰지 않습니다. 규칙 → [[Sequencer Naming and Color]] · [[FileRules/UnrealEngine/04 Cinematic]].

> [!warning] 콘텐츠 식별 구간·프로젝트코드는 생략하지 않는다
> 콘텐츠 번호는 형식별 스코프로 리셋되므로, 식별 토큰이 빠지면 서로 다른 콘텐츠의 1호 파일명이 동일해져 충돌이 ==보장==됩니다. 시퀀서·레벨(ML/SL)·에셋·WAV·MOV·DCC 파일 모두 ==프로젝트코드부터== 컷까지 담습니다(없는 계층만 생략).

### 3.4 S4 Sound ① (컷 길이 확정)

SSEQ 빌드 순서 1순위. 컷 WAV를 Sound Wave로 반입해 각 컷 길이를 먼저 확정합니다.

| 구분 | 내용 |
|---|---|
| **입력:어디서** | `WeaverCinematic/Sound/{콘텐츠 식별 구간}/{프로젝트코드}_{콘텐츠 식별 구간}_{씬}_{컷}.wav` (평면 배치) |
| **배치:무엇으로** | Sound Wave(`SW_`) 반입 → Audio Track. 컷 길이 = `Round(오디오길이_초 × fps)` |
| **산출:어디로** | 컷 `Subsequence/…_Sound`, 확정 컷 길이가 나머지 SSEQ에 전파 |

> [!success] Sound 평면 배치 (확정)
> 컷 WAV는 컷 계층을 ==정의하는 입력==이라 `{프로젝트}Cinematic/Sound/` 디시플린 축 아래 콘텐츠 직속 ==평면 배치==됩니다. 예외는 이 ==평면 배치==(씬/컷 계층으로 분기하지 않고 콘텐츠 직속에 나열)뿐이며, ==Revision/Publish 체계는 다른 디시플린과 동일==하게 적용됩니다(구 "Publish 없는 예외"는 폐기 — 아래 재퍼브 콜아웃 참조). 근거·서버 소스 구조 상세 → [[Pipeline Overview|파이프라인 개요]] §2.2.

> [!warning] 사운드 Publish 재퍼브 = 씬·컷 전체 재빌드
> 사운드도 Revision/Publish 체계를 따릅니다. 사운드 Publish가 갱신되면(예: `v002`) 툴이 빌드를 차단하며, 반영하려면 해당 씬·컷을 폐기한 뒤 전체를 다시 빌드해야 합니다. 부분 패치는 불가합니다. 규칙 정본 → [[Sound Data|사운드·컬러 공정]].

### 3.5 S5 CAM ② (카메라 + 참조 MOV)

카메라 FBX에서 키를 추출해 CineCamera에 재기록하고, 참조 MOV를 미디어 트랙으로 오버레이합니다. 카메라는 ==컷 범위==입니다.

| 구분 | 내용 |
|---|---|
| **입력:어디서** | `…/C####/Publish/v###/AS_{프로젝트코드}_{콘텐츠 식별 구간}_{씬}_{컷}_CAM_v###.fbx` + `{프로젝트코드}_{콘텐츠 식별 구간}_{씬}_{컷}_v###.mov` |
| **배치:무엇으로** | FBX → Level Sequence 임포트 후 키 추출 → Camera Cut + CineCamera. MOV → FileMediaSource "MOV Overlay" |
| **산출:어디로** | 컷 `Subsequence/…_CAM` |

> [!note] 카메라 키 처리
> 키를 프레임 번호 그대로(시프트 0) CineCamera에 재기록. FocalLength 키는 삭제(UE 오토 포커스가 재기록). 상세 → [[Camera Pipeline|카메라 공정]].

> [!note] 참조 MOV = 프로젝트코드 선행 + 버전
> 참조/오버레이 MOV(DCC 검수 화면, `Publish/v###` 하위 소스)는 프로젝트코드를 선행하고 버전 스탬프를 유지합니다. 렌더 출력 MOV(무버전 — 프레임 번호가 버전 대신, [[17 Render Guide]])와는 다른 산출물입니다.

### 3.6 S6 ANIM ③ (캐릭터·프랍 — 사용 범위가 배치를 결정)

애니메이션은 ==사용 범위에 따라== 씬 범위 또는 컷 범위에 놓입니다. 커버처럼 한 곡 안무를 씬 전체 컷이 공유하면 ==씬 범위==입니다 — "사용 범위 = 배치 위치" 원칙의 대표 실사례.

| 구분 | 내용 |
|---|---|
| **입력:어디서** | 씬 범위: `WeaverCinematic/Animation/…/{씬}/Publish/v###/AS_{프로젝트코드}_{콘텐츠 식별 구간}_{씬}_CHR_{멤버}_v###.abc` (컷 토큰 없음) |
| **배치:무엇으로** | `.abc` → Geometry Cache Track, `.fbx` → Skeletal Animation Track. 파일 하나당 한 트랙 |
| **산출:어디로** | 씬 범위 → `{씬}/Animation/` + 씬 `…_ANIM`. 컷 범위일 때만 `C####/Animation/` + `…_C####_ANIM` |

> [!success] 씬 범위 파일명은 컷 토큰을 생략한다 (확정)
> 씬 범위 파일은 경로에 컷 계층이 없으므로 ==파일명에서도 `C####`를 생략==합니다 — 토큰을 뺀 것이 아니라 담을 계층이 없는 것.

> [!note] 확장자 분기 · 멤버 토큰
> `.abc` → 지오메트리 캐시, `.fbx` → 스켈레탈 애니메이션(파일 하나당 한 트랙). 확장자 분기·에셋 접두(`GEOC_`) 정본 → [[Pipeline Overview\|파이프라인 개요]] §5. 캐릭터는 합의된 이니셜을 `_CHR_` 뒤에 붙입니다(예 `_CHR_Daehyeon`). 공정 상세 → [[Animation Pipeline\|애니메이션 공정]].

### 3.7 S7 VFX·LGT·LayoutAdjust·Media ④~⑦

나머지 SSEQ를 빌드 순서대로 생성합니다. 라이팅은 레벨(ML/SL)과 SSEQ에 역할별로 배치합니다.

| # | SSEQ 타입 | 산출 SSEQ (컷 예시) |
|---|---|---|
| ④ | VFX | `…_C0010_VFX` |
| ⑤ | LGT | `…_C0010_LGT` |
| ⑥ | LayoutAdjust | `…_C0010_LayoutAdjust` |
| ⑦ | Media | `…_C0010_Media` |

> [!note] 레벨 배치와 라이팅 역할
> 메인레벨 `ML_{프로젝트코드}_{콘텐츠 식별 구간}_{씬}_<배경>_Basic`, 서브레벨 `SL_{프로젝트코드}_{콘텐츠 식별 구간}_{씬}_<배경>_Basic_LGT`(환경 라이팅)/`_VFX`. 기본 배경 라이트 = `SL_LGT`, 연출 라이트(키/림/필) = `SSEQ_LGT`에 ==Spawnable==, 기존 라이트 컷별 조절 = ==Possessable==. 시네마틱 레벨명은 시퀀서와 동일하게 프로젝트코드를 선행합니다. 상세 → [[Lighting Pipeline|라이팅 공정]] · [[Level Composition|레벨 구성]].

> [!success] SSEQ 타입명 정본 (확정)
> `ANIM`/`CAM`/`VFX`/`LGT`/`Sound`/`LayoutAdjust`/`Media` (7종). `LayoutAdjust`가 정답이며 `LayOutAdjust`는 오타입니다.

### 3.8 S8 렌더·합성 인계

완성된 `MSEQ`를 렌더해 렌더 드라이브로 넘기고, 이후는 [[17 Render Guide]]가 관할합니다.

| 구분 | 내용 |
|---|---|
| **입력:어디서** | `MSEQ_{프로젝트코드}_{콘텐츠 식별 구간}_{씬}` (컷 샷 누적 배치 완료) |
| **배치:무엇으로** | MRQ로 렌더(세부는 이 문서 관할 밖 → [[17 Render Guide]]) |
| **산출:어디로** | 렌더링 드라이브 디시플린 폴더(`Lighting/` · `Effect/` · `Compositing/`)의 컷별 `Revision/`·`Publish/` — 컨펌은 `Revision/` 등록, 파이널은 `Publish/`이며 따로 컨펌 · 파이널 디렉토리를 두지 않음 ([[17 Render Guide]] §6) |

> [!note] `v` 선행성 — 빌드→렌더의 연결
> 해당 컷의 DCC 퍼블리시(`…/C####/Publish/v###/`)가 존재해야 렌더링 드라이브 `Lighting/` · `Effect/` · `Compositing/`의 `Revision/v001/`을 시작할 수 있습니다(`Animation/`의 리뷰 렌더는 DCC 퍼블리시 전에 나오므로 제외). VDS가 이를 검증합니다 — ==DCC 빌드/퍼블리시가 렌더의 입력==. 렌더도 테이크 계층 없는 ==단일 버전 모델==입니다. 상세 → [[17 Render Guide]], [[Render Composite and Post|렌더·합성]].

---

## 4. 프레임 타이밍 요약

모든 시네마틱 타임라인은 `1001`에서 시작합니다. 상세 근거·핸들·폴백 값은 [[Frame Timing|프레임 타이밍]]에 위임합니다.

| 타임라인 | 시작 프레임 | 비고 |
|---|---|---|
| 마야 컷 작업 | `1001` | `1001 − 핸들`부터 Export |
| Alembic Frame Start | `1001 − 핸들` | 핸들 프레임 포함 |
| CSEQ (컷 로컬) | `1001` | 카메라 키 시프트 `0` |
| MSEQ (씬 배치) | `1001` | 첫 컷 샷 섹션이 `1001`, 이후 빈틈없이 누적 |

- 컷 길이 = `Round(오디오길이_초 × fps)`.
- **핸들·986** — 핸들은 프로젝트 설정값(⚙️, 기본 `15`). `986`은 고정 상수가 아니라 ==`1001 − 핸들`의 파생값==. 상세 → [[Frame Timing|프레임 타이밍]].
- **무음 폴백 컷 길이** — ==형식별 값==으로 [[Frame Timing|프레임 타이밍]]에 위임합니다.

> [!warning] 예외 — WAV·모캡은 이 규약 대상이 아니다
> ==컷 WAV==는 0초 시작이며 빌드가 길이만 읽습니다. ==`MotionCapture/` 취득 원본==은 타임코드·캡처 원본 레이트로, 규격 변환은 `Animation/` 반입 시점에 이뤄집니다. 검증기가 `1001`·정수 fps를 무조건 강제하면 모캡 퍼블리시가 전량 리젝될 수 있으니 주의.

---

## 5. 스텝별 게이트·완료 체크리스트

| 스텝 | 진입 조건 | 통과(완료) 조건 |
|---|---|---|
| S1 | 컷 WAV·`Publish/v###` 서버 존재 | 컷 목록 확정, 임포트 버전 해석 (`Revision/` 제외) |
| S2 | 형식별 스코프 DB 등록 | 콘텐츠 식별 구간 확정, DCC·UE 디렉토리 생성 (축 대조) |
| S3 | S1·S2 완료 | `MSEQ/CSEQ/SSEQ` 생성, 멱등 가드 통과, 샷 누적 배치 |
| S4 | Sound 소스 유효 | 각 컷 길이 확정, Sound SSEQ 생성 |
| S5 | 카메라 FBX·참조 MOV 존재 | CAM SSEQ, Camera Cut + CineCamera 배치 |
| S6 | 애님 `Publish/` 최신 v | 범위 판정(씬/컷)에 맞는 배치, 확장자 분기 정확 |
| S7 | S4~S6 완료 | VFX·LGT·LayoutAdjust·Media SSEQ, 라이팅 역할 배치 |
| S8 | 해당 컷 DCC `Publish/v###` 존재 | 렌더 드라이브 인계, `v` 선행성 검증 |

**최종 검증(전 스텝 공통)**
- 명명: `PREFIX_{프로젝트코드}_{콘텐츠 식별 구간}_…` 순서·언더바 위치 불변, 하이픈·이중 언더바 금지. 시퀀서·레벨(ML/SL)·DCC 파일 모두 프로젝트코드 선행.
- 풀 인코딩: 프로젝트코드부터 컷까지 전 계층 포함(없는 계층만 생략), 콘텐츠 식별 토큰 누락 없음.
- 프레임: `1001` 시작, ==핸들·`986 = 1001 − 핸들` 관계 정합== (WAV·모캡 예외 확인).
- 경로↔파일명 1:1: 디렉토리는 코드네임·풀네임, 파일명은 코드.
- 정리: `WeaverCinematic/Animation/`에 현재 Publish 알렘빅만 잔존, 이전 버전은 DCC `Revision/`.

> [!question] 미확정 지점 (값 창작 금지 — 확정 예정)
> - **씬 범위 퍼블리시의 빌드 자동 임포트 여부** 미확정. (→ [[Pipeline Overview|파이프라인 개요]] §3.3)
> - **`Sound/`↔`MediaSource/`↔`EditSource/` 경계** 미확정.

---

## 6. 레거시 안티패턴 → 목표

구 규칙 폐지·이관 → [[Legacy Migration]]
