---
tags: [style-guide, quickstart, roles/compositor]
aliases: ["합성 퀵스타트", "컴포지터 퀵스타트"]
roles: [compositor]
---

# 🎞️ 합성 퀵스타트

> [[00 Index|← 목차로 돌아가기]]
> [[01 Quickstart|← 퀵스타트 목록으로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 합성·컬러 담당자 (내부 작업자)
> **내용:** 렌더 드라이브 수령 규칙, 미디어 에셋 규칙, 파이프라인 워크플로우

---

> [!info] 관련 문서 (심층 학습)
> - [[14 Media Rules]] — 미디어 에셋 4종 세트 (MS, MP, MT, MPL)
> - [[Cinematic Structure]] — 시퀀서 미디어 트랙 구성
> - [[17 Render Guide]] — 렌더 드라이브 구조, EXR 시퀀스 경로
> - [[12 Server Management]] — 렌더 드라이브 위치

---

## 렌더 소스 수령

합성 작업은 라이팅팀의 렌더 드라이브 출력물(EXR 시퀀스)을 기반으로 진행합니다.

> [!note] 수령 기준
> - 합성 소스(EXR)는 렌더링 드라이브의 ==`Compositing/` 디시플린==(`Compositing/…/C####/Revision/v###/`)에 합성 결과와 함께 위치합니다 — 합성 공정이 받는 자리입니다.
> - 누락 프레임 유무를 수령 즉시 확인합니다.
> - 합성은 같은 컷 `Compositing/`의 ==Revision EXR을 소스로== 씁니다.

렌더 드라이브 상세 구조 → [[17 Render Guide]]

---

## 미디어 에셋 규칙 (언리얼 연동 시)

언리얼 시퀀서에 미디어를 연동할 경우 아래 4종 에셋을 반드시 세트로 생성합니다.

| 에셋 타입 | Prefix | 예시 |
|-----------|--------|------|
| File Media Source | `FMS_` | `FMS_WEVR_LightRoom_MediaPlane_Basic` |
| Media Player | `MP_` | `MP_WEVR_LightRoom_MediaPlane` |
| Media Texture | `MT_` | `MT_WEVR_LightRoom_MediaPlane` |
| Media Playlist | `MPL_` | `MPL_WEVR_LightRoom_MediaPlane` |

> [!warning] 미디어 에셋은 단독으로 생성하지 않습니다. FMS·MP·MT·MPL ==4종을 항상 세트==로 생성합니다. 단일 소스라도 MPL은 반드시 생성합니다.

> [!danger] `Stream Media Source`는 사용하지 않습니다. 반드시 `File Media Source(FMS_)`를 사용합니다.

미디어 에셋 상세 규칙 → [[14 Media Rules]]

---

## 납품 포맷

### 검수용 (임시 합성)

- 컷별 합성 `mov` (리뷰용)

### 파이널 납품

- 파이널 합성 파일 (컷 단위)
- 컬러 그레이딩 완료 시퀀스
- 마스터링·인코딩 완료 파일 (`mp4`, `mov` 등 — 납품 포맷 PD 확인)

---

## 전체 파이프라인에서의 위치

```
에셋 제작 → 라이브러리 → 시네마틱 이주 → 애니메이팅 → VFX → 라이팅 → ██ 합성 ██
```

합성은 파이프라인의 ==마지막 단계==입니다. 라이터가 렌더링 드라이브 `Compositing/…/C####/Revision/v###/`로 렌더한 EXR을 수령하여 최종 영상을 완성합니다.

> [!note] 에셋 제작 흐름
> 에셋 제작(모델링/서피싱 + 리깅/레이아웃)은 모델러·리거가 담당합니다. 각 카테고리별 제작 흐름은 [[21 Quickstart Modeler#에셋 제작 파이프라인 개요|모델러 퀵스타트]]를 참조하세요.

---

## 파이프라인 워크플로우 (합성)

> [!note] 소관 경계
> 합성은 ==렌더 드라이브 소스 기준==으로 Nuke 등에서 수행합니다(소스 구성은 Nuke용 CineWeaver 플러그인이 지원 예정). 아래 워크플로우 중 ==컬러 그레이딩·사운드 믹싱·마스터링== 단계는 ==최종 편집 소관==입니다 → [[Sound Data]]

```
1. EXR 시퀀스 수령
   - 렌더링 드라이브 Compositing/…/C####/Revision/v###/ 확인
   - 누락 프레임 검수
        ↓
2. 합성 (임시)
   - 시험 합성도 렌더링 드라이브 Compositing/…/C####/Revision/v###/ 에 올림
   - 컷별 검수용 mov 생성
   - 리뷰에 낼 버전을 Weaver에서 고름 → VDS 제출
   - 리뷰 피드백 반영 (리젝 시 `Revision/` 다음 v에서 재작업)
        ↓
3. 컬러 그레이딩 (임시 방향성 확인)
        ↓
4. [파이널 렌더 완료 후]
        ↓
5. 파이널 합성
   - 전 컷 합성 컨펌
   - 승인 시 → VDS가 Compositing/Publish/v003/ 자동 생성
        ↓
6. 파이널 컬러 그레이딩
        ↓
7. 사운드 믹싱 연동
        ↓
8. 마스터링 / 인코딩
   - 납품 포맷 검증 (PD 확인)
        ↓
9. 최종 납품 + 아카이빙
```

---

## 납품 전 체크리스트

> [!tip] 체크리스트
> - [ ] EXR 시퀀스 누락 프레임 없음 확인 (렌더링 드라이브 `Compositing/…/C####/Revision/v###/`)
> - [ ] 합성 소스가 같은 컷 `Compositing/…/C####/Revision/v###/`의 EXR인지 확인
> - [ ] 미디어 에셋 4종 세트 생성 (언리얼 연동 시)
> - [ ] Weaver 제출 버전 리뷰 및 VDS 제출 완료
> - [ ] 파이널 합성 전 컷 컨펌 (렌더링 드라이브 `Compositing/…/C####/Publish/v003/` 생성 확인)
> - [ ] 납품 포맷 PD 확인 완료
> - [ ] 마스터링 파일 포맷 검증
