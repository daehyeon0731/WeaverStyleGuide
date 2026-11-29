---
tags: [style-guide, cinematic, pipeline, unreal]
aliases: ["VFX Pipeline", "VFX 파이프라인", "이펙트 파이프라인"]
roles: [vfx]
---

# 💥 VFX (Basic)

> [[Cinematic|← 시네마틱 챕터]]

> [!note] 이 노트는 Basic — 형식 무관 공유 규칙입니다
> 시리즈·캠페인 공통입니다. VFX 데이터 흐름·소속 분류·SSEQ 표기는 형식과 무관하며, 명명 패턴 안의 ==콘텐츠 식별 구간== 값이 필요할 때만 [[Campaign Cinematic|캠페인 콘텐츠 식별 구간]]·[[Episode Cinematic|에피소드 콘텐츠 식별 구간]]을 참조합니다.

> [!quote] 이 문서의 대상과 내용
> **대상:** VFX 아티스트
> **내용:** 시네마틱 VFX 데이터 흐름의 ==구조 골격==. 전체 파이프라인 도식은 [[Pipeline Overview|파이프라인 개요]] 참조.

---

> [!info] 관련 문서 (심층 학습)
> - [[Pipeline Overview|파이프라인 개요]] — 전체 도식
> - [[24 Quickstart VFX]] — VFX 실무: 소속 분류, 폴더 구조, 워크플로우
> - [[13 Asset Library Management]] — BackgroundVFX 라이브러리
> - [[Sequencer Naming and Color]] — VFX SSEQ 컬러

---

## 1. 파이프라인에서의 위치

```
… 애니메이팅 → 카메라 → 라이팅 → ██ VFX ██ → 합성 …
```

VFX는 애니메이션·카메라·라이팅이 확정된 컷 위에서 작업합니다. 소속 분류(에셋 소속 VFX vs 컷 전용 VFX)와 폴더 구조는 [[24 Quickstart VFX]]를 따릅니다. 인접 단계는 [[Camera Pipeline|카메라]]·[[Lighting Pipeline|라이팅]]·[[Render Composite and Post|렌더/합성]]을 참조합니다.

---

## 2. VFX SSEQ·트랙 구성

> [!question] 추후 작성
> `SSEQ_..._VFX`의 트랙 구성·운용 규칙은 추후 작성합니다. (구버전 도구는 폴더명 `FX`·Slomo 섹션을 생성했으나 ==정본 표기는 `VFX`==이며, 트랙 구성은 재설계 대상입니다.)

---

## 3. 워크플로우·컨펌

> [!question] 추후 작성
> 컷 VFX 제작 → 검수 → 컨펌 흐름은 [[51 Decision Pipeline]]과 연계해 추후 작성합니다. 실무 절차는 우선 [[24 Quickstart VFX]]를 참조합니다.

---

## 4. Simulation

> [!question] 추후 작성 예정
> 클로스(의상)·헤어·리지드/파괴·플루이드 등 ==2차 시뮬레이션==은 VFX 규율에 포함되며, 이 절에서 추후 작성합니다.
>
> 방향만 적어 두면: 시뮬 산출은 캐시된 지오메트리 = 알렘빅(`.abc`) → `GEOC_`로, 애니메이션 알렘빅과 ==동일한 Geometry Cache 임포트 경로==를 따릅니다. 실행 위치(마야 nCloth/nHair 등 DCC vs UE Chaos)와 구분 토큰은 ==미결==입니다. 캐릭터 연기에 종속되는 의상 흔들림 등은 애니메이션 파트와의 경계가 회색지대입니다.
