---
tags: [style-guide, cinematic, animation, pipeline]
aliases: ["애니메이션 파이프라인", "Animation Pipeline"]
roles: [animator, lighter, vfx, compositor]
---

# 🎬 애니메이션 (Basic)

> [[Cinematic|← 시네마틱 챕터]]

> [!note] 이 노트는 Basic — 형식 무관 공유 규칙입니다
> 시리즈·캠페인 공통입니다. 파이프라인·명명·프레임·레벨은 형식과 무관하게 한 번만 정의합니다. 경로·명명 패턴 안의 ==콘텐츠 식별 구간==이 형식마다 다른 토큰열로 바뀌며, 그 값은 [[Campaign Cinematic|캠페인 콘텐츠 식별 구간]]·[[Episode Cinematic|에피소드 콘텐츠 식별 구간]]에서 정의합니다.

---

> [!quote] 이 문서의 대상과 내용
> **대상:** 애니메이터, 모캡 테크니컬 아티스트, 그리고 애니메이션 데이터를 수령하는 라이팅·VFX·합성 아티스트
> **내용:** 시네마틱 애니메이션 **데이터**가 취득 → Export/녹화 → Publish → UE Import → 시퀀서(`SSEQ_ANIM`) 연동에 이르는 파이프라인. 취득 방식(키/모캡) 분기.
> **범위:** ==데이터 파이프라인==에 한정합니다. DCC 작업 크래프트 규칙(카메라 세팅·타임라인·Export 옵션)은 [[23 Quickstart Animator]]가, 촬영 현장 운영 규율은 별도 문서(추후)가 다룹니다.

---

> [!info] 관련 문서
> - [[Cinematic Structure]] — 시네마틱 프로젝트 구조, `SSEQ_ANIM`, 에셋 사용 범위
> - [[23 Quickstart Animator]] — 키 애니메이션 DCC 작업 규칙 (Maya 단위·카메라·타임라인·Export)
> - [[StyleGuide/DirectoryRules/DCCSource/05 Animation]] — DCC 애니메이션 디렉토리 구조 (Publish/Revision)
> - [[StyleGuide/FileRules/DCCSource/04 Animation]] — 애니메이션 파일 명명 (`ANI_` 작업, `AS_` FBX, `GEOC_` 알렘빅)
> - [[StyleGuide/DirectoryRules/UnrealEngine/05 Cinematic]] — UE 컷 내부 `Animation/` 구조
> - [[Sequencer Naming and Color]] — `SSEQ_ANIM` 트랙 컬러

---

## 1. 개요 — 애니메이션 취득

애니메이션 취득은 리깅된 캐릭터·프랍에 ==퍼포먼스를 부여==하여, 후속 공정(카메라·라이팅·VFX·렌더)이 사용할 애니메이션 데이터를 생성하는 단계입니다.

전체 시네마틱 파이프라인에서의 위치:

```
에셋 이주 → 레이아웃 → ██ 애니메이션 취득 ██ → 카메라 → 라이팅 → VFX → 합성
```

> [!info] 파이프라인상 위치
> 애니메이션은 에셋이 시네마틱 프로젝트로 이주된 후 시작됩니다. 산출물(알렘빅/FBX)은 DCC 서버 `Animation/{콘텐츠 식별 구간}/{씬}/{컷}/`(컷 범위) 또는 `Animation/{콘텐츠 식별 구간}/{씬}/`(씬 범위)에 퍼블리시되고, UE로 반입되면 각각 `C####/Animation/`·`S##/Animation/`에 귀속되어 후속 공정에 전달됩니다. → [[Cinematic Structure|에셋 사용 범위 규칙]]

---

## 2. 취득 방식 분기 (Key vs Motion Capture)

시네마틱 애니메이션은 두 가지 방식으로 취득합니다. 두 방식은 취득 이후 ==동일한 하류 파이프라인==(Publish → UE Import → 시퀀서)으로 합류합니다.

| 방식 | 개요 | 산출 위치 |
|------|------|-----------|
| **키 애니메이션 (Key)** | DCC(Maya)에서 키프레임으로 퍼포먼스 제작 | `Animation/` — 알렘빅(`.abc`), 카메라 FBX |
| **모션캡쳐 (Mocap)** | 실연 캡처 → 솔빙 → 리타겟 → 클린업 | `MotionCapture/` — ==`MC_` 접두== FBX (§5) |

> [!success] 방식 선택은 규칙이 아니라 기획 결정입니다 (확정)
> 컷·캐릭터별로 키/모캡 중 무엇을 쓸지는 ==기획에 따라 달라집니다==. 스타일가이드가 고정 기준(연출 요구·캐릭터 수·일정 등)을 규정하지 않습니다.
>
> 규정하는 것은 ==선택의 결과가 놓이는 자리==입니다 — 어느 방식을 택하든 산출물의 디렉토리·명명·버전 체계는 확정되어 있으며, 시네마틱에 반입되는 시점부터는 ==두 방식이 구별되지 않습니다==(§5.4).

---

## 3. 공통 데이터 플로우

취득 방식과 무관하게 애니메이션 데이터는 아래 경로를 따릅니다. 각 구간의 세부 규칙은 하위 문서가 관리합니다.

```
[취득] ─ 키: Maya 키프레임 (→ 바로 아래로)
        모캡: MotionCapture/ 디시플린에서 촬영·솔빙·리타겟·클린업 후 Publish (→ §5)
                  └ 퍼브된 모캡을 Animation/ 작업 입력으로 반입
   ↓
[Export·정리] ─ 알렘빅/FBX Export, 납품 네이밍 (→ FileRules/DCCSource/04 Animation)
   ↓
[Publish] ─ 컨펌 통과 시 Animation/{콘텐츠 식별 구간}/{씬}/{컷}/Publish/v003/ 생성 (→ DCCSource/05 Animation)
           씬 범위 데이터는 컷 계층 없이 Animation/{콘텐츠 식별 구간}/{씬}/Publish/v003/
   ↓
[UE Import] ─ VDS가 Publish 알렘빅을 1회 복사 → CineWeaver가 참조 임포트 (Geometry Cache 생성)
   ↓
[시퀀서 연동] ─ 알렘빅 = Geometry Cache 트랙(SSEQ_ANIM) / 카메라 = CineCamera Actor(SSEQ_CAM)
```

---

## 4. 키 애니메이션 (Key)

### 4.1 DCC 작업

Maya 단위 설정, 전방 방향, 카메라 Film Back, 타임라인(시작 1001프레임), 금지 사항(Visibility 키·Blend Shape 혼용), Export 버퍼(±15프레임) 등 DCC 작업 규칙은 [[23 Quickstart Animator]]가 관리합니다.

### 4.2 산출물 · 명명

- 디렉토리 구조 (DCC 서버 `Animation/` 디시플린 하위 — `Publish/v003` · `Revision/v001`): [[StyleGuide/DirectoryRules/DCCSource/05 Animation]]
- 파일 명명 — 작업 파일 `ANI_`(`.ma` 씬 · `.mov` 검수), UE 반입 에셋은 확장자로 갈립니다: `.fbx`(스켈레탈) → `AS_`, `.abc`(지오메트리 캐시) → `GEOC_`. 정본 → [[StyleGuide/FileRules/DCCSource/04 Animation]]

> [!note] 퍼블리시 계층은 적용 범위가 결정한다
> 컷에만 적용되는 데이터는 `Animation/{콘텐츠 식별 구간}/{씬}/{컷}/Publish/v###/`에, ==씬 전체에 적용==되는 데이터는 컷 계층 없이 `Animation/{콘텐츠 식별 구간}/{씬}/Publish/v###/`에 퍼블리시합니다. 경로에 컷 계층이 없으면 ==파일명에도 컷 토큰이 없습니다==(`GEOC_{프로젝트코드}_{콘텐츠 식별 구간}_{씬}_CHR_..._v###.abc`). → [[Pipeline Overview|퍼블리시 계층 = 적용 범위]]

> [!note] 산출물 요약
> 컷당 산출물 = 등장 캐릭터 알렘빅 + 프랍 알렘빅 + 카메라 FBX + Maya 파일 + 검수용 MOV. 상세 수량 공식은 [[23 Quickstart Animator#납품 어셋 수량 검증]] 참조.

### 4.3 UE Import 및 시퀀서 할당

#### Import — VDS 1회 복사 + CineWeaver 참조 임포트

Publish된 알렘빅은 [[19 Glossary|CineWeaver]]가 UE로 반입합니다. 검증 서버([[19 Glossary|VDS]])가 DCC 서버 `Animation/{콘텐츠 식별 구간}/{씬}/{컷}/Publish/v003/`의 알렘빅을 UE 프로젝트 컷 디렉토리(`C####/Animation/`)로 ==1회 복사==하고, CineWeaver가 이를 ==참조 임포트(reference import)==하여 Geometry Cache를 생성합니다.

> [!note] 참조 임포트인 이유
> 알렘빅 원본은 VDS가 복사한 파일 1개로만 존재하고, UE는 이를 참조합니다. 대용량 알렘빅 데이터를 uasset에 중복 복제하지 않아 프로젝트를 가볍게 유지하며, 리테이크로 새 Publish가 나오면 VDS가 파일을 교체하여 참조가 갱신됩니다. → [[#6. 리테이크 · 버전]]

#### 시퀀서 할당

| 산출물 | UE 표현 | 시퀀서 배치 |
|--------|---------|-------------|
| 캐릭터·프랍 알렘빅 | Geometry Cache | `SSEQ_ANIM` — Geometry Cache 트랙 |
| 카메라 FBX | CineCamera Actor | `SSEQ_CAM` — 카메라(CAM) 트랙 |

- 캐릭터·프랍 애니메이션은 ==Geometry Cache 트랙==으로 재생합니다.
- 카메라는 ==CineCamera Actor==를 배치하고 카메라 FBX로 트랜스폼을 조정하여 배치합니다.
- ==`SSEQ_ANIM`에는 애니메이션만== 담고, ==카메라는 `SSEQ_CAM`으로 분리== 배치합니다.
- 캐릭터·프랍은 ==확장자로 표현이 갈립니다== — `.abc`는 Geometry Cache(`GEOC_`), `.fbx`는 Skeletal Animation Sequence(`AS_`)로 반입되며 파일 하나당 한 트랙입니다(알렘빅 사용 여부는 빌드 파라미터). 확장자↔트랙 매핑 정본 → [[Pipeline Overview|파이프라인 개요]] 소스→트랙 매핑.

> [!info] 시퀀서 구조·명명
> `SSEQ_ANIM`, `SSEQ_CAM`의 위치와 명명 규칙은 [[Sequencer Naming and Color]], 트랙 컬러는 [[Sequencer Naming and Color]]를 참조하세요.

---

## 5. 모션캡쳐 (Motion Capture)

> [!success] 디렉토리·파일 구조는 확정
> 모캡 데이터의 ==디렉토리 구조와 파일 명명은 확정==되었습니다. `MotionCapture/`는 `Animation/`과 나란한 ==독립 디시플린 루트==이며, 퍼블리시 계층은 애니메이션과 동일한 ==적용 범위 규칙==을 따릅니다 — 씬 범위 `MotionCapture/{콘텐츠 식별 구간}/{씬}/Publish/v###/`, 컷 범위 `MotionCapture/{콘텐츠 식별 구간}/{씬}/{컷}/Publish/v###/`. 파일 접두는 ==`MC_`==입니다.
> - 디렉토리 정본 → [[StyleGuide/DirectoryRules/DCCSource/06 MotionCapture]]
> - 파일 명명 정본 → [[StyleGuide/FileRules/DCCSource/05 MotionCapture]]
> - 적용 범위 원칙 → [[Pipeline Overview|퍼블리시 계층 = 적용 범위]]

> [!note] UE에는 `MotionCapture/`가 생기지 않는다
> 모캡은 ==DCC 전용 디시플린==입니다. 모캡 데이터가 시네마틱에 쓰이면 DCC에서 정리를 거쳐 ==애니메이션 산출물로 반입==되며, UE 프로젝트에는 `Animation/`만 존재합니다. 따라서 §3의 하류 파이프라인(UE Import → 시퀀서)은 키 애니메이션과 ==완전히 동일==합니다.

### 5.1 모션캡쳐는 자체 완결 디시플린이다

> [!quote] 핵심 명제
> ==시네마틱이 받는 것은 언제나 애니메이션이다.== `MotionCapture/`는 취득 원본을 보관하는 디시플린이며, 시네마틱 산출물은 `Animation/`에서 만들어집니다.

`MotionCapture/`가 담당하는 것은 ==촬영과 취득 원본의 확정==까지입니다. `Publish/v###/`에 올라가는 것은 ==OK 테이크의 로우 파일==(또는 로우 클린업본)이며, 리타겟·규격 정규화는 아직 일어나지 않은 상태입니다.

```
MotionCapture/          촬영 → 솔빙 → 로우 클린업 → Publish/v###/
        │                                            └ 내용물 = OK 테이크의 로우 파일
        ↓  퍼브된 로우를 Maya 또는 UE로 임포트 (여기서 리타겟·규격 정규화)
Animation/              리타겟 → 애니메이션 클린업 → Publish/v###/
        ↓
UE 시네마틱 빌드          ← UE가 보는 것은 언제나 애니메이션
```

> [!warning] 두 종류의 클린업을 구분합니다
> - ==로우 클린업== — `MotionCapture/` 안에서 취득 데이터를 정리하는 작업. 그 결과가 `MotionCapture/Publish/`에 올라갑니다.
> - ==애니메이션 클린업== — 컷 타이밍이 확정된 뒤 ==마야로 내보내== 수행하는 작업 ([[Motion Capture Pipeline]] §5.2 ⑥). `Animation/` 대역의 일이며 T-pose 구간 정리도 여기서 이뤄집니다.
>
> 두 클린업을 같은 것으로 읽으면 산출물을 어느 디시플린에 올릴지 갈립니다.

> [!note] 두 디시플린의 `Publish`는 성격이 다릅니다
> `MotionCapture/Publish/`는 ==취득 결과의 확정==(어느 테이크를 쓸 것인가)이고, `Animation/Publish/`는 ==시네마틱 산출물의 확정==(빌드에 들어갈 것인가)입니다. 전자는 후자의 ==입력==이며, 둘은 각자의 버전 축을 독립적으로 갖습니다.

### 5.2 리타겟 도구는 디시플린 내부 사정이다

원본 로우 데이터의 리타겟은 ==Maya 또는 언리얼 엔진 중 하나==에서 수행합니다. 언리얼에서 수행할 때는 `RTG_`(IK Retargeter)·`IK_`(IK Rig)·`MNSK_`(Manus Skeleton) 등의 리타겟 리그를 사용합니다.

> [!warning] 리타겟 리그는 모캡 데이터가 아니라 에셋입니다
> `RTG_`·`IK_`·`SKEL_`·`MNSK_`는 ==리타겟 설정 리그==이며 `Asset/Character/.../Rig/` 소속입니다([[09 Asset Naming]]). 언리얼에서 리타겟한다고 해서 `MotionCapture/` 디렉토리가 UE에 생기는 것은 ==아닙니다==.
>
> 어느 도구를 쓰든 ==디렉토리·명명·버전 체계는 바뀌지 않습니다==. 도구 선택은 파이프라인 분기가 아니라 디시플린 내부의 작업 방식입니다.

### 5.3 타겟 캐릭터는 촬영 시점에 확정된다

> [!quote] 원칙
> ==모캡 데이터는 촬영 단계에서 이미 캐릭터 라벨링이 끝나 있다.==

따라서 파일명의 `CHR_{캐릭터명}` 토큰은 ==리타겟 수행 여부와 무관하게== 성립합니다. 아직 리타겟되지 않은 로우 데이터라도 "이 데이터가 누구의 것인가"는 촬영 시점에 정해져 있기 때문입니다.

```
MC_{콘텐츠 식별 구간}_{씬}_WEVR_CHR_Daehyeon_v###.fbx
                              └──────────────┘
                    리타겟 전후 무관 — 촬영 시 확정된 타겟
```

이 원칙이 없으면 리타겟 전 데이터에는 액터·스켈레톤 식별자를, 이후 데이터에는 캐릭터명을 써야 해서 ==같은 데이터의 파일명이 공정 중간에 바뀌게== 됩니다. 라벨링 선행이 이를 차단합니다. → [[StyleGuide/FileRules/DCCSource/05 MotionCapture]]

### 5.4 하류는 키 애니메이션과 동일하다

`Animation/`으로 반입된 이후의 경로 — Export·정리 → `Animation/Publish/` → VDS 검증 → UE Import → 시퀀서 연동 — 는 ==키 애니메이션과 완전히 동일==합니다(§3·§4.3). 시네마틱 빌드는 데이터가 키에서 왔는지 모캡에서 왔는지 ==구별하지 않습니다==.

따라서 [[Pipeline Overview]]의 빌드 입력은 `Animation/`·`Sound/` 두 갈래 그대로이며, 모캡 도입으로 빌드 흐름이 바뀌지 않습니다.

---

> [!info] 촬영·저장·전환 상세는 모션 캡처 파이프라인
> 레코딩 데이터의 배치(경로·파일명), 재촬영 관리, 타임코드·동기, 시네마틱 전환 규격은 [[Motion Capture Pipeline]]이 정본입니다. 미결 항목(장비 레코딩 산출물 처리·복수 파일 구분·현장 운영)도 그쪽에서 관리합니다.

---

## 6. 리테이크 · 버전

애니메이션 버전은 파일명이 아닌 ==서버 디렉토리 구조==가 관리합니다.

- 제출 이력: `Animation/{콘텐츠 식별 구간}/{씬}/{컷}/Revision/v001/`
- 승인 버전: `Animation/{콘텐츠 식별 구간}/{씬}/{컷}/Publish/v003/`

씬 범위 데이터는 컷 계층 없이 `Animation/{콘텐츠 식별 구간}/{씬}/Revision|Publish/v###/`를 사용합니다 (§4.2).

> [!note] UE 프로젝트 보관 범위
> UE 프로젝트의 `C####/Animation/`에는 ==현재 Publish 버전의 알렘빅만== 보관합니다. 알렘빅은 에피소드당 30GB 이상 발생하므로 이전 버전은 서버 `Revision/`이 관리하고 UE에는 두지 않습니다. → [[StyleGuide/DirectoryRules/UnrealEngine/05 Cinematic#4. 컷 디렉토리 공통 구조]]
