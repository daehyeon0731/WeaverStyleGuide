---
tags: [style-guide, cinematic, pipeline, unreal]
aliases: ["VFX 파이프라인", "이펙트 파이프라인"]
roles: [vfx]
---

# 💥 VFX 파이프라인

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** VFX 아티스트
> **내용:** 시네마틱 VFX 데이터 흐름의 ==구조 골격==. 전체 파이프라인 도식은 [[30 Cinematic Pipeline]] 참조.

---

> [!info] 관련 문서 (심층 학습)
> - [[30 Cinematic Pipeline]] — 전체 도식
> - [[24 Quickstart VFX]] — VFX 실무: 소속 분류, 폴더 구조, 워크플로우
> - [[13 Asset Library Management]] — BackgroundVFX 라이브러리
> - [[16 Sequencer Color]] — VFX SSEQ 컬러

---

## 1. 파이프라인에서의 위치

```
… 애니메이팅(32) → 카메라(33) → ██ VFX ██ → 라이팅(35) → 렌더/합성(36) …
```

VFX는 애니메이션·카메라가 확정된 컷 위에서 작업합니다. 소속 분류(에셋 소속 VFX vs 컷 전용 VFX)와 폴더 구조는 [[24 Quickstart VFX]]를 따릅니다.

---

## 2. VFX SSEQ·트랙 구성

> [!info] 추후 작성
> `SSEQ_..._VFX`의 트랙 구성·운용 규칙은 추후 작성합니다. (구버전 도구는 폴더명 `FX`·Slomo 섹션을 생성했으나 ==정본 표기는 `VFX`==이며, 트랙 구성은 재설계 대상입니다.)

---

## 3. 워크플로우·컨펌

> [!info] 추후 작성
> 컷 VFX 제작 → 검수 → 컨펌 흐름은 [[51 Decision Pipeline]]과 연계해 추후 작성합니다. 실무 절차는 우선 [[24 Quickstart VFX]]를 참조합니다.
