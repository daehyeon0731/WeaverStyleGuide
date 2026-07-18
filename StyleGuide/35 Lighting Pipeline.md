---
tags: [style-guide, cinematic, pipeline, unreal]
aliases: ["라이팅 파이프라인"]
roles: [lighter]
---

# 💡 라이팅 파이프라인

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 라이팅 아티스트
> **내용:** 시네마틱 라이팅 데이터 흐름의 ==구조 골격==. 전체 파이프라인 도식은 [[30 Cinematic Pipeline]] 참조.

---

> [!info] 관련 문서 (심층 학습)
> - [[30 Cinematic Pipeline]] — 전체 도식
> - [[25 Quickstart Lighter]] — 라이팅 실무: 레벨 구성, 렌더 준비
> - [[15 Cinematic]] — 레벨 구조 (ML/SL)
> - [[16 Sequencer Color]] — LGT SSEQ 컬러
> - [[36 Render Composite Pipeline]] — 다음 스테이지 (렌더)

---

## 1. 파이프라인에서의 위치

```
… VFX(34) → ██ 라이팅 ██ → 렌더/합성(36) …
```

라이팅은 애니메이션·VFX가 완료된 씬에서 진행하고, 결과는 렌더 드라이브로 출력합니다.

---

## 2. 라이팅 배치 — 혼합 방식 (확정)

배치 위치는 라이트의 ==역할==이 결정합니다.

| 대상 | 위치 | 방식 |
|------|------|------|
| 기본 배경 라이트 (씬의 베이스) | `SL_{EP}_{S}_{BG}_{Variation}_LGT` 서브레벨 | 레벨에 직접 배치 |
| 시네마틱 연출 라이트 (캐릭터 키/림/필 등) | `SSEQ_..._LGT` | ==Spawnable==로 시퀀서에 배치 |
| 레벨에 이미 있는 라이트·환경 요소의 컷별 조절 | `SSEQ_..._LGT` | ==Possessable== 트랙으로 제어 |

> [!quote] 원칙
> ==서브레벨은 씬의 기본값, 시퀀서는 연출과 컷별 변화==를 담당합니다. 메인 레벨(`ML_`)에는 라이팅을 직접 배치하지 않습니다.

- 서브레벨 명명·운용 실무 → [[25 Quickstart Lighter]]

---

## 3. LGT SSEQ 구성

| 트랙 | 용도 |
|------|------|
| Spawnable 라이트 트랙 | 연출 라이트를 시퀀스가 소유·스폰 (레벨 비종속) |
| Possessable 트랙 | 서브레벨의 기존 라이트·환경 요소를 컷 구간에서 조절 |

- 컬러 → [[16 Sequencer Color]]

> [!info] 추후 작성
> 트랙별 키 운용 규칙(강도·색·가시성)과 컷 간 상태 관리(Keep State 등)는 추후 작성합니다.

---

## 4. 렌더 전환

라이팅 완료 후 렌더 설정(RG_/RQ_)과 출력은 [[36 Render Composite Pipeline]]·[[17 Render Guide]]를 따릅니다.
