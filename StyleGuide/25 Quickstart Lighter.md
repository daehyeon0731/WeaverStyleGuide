---
tags: [style-guide, quickstart, roles/lighter]
aliases: ["라이터 퀵스타트", "라이팅 퀵스타트", "렌더 퀵스타트"]
roles: [lighter]
---

# 💡 라이팅 & 렌더 퀵스타트

> [[00 Index|← 목차로 돌아가기]]
> [[01 Quickstart|← 퀵스타트 목록으로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 라이팅·렌더 담당자 (내부 작업자)
> **내용:** 라이팅 레벨 구성, 렌더 드라이브 규칙, 파이프라인 워크플로우

---

> [!info] 관련 문서 (심층 학습)
> - [[09 Asset Naming]] — RG_, RQ_, RP_ Prefix (렌더 에셋 명명)
> - [[15 Cinematic]] — 시네마틱 레벨 구조, SL 서브레벨 명명
> - [[16 Sequencer Color]] — 시퀀서 LGT 트랙 컬러
> - [[17 Render Guide]] — 렌더 드라이브 구조, 테이크 시스템 상세

---

## 라이팅 레벨 구성

### 서브레벨 명명

라이팅은 전용 서브레벨에서 관리합니다.

```
SL_{EP}_{S}_{BG}_{Variation}_LGT
```

> [!example]- 예시
> `SL_EP07_S03_School_Basic_LGT`

> [!note] 배치 방식 확정 — 기본 배경 라이트는 서브레벨(`SL_LGT`), 연출 라이트(키/림/필)는 `SSEQ_LGT`에 ==Spawnable==, 레벨 기존 요소의 컷별 조절은 ==Possessable== 트랙입니다. → [[35 Lighting Pipeline]]

### 라이팅 서브레벨 원칙

- 메인 레벨(ML_)에는 라이팅을 직접 배치하지 않습니다.
- 라이팅 수정은 해당 씬의 LGT 서브레벨에서만 진행합니다.
- 배경 서브레벨(SL_LGT)은 에피소드별로 분리 관리합니다.

---

## 렌더 에셋 명명

| 에셋 타입 | Prefix | 예시 |
|-----------|--------|------|
| Movie Render Graph | `RG_` | `RG_250312_EP07_S03` |
| Movie Pipeline Queue | `RQ_` | `RQ_250312_EP07_S03` |
| Movie Pipeline Primary Config | `RP_` | `RP_Cinematic_Default` |

MiddleName은 `YYMMDD` 날짜 + 자유 기술 형식을 사용합니다.

---

## 렌더 드라이브 구조

렌더 출력 파일은 별도 렌더 드라이브에 저장합니다. 상세 구조는 [[17 Render Guide]]를 참고합니다.

> [!note] 핵심 원칙
> - 렌더 출력 경로는 반드시 렌더 드라이브 규칙을 따릅니다.
> - 시네마틱 프로젝트 내부에 렌더 결과물을 저장하지 않습니다.
> - 파이널 렌더는 `Final/` 디렉토리로 이동합니다.

---

## 전체 파이프라인에서의 위치

```
에셋 제작 → 라이브러리 → 시네마틱 이주 → 애니메이팅 → VFX → ██ 라이팅/렌더 ██ → 합성
```

라이팅/렌더는 애니메이션과 VFX가 완료된 후 진행됩니다. 렌더 결과물(`Rendering/Publish/v003/CompSource/`)을 합성팀에 전달합니다.

> [!note] 에셋 제작 흐름
> 에셋 제작(모델링/서피싱 + 리깅/레이아웃)은 모델러·리거가 담당합니다. 각 카테고리별 제작 흐름은 [[21 Quickstart Modeler#에셋 제작 파이프라인 개요|모델러 퀵스타트]]를 참조하세요.

---

## 파이프라인 워크플로우 (라이팅/렌더)

```
1. 씬 라이팅 분석
   - 레이아웃·블로킹 컨펌 확인
   - 배경 서브레벨(SL_LGT) 구성
        ↓
2. 라이팅 세팅
   - LGT 서브레벨에서 작업
   - 시퀀서 LGT 트랙 색상 준수 (→ 16 Sequencer Color)
        ↓
3. 렌더 설정
   - Movie Render Queue (RQ_) 설정
   - Movie Render Graph (RG_) 설정
   - 출력 경로: Rendering/Revision/v001/t[작업자번호][테이크번호]/
        ↓
4. 테스트 렌더
   - 렌더 드라이브 Revision/ 경로에 출력
   - 누락 프레임, 이슈 확인
   - Weaver UI에서 최적 테이크 선정
        ↓
5. 제출 및 컨펌
   - VDS를 통해 슈퍼바이저에게 제출
   - 승인 시 → VDS가 Rendering/Publish/v003/ 자동 생성
   - 리젝 시 → `Revision/` 다음 v에서 재작업
        ↓
6. 합성팀 전달
   - Rendering/Publish/v003/CompSource/ (EXR) 경로 제공
```

---

## 납품 전 체크리스트

> [!tip] 체크리스트
> - [ ] LGT 서브레벨 명명 규칙 준수
> - [ ] 라이팅이 메인 레벨(ML_)이 아닌 서브레벨에 위치
> - [ ] Movie Render Queue / Graph 명명 규칙 준수
> - [ ] 출력 경로: `Rendering/Revision/v001/t[작업자번호][테이크번호]/`
> - [ ] 누락 프레임 없음 확인
> - [ ] Weaver UI에서 최적 테이크 선정 완료
> - [ ] VDS 제출 및 슈퍼바이저 컨펌 완료
