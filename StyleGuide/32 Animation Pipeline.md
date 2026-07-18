---
tags: [style-guide, cinematic, animation, pipeline]
aliases: ["애니메이션 파이프라인", "Animation Pipeline"]
roles: [animator, lighter, vfx, compositor]
---

# 🎬 애니메이션 파이프라인

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 애니메이터, 모캡 테크니컬 아티스트, 그리고 애니메이션 데이터를 수령하는 라이팅·VFX·합성 아티스트
> **내용:** 시네마틱 애니메이션 **데이터**가 취득 → Export/녹화 → Publish → UE Import → 시퀀서(`SSEQ_ANIM`) 연동에 이르는 파이프라인. 취득 방식(키/모캡) 분기.
> **범위:** ==데이터 파이프라인==에 한정합니다. DCC 작업 크래프트 규칙(카메라 세팅·타임라인·Export 옵션)은 [[23 Quickstart Animator]]가, 촬영 현장 운영 규율은 별도 문서(추후)가 다룹니다.

---

> [!info] 관련 문서
> - [[15 Cinematic]] — 시네마틱 프로젝트 구조, `SSEQ_ANIM`, 에셋 사용 범위
> - [[23 Quickstart Animator]] — 키 애니메이션 DCC 작업 규칙 (Maya 단위·카메라·타임라인·Export)
> - [[StyleGuide/DirectoryRules/DCCSource/05 Animation]] — DCC 애니메이션 디렉토리 구조 (Publish/Revision)
> - [[StyleGuide/FileRules/DCCSource/04 Animation]] — 애니메이션 파일 명명 (`ANI_`, `AS_`)
> - [[StyleGuide/DirectoryRules/UnrealEngine/05 Cinematic]] — UE 컷 내부 `Animation/` 구조
> - [[16 Sequencer Color]] — `SSEQ_ANIM` 트랙 컬러

---

## 1. 개요 — 애니메이션 취득

애니메이션 취득은 리깅된 캐릭터·프랍에 ==퍼포먼스를 부여==하여, 후속 공정(카메라·VFX·라이팅·렌더)이 사용할 애니메이션 데이터를 생성하는 단계입니다.

전체 시네마틱 파이프라인에서의 위치:

```
에셋 이주 → 레이아웃 → ██ 애니메이션 취득 ██ → 카메라 → VFX → 라이팅 → 렌더 → 합성
```

> [!info] 파이프라인상 위치
> 애니메이션은 에셋이 시네마틱 프로젝트로 이주된 후 시작됩니다. 산출물(알렘빅/FBX)은 컷 디렉토리(`C####/Animation/`)에 귀속되어 후속 공정에 전달됩니다. → [[15 Cinematic#4. 에셋 사용 범위 규칙]]

---

## 2. 취득 방식 분기 (Key vs Motion Capture)

시네마틱 애니메이션은 두 가지 방식으로 취득합니다. 두 방식은 취득 이후 ==동일한 하류 파이프라인==(Publish → UE Import → 시퀀서)으로 합류합니다.

| 방식 | 개요 | 주 산출물 |
|------|------|-----------|
| **키 애니메이션 (Key)** | DCC(Maya)에서 키프레임으로 퍼포먼스 제작 | 알렘빅(`.abc`), 카메라 FBX |
| **모션캡처 (Mocap)** | 실연 캡처 → 리타겟 → 엔진 녹화 | (확정 예정) |

> [!question] 확정 예정 — 방식 선택 기준
> 컷·캐릭터별로 키/모캡 중 무엇을 쓸지 결정하는 기준(연출 요구, 캐릭터 수, 일정 등)은 Q&A로 확정합니다.

---

## 3. 공통 데이터 플로우

취득 방식과 무관하게 애니메이션 데이터는 아래 경로를 따릅니다. 각 구간의 세부 규칙은 하위 문서가 관리합니다.

```
[취득] ─ 키: Maya 키프레임 / 모캡: 실연 캡처·리타겟·녹화
   ↓
[Export·정리] ─ 알렘빅/FBX Export, 납품 네이밍 (→ FileRules/DCCSource/04 Animation)
   ↓
[Publish] ─ 컨펌 통과 시 Animation/Publish/v003/ 생성 (→ DCCSource/05 Animation)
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

- 디렉토리 구조 (WeaverCinematic, `Publish/v003` · `Revision/v001`): [[StyleGuide/DirectoryRules/DCCSource/05 Animation]]
- 파일 명명 (`ANI_` 작업파일, `AS_` 알렘빅·카메라): [[StyleGuide/FileRules/DCCSource/04 Animation]]

> [!note] 산출물 요약
> 컷당 산출물 = 등장 캐릭터 알렘빅 + 프랍 알렘빅 + 카메라 FBX + Maya 파일 + 검수용 MOV. 상세 수량 공식은 [[23 Quickstart Animator#납품 어셋 수량 검증]] 참조.

### 4.3 UE Import 및 시퀀서 할당

#### Import — VDS 1회 복사 + CineWeaver 참조 임포트

Publish된 알렘빅은 [[19 Glossary|CineWeaver]]가 UE로 반입합니다. 검증 서버([[19 Glossary|VDS]])가 `Animation/Publish/v003/`의 알렘빅을 UE 프로젝트 컷 디렉토리(`C####/Animation/`)로 ==1회 복사==하고, CineWeaver가 이를 ==참조 임포트(reference import)==하여 Geometry Cache를 생성합니다.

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

> [!info] 시퀀서 구조·명명
> `SSEQ_ANIM`, `SSEQ_CAM`의 위치와 명명 규칙은 [[15 Cinematic#6. 언리얼 시퀀서 명명법]], 트랙 컬러는 [[16 Sequencer Color]]를 참조하세요.

---

## 5. 모션캡처 (Motion Capture)

> [!info] 추후 작성 예정
> 모션캡처 취득(캡처·리타겟·엔진 녹화)의 데이터 파이프라인은 키 애니메이션 확정 후 작성합니다.

---

## 6. 리테이크 · 버전

애니메이션 버전은 파일명이 아닌 ==서버 디렉토리 구조==가 관리합니다.

- 제출 이력: `Animation/Revision/v001/`
- 승인 버전: `Animation/Publish/v003/`

> [!note] UE 프로젝트 보관 범위
> UE 프로젝트의 `C####/Animation/`에는 ==현재 Publish 버전의 알렘빅만== 보관합니다. 알렘빅은 에피소드당 30GB 이상 발생하므로 이전 버전은 서버 `Revision/`이 관리하고 UE에는 두지 않습니다. → [[StyleGuide/DirectoryRules/UnrealEngine/05 Cinematic#4. 컷 디렉토리 공통 구조]]
