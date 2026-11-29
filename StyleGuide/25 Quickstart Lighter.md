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
> - [[09 Asset Naming]] — RG_, MRQ_, MRP_ Prefix (렌더 에셋 명명)
> - [[Cinematic Structure]] — 시네마틱 레벨 구조, SL 서브레벨 명명
> - [[Sequencer Naming and Color]] — 시퀀서 LGT 트랙 컬러
> - [[17 Render Guide]] — 렌더링 드라이브 구조, 버전 체계 상세

---

## 라이팅 레벨 구성

### 서브레벨 명명

라이팅은 전용 서브레벨에서 관리합니다.

```
SL_{PROJ}_{EP}_{S}_{BG}_{Variation}_LGT
```

> [!example]- 예시
> `SL_WEVR_EP07_S03_School_Basic_LGT`

> [!note] 배치 방식 확정 — 기본 배경 라이트는 서브레벨(`SL_LGT`), 연출 라이트(키/림/필)는 `SSEQ_LGT`에 ==Spawnable==, 레벨 기존 요소의 컷별 조절은 ==Possessable== 트랙입니다. → [[Lighting Pipeline]]

### 라이팅 서브레벨 원칙

- 메인 레벨(ML_)에는 라이팅을 직접 배치하지 않습니다.
- 라이팅 수정은 해당 씬의 LGT 서브레벨에서만 진행합니다.
- 배경 서브레벨(SL_LGT)은 에피소드별로 분리 관리합니다.

---

## 렌더 에셋 명명

| 에셋 타입 | Prefix | 예시 |
|-----------|--------|------|
| Movie Render Graph | `RG_` | `RG_250312_EP07_S03` |
| Movie Pipeline Queue | `MRQ_` | `MRQ_WEVR_EP07_S03` |
| Movie Pipeline Primary Config | `MRP_` | `MRP_WEVR_PreDebut_CVR_CT03_S01` |

`RG_`의 MiddleName은 `YYMMDD` 날짜 + 자유 기술 형식을 사용합니다. 렌더 큐(`MRQ_`)는 ==콘텐츠 식별자 + 씬==으로 이름 짓습니다(씬 단위 큐, 컷마다 잡) — [[09 Asset Naming]]. Render Assist가 자동으로 만드는 큐는 작업자 개인 `Developers/`에 생기고, 공유할 큐만 씬 아래 `S##/Data/`에 올립니다.

---

## 렌더 드라이브 구조

렌더 출력 파일은 별도 렌더 드라이브에 저장합니다. 상세 구조는 [[17 Render Guide]]를 참고합니다.

> [!note] 핵심 원칙
> - 렌더 출력 경로는 반드시 렌더 드라이브 규칙을 따릅니다.
> - 시네마틱 프로젝트 내부에 렌더 결과물을 저장하지 않습니다.
> - 파이널은 디렉토리 이동이 아니라 그 디시플린의 `Publish/`로 정해집니다(컨펌 = `Revision/` 등록).

---

## 전체 파이프라인에서의 위치

```
에셋 제작 → 라이브러리 → 시네마틱 이주 → 애니메이팅 → VFX → ██ 라이팅 ██ → 합성
```

라이팅/렌더는 애니메이션과 VFX가 완료된 후 진행됩니다. 렌더 결과물은 렌더링 드라이브 `Lighting/`(이펙트를 따로 렌더하면 `Effect/`)에 두고, 합성 재료(EXR)는 ==`Compositing/…/C####/Revision/v###/`==로 렌더해 합성팀에 전달합니다.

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
   - 시퀀서 LGT 트랙 색상 준수 (→ [[Sequencer Naming and Color]])
        ↓
3. 렌더 설정
   - Movie Render Queue (MRQ_) 설정
   - Movie Render Graph (RG_) 설정
   - 출력 경로: 렌더링 드라이브 Lighting/…/C####/Revision/v###/ (시험 렌더 포함)
        ↓
4. 시험 렌더
   - 그 디시플린의 Revision/v### 경로에 출력
   - 누락 프레임, 이슈 확인
   - 리뷰에 낼 버전을 Weaver에서 고름
        ↓
5. 제출 및 컨펌
   - VDS를 통해 슈퍼바이저에게 제출
   - 승인 시 → VDS가 C####/Publish/v003/ 자동 생성
   - 리젝 시 → `Revision/` 다음 v에서 재작업
        ↓
6. 합성팀 전달
   - 합성 재료(EXR)는 Compositing/…/C####/Revision/v###/ 경로로 렌더
```

---

## 납품 전 체크리스트

> [!tip] 체크리스트
> - [ ] LGT 서브레벨 명명 규칙 준수
> - [ ] 라이팅이 메인 레벨(ML_)이 아닌 서브레벨에 위치
> - [ ] Movie Render Queue / Graph 명명 규칙 준수
> - [ ] 출력 경로: 렌더링 드라이브 `Lighting/…/C####/Revision/v###/` (시험 렌더도 `Revision/`)
> - [ ] 누락 프레임 없음 확인
> - [ ] Weaver 제출 버전 리뷰 완료
> - [ ] VDS 제출 및 슈퍼바이저 컨펌 완료
