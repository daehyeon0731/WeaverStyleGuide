---
tags: [style-guide, cinematic, pipeline, unreal]
aliases: ["렌더 합성 파이프라인", "렌더 파이프라인", "합성 파이프라인"]
roles: [lighter, compositor]
---

# 🎞️ 렌더·합성 파이프라인

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 라이터(렌더), 컴포지터
> **내용:** 렌더 출력부터 합성·납품까지의 ==구조 골격==. 상세 규칙은 [[17 Render Guide]]가 정본입니다.

---

> [!info] 관련 문서 (심층 학습)
> - [[17 Render Guide]] — 렌더 드라이브 구조, v/t 체계 (정본)
> - [[25 Quickstart Lighter]] · [[26 Quickstart Compositor]] — 직무 실무
> - [[14 Media Rules]] — 미디어 에셋 (UE 연동 시)
> - [[30 Cinematic Pipeline]] — 전체 도식

---

## 1. 파이프라인에서의 위치

```
… 라이팅(35) → ██ 렌더 → 합성 ██ → 컬러/사운드(37) → 납품
```

---

## 2. 데이터 흐름 골격

```
UE 렌더 (MRQ/MRG)
  → 렌더 드라이브 Rendering/Revision/v###/t[작업자][테이크]/     ← 테스트 렌더 (다작업자 동시)
  → Weaver UI 테이크 선정 → VDS 제출 → 승인
  → Rendering/Publish/v###/  (CompSource/ EXR 포함)
        ↓
합성 (EXR 수령)
  → Compositing/Revision/v###/t.../  →  승인 → Compositing/Publish/v###/
        ↓
Confirm/ → Final/  (컨펌·파이널 승격, → 17 §6)
```

- 렌더·합성 버전은 ==`v` + `t[작업자1자리][테이크2자리]`== — 상세 → [[17 Render Guide#3. v/t 번호 체계]]
- 렌더 출력물 파일명은 ==무버전==(컷 식별자만) — DCC 퍼브 소스와 다른 도메인 규칙 ([[17 Render Guide#5. 파일 명명 규칙]])
- 렌더 에셋 명명(RG_/RQ_/RP_) → [[25 Quickstart Lighter]]

---

## 3. 합성·납품

- EXR 수령 기준·미디어 에셋·납품 포맷 → [[26 Quickstart Compositor]]
- 컨펌/파이널 파일 관리(Confirm/Final/Preview) → [[17 Render Guide#6. 컨펌 파일 관리]]

### 합성 툴체인 (확정 방향)

- 렌더본 후속 작업(합성)은 ==언리얼이 아니라 렌더 드라이브의 소스 파일 기준==으로 Nuke 등 합성 툴에서 수행합니다.
- 컷·버전·테이크 소스의 해석과 합성 구성은 ==Nuke용 CineWeaver 플러그인==이 담당합니다 (개발 예정).
- 컬러 그레이딩·사운드 믹싱·마스터링은 ==최종 편집 소관==입니다 → [[37 Sound Color Pipeline]]

> [!info] 추후 작성
> Nuke용 CineWeaver 플러그인 스펙(소스 자동 구성·스크립트 템플릿 등)은 개발 트랙에서 정의 후 반영합니다.
