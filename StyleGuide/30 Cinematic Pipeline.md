---
tags: [style-guide, cinematic, pipeline, unreal]
aliases: ["시네마틱 파이프라인", "시네마틱 파이프라인 도식", "시네마틱 빌드"]
roles: [animator, vfx, lighter, compositor]
---

# 🗺️ 시네마틱 파이프라인 (개요·도식)

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 시네마틱 제작 전 직무 (애니메이터·VFX·라이터·컴포지터·파이프라인 TD)
> **내용:** DCC 산출물이 언리얼 시퀀서 계층으로 조립되기까지의 ==전체 데이터 흐름 도식==. CineWeaver 자동 빌드 도구의 실제 동작을 기준으로 작성.

---

> [!info] 관련 문서 (심층 학습)
> - [[15 Cinematic]] — 시네마틱 프로젝트 구조, 시퀀서 명명(MSEQ/CSEQ/SSEQ), 레벨
> - [[16 Sequencer Color]] — 시퀀서 트랙·폴더 컬러 규칙
> - [[17 Render Guide]] — 렌더 드라이브, v/t 버전 체계 (빌드 이후 단계)
> - [[32 Animation Pipeline]] — 애니메이션 취득·Export 상세 (키 기반)
> - [[14 Media Rules]] — 미디어 에셋 4종 세트 (MS/MP/MT/MPL)

> [!note] 30번대 문서 대역
> 시네마틱 프로덕션 파이프라인 전용 대역입니다. ==30 개요(본 문서)== · [[31 Layout Pipeline|31 레이아웃]] · [[32 Animation Pipeline|32 애니메이션]] · [[33 Camera Pipeline|33 카메라]] · [[34 VFX Pipeline|34 VFX]] · [[35 Lighting Pipeline|35 라이팅]] · [[36 Render Composite Pipeline|36 렌더/합성]] · [[37 Sound Color Pipeline|37 사운드/컬러]]. (34~37은 구조 골격 — 상세는 추후 작성)

---

## 1. 전체 파이프라인 (End-to-End)

```
[DCC 산출물]              [작업자 서버]                [언리얼]                    [렌더 드라이브]
Maya/Houdini/DAW    →    컷 소스 폴더          →    CineWeaver 자동 빌드    →    렌더 → 합성
 애니 FBX/ABC             {EP}/{S}/{C}/{R##}/        MSEQ/CSEQ/SSEQ 계층          (→ 17 Render Guide)
 카메라 FBX·참조 MOV      사운드 {EP}/ (평면)         시퀀서 트랙 자동 구성
 컷 사운드 WAV
```

핵심 설계 사상 두 가지:

> [!quote] 오디오 = 타이밍 마스터
> 컷의 존재 여부와 길이는 모두 ==사운드 파일이 결정==합니다. 씬의 컷 목록은 사운드 WAV로 역산하고, 컷 길이는 오디오 길이로 산정합니다. (§3, §4)

> [!quote] 빌드는 자동, 소스는 검증 완료 전제
> 시퀀서 계층·트랙·임포트는 사람이 만들지 않고 ==도구(CineWeaver)가 일괄 생성==합니다. 도구는 "VDS에서 검증을 마친 파일"을 전제로 동작합니다.

---

## 2. 서버 소스 구조 (빌드 입력)

빌드가 읽는 서버측 입력은 두 갈래입니다.

```
<프로젝트 루트>/
├── {EP}/                                    ← 사운드: 에피소드 평면 배치
│   ├── EP07_S08_C0010.wav                       (컷 존재의 SSOT)
│   ├── EP07_S08_C0020.wav
│   └── ...
│
└── {EP}/{S}/{C}/                            ← 컷 소스: 컷 폴더 하위 Publish/Revision
    ├── Publish/
    │   └── v###/                                ← ==임포트 대상: 최신 v== (파이널라이즈 승격본)
    │       ├── {EP}_{S}_{C}_{PROJ}_CAM_v###.fbx  카메라 ─┐
    │       ├── {EP}_{S}_{C}_v###.mov             참조 MOV │ 카메라·캐릭터·프랍이
    │       ├── C####_{캐릭터명}_v###.fbx          캐릭터   │ ==한 폴더에 공존==
    │       ├── C####_{캐릭터명}_v###.abc          알렘빅   │ (동명 fbx+abc = 페어)
    │       └── C####_{프랍명}_##_v###.fbx|.abc   프랍    ─┘ (`_##` = 배리에이션)
    └── Revision/
        └── v###/                                ← 제출 이력 전체 (임포트 제외)
```

### 임포트 대상 선택

| 디렉토리 | 의미 | 임포트 |
|----------|------|--------|
| `Publish/v###/` | 파이널라이즈 승인본만 승격 | ✅ ==최신 v== (번호 최대) |
| `Revision/v###/` | 모든 제출 이력 | ❌ 제외 |

선택 규칙: ==`Publish/` 하위 최신 `v###`== 하나. 버전 체계 상세 → [[StyleGuide/DirectoryRules/DCCSource/01 Common Rules|DCCSource Common Rules]].

> [!note] 파일명 버전 스탬프 (`_v###`)
> 퍼블리시 파일명 ==말미==에 폴더와 동일한 버전 토큰을 붙입니다. ==VDS가 퍼브 시점에 자동 스탬프==하며 폴더↔파일명 일치를 검증합니다. `_Fin`/`_Pin` 상태 접미사는 없으며 ==최신 Publish가 곧 파이널==입니다 — 이전 버전이 더 나으면 새 번호로 재퍼브합니다. 렌더 드라이브 출력물은 예외(파일명 무버전 — 이미지 시퀀스 프레임 번호와 충돌, [[17 Render Guide]]).
> 구버전 CineWeaver의 `R##`(`_Fin`/`_Pin`) 폴더 + `_R##` 토큰은 도구 갱신 대상입니다 (§7).

---

## 3. 빌드 파이프라인 (CineWeaver 실행 흐름)

씬 1회 실행 → 내부에서 컷 루프가 돕니다.

```
[씬 빌드 시작]
│
├── 파라미터 초기화 (EP·S·경로·프레임레이트·Alembic 사용 여부)
├── 멱등 가드 — MSEQ 이미 존재 시 경고 후 중단
├── MSEQ 생성 + Display Rate 설정
│
├── 사운드 폴더 스캔 → 컷 목록 확보          ★ 컷 존재의 SSOT
│
├──▶ [컷 루프] ───────────────────────────────────────────┐
│    ├── 컷 WAV 경로 해석                                  │
│    ├── 임포트 버전 해석 (Publish/ 최신 v###)             │
│    ├── 소스 파일 분류 (카메라/캐릭터/프랍, FBX/ABC)      │
│    ├── CSEQ 생성 (+ Camera Cut Track 기본 부착)          │
│    │                                                     │
│    ├── ① Sound SSEQ   ★ WAV 임포트 → 컷 길이 확정        │
│    │       컷 길이 = Round(오디오길이_초 × 프레임레이트)  │
│    ├── ② CAM SSEQ     카메라 FBX → CineCamera + MOV 오버레이
│    ├── ③ ANIM SSEQ    ABC→지오캐시 / FBX→스켈레탈        │
│    ├── ④ VFX SSEQ     ⑤ LGT SSEQ                        │
│    ├── ⑥ LayoutAdjust SSEQ  ⑦ Media SSEQ                │
│    │                                                     │
│    ├── 컷 상태 리셋 (다음 컷 대비 clean slate)           │
│    └── CSEQ → MSEQ 샷 트랙 배치 (누적 프레임, 빈틈 없이) │
│    ◀────────────────────────────────────────────────────┘
│
└── 씬 레벨 폴더 7종 + 씬 SSEQ 생성 → 완료
```

> [!note] SSEQ 빌드 순서가 Sound부터인 이유
> ==컷 길이를 먼저 확정==해야 나머지 SSEQ가 그 길이에 맞춰 생성될 수 있기 때문입니다. 오디오=타이밍 마스터 원칙의 구현입니다.

> [!note] 컷 배치 규칙
> 각 컷은 시작 프레임 0부터 시작하며, MSEQ에는 이전 컷의 끝 프레임에 이어 ==순차(빈틈없이) 배치==됩니다. MSEQ 재생 범위는 마지막 컷 끝까지 자동 연장됩니다.

---

## 4. 시퀀서 계층 (빌드 출력)

```
/{시네마틱 루트}/{EP}/{S}/
│
├── MSEQ_{PROJ}_{EP}_{S}                     ← 씬 마스터 (컷 순차 배치)
│   │
│   ├── [샷 트랙] ── CSEQ_{PROJ}_{EP}_{S}_C0010 ── C0020 ── C0030 ─ ...
│   │
│   └── [씬 레벨 폴더 7종]  ANIM · CAM · VFX · LGT · Sound · LayoutAdjust · Media
│        └── SSEQ_{PROJ}_{EP}_{S}_{TYPE}     ← 씬 단위 SSEQ (0 ~ 씬 끝)
│
└── Subsequence/                             ← 컷 단위 서브시퀀스 저장 폴더
    └── CSEQ_{PROJ}_{EP}_{S}_{C}
        ├── SSEQ_{...}_{C}_Sound             ★ 컷 길이 확정 (①)
        ├── SSEQ_{...}_{C}_CAM               Camera Cut + CineCamera + MOV 오버레이
        ├── SSEQ_{...}_{C}_ANIM              지오캐시/스켈레탈 애님 트랙
        ├── SSEQ_{...}_{C}_VFX
        ├── SSEQ_{...}_{C}_LGT
        ├── SSEQ_{...}_{C}_LayoutAdjust
        └── SSEQ_{...}_{C}_Media
```

- 명명 규칙 상세 → [[15 Cinematic#6. 언리얼 시퀀서 명명법]]
- 폴더·트랙 컬러 → [[16 Sequencer Color]] (컷 SSEQ 폴더는 트랙색, ==밝은 폴더색은 씬 레벨 폴더에만== 적용)
- 모든 시퀀스는 Level Sequence 에셋이며 생성 즉시 Display Rate가 강제됩니다.

---

## 5. 소스 → 트랙 임포트 매핑

| 소스 | 판별 | 임포트 | 시퀀서 트랙 | 에셋 접두 |
|------|------|--------|-------------|-----------|
| 컷 WAV | `{EP}_{S}_{C}.wav` | Sound Wave | Audio Track (Sound SSEQ) | — |
| 카메라 FBX | `*_CAM_v###.fbx` | Level Sequence FBX → 키 추출 | Camera Cut + CineCamera (CAM SSEQ) | — |
| 참조 MOV | `{EP}_{S}_{C}_v###.mov` | FileMediaSource 체인 | 미디어 트랙 "MOV Overlay" (CAM SSEQ) | `MS_`/`MP_`/`MT_` |
| 캐릭터 ABC | 동명 FBX 페어 or 단독 | Geometry Cache | Geometry Cache Track (ANIM SSEQ) | `GMOC_` |
| 프랍 ABC | `_##` 배리에이션 허용 | Geometry Cache | Geometry Cache Track (ANIM SSEQ) | `GEOC_` |
| 캐릭터/프랍 FBX | `C####_{이름}_v###.fbx` | 애님만 임포트 (메시·머티리얼 제외) | Skeletal Animation Track (ANIM SSEQ) | `AS_` |

> [!note] 확장자 분기 원칙
> 같은 대상이라도 ==`.abc`는 지오메트리 캐시, `.fbx`는 스켈레탈 애니메이션==으로 임포트합니다. 파일 하나당 한 트랙 — 동시 이중 트랙은 만들지 않습니다.

> [!note] 카메라 처리 요약
> 카메라 키는 임포트 후 ==핸들만큼 앞으로 시프트==되어 CineCamera 바인딩에 기록되고, FocalLength 키는 삭제합니다(마야 렌즈 키 이전 불안정 — UE ==오토 포커스==가 재기록). 임시 임포트 액터·바인딩은 정리됩니다. 상세 → [[33 Camera Pipeline]].

---

## 6. 프레임 타이밍 규약

```
DCC(Maya) 타임라인          시퀀서 (컷 로컬)
  96 ── 101 ─────── End       -5 ──── 0 ─────── End
  │      │           │         │      │           │
  핸들   본편 시작    본편 끝    핸들   컷 시작     컷 끝 = Round(오디오초 × fps)
  (5f)                         (섹션 시작 -5)
```

| 항목 | 값 | 근거 |
|------|-----|------|
| 컷 시작 프레임 | `0` | 모든 컷 공통 |
| 컷 길이 | `Round(오디오길이_초 × fps)` | 오디오 = 타이밍 마스터 |
| 시퀀서 섹션 핸들 | `-5` 프레임 | 컷 앞 여유 구간 |
| Alembic Frame Start | `96` (= Maya 101 − 5) | DCC 핸들 구간 포함 임포트 |
| 프레임레이트 | 정수 fps (프로젝트 설정) | 생성 시 Display Rate 강제 |

> [!warning] Export 버퍼와의 구분
> DCC ==Export 버퍼는 ±15프레임==([[32 Animation Pipeline]])이고, 위 ==시퀀서측 핸들은 −5==입니다. 두 값의 정합(시퀀서 핸들 상향 여부)은 검토 중입니다.

---

## 7. 구버전 구현과 정본의 차이

본 도식은 정본 표기를 따르며, 분석 원본(구버전 CineWeaver 인스턴스)은 아래가 다릅니다.

| 항목 | 정본 (StyleGuide) | CineWeaver 구버전 |
|------|-------------------|--------------------------|
| SSEQ 타입명 | `ANIM` / `VFX` / `LGT` | `Anim` / `FX` / `Light` |
| 시퀀스 명명 | `MSEQ_{PROJ}_{EP}_{S}` (프로젝트 코드 포함) | `MSEQ_{EP}_{S}` |
| 시네마틱 루트 | `WeaverCinematic/` | `/Game/{프로젝트명}_Cinematic/` |
| 버전 체계 | `Publish`·`Revision` + `v###` | `R##`(`_Fin`/`_Pin`) 폴더 |
| 소스 파일명 버전 | 말미 `_v###` 스탬프 (VDS 자동) | 말미 `_R##` 리테이크 토큰 |

> [!note] 도구 정합 방향
> 차이는 모두 ==도구를 정본에 맞추는 방향==으로 수렴합니다(CineWeaver 범용화). 진행 상태는 개발 트랙에서 관리합니다.
