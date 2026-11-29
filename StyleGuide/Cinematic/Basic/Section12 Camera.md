---
tags: [style-guide, cinematic, pipeline, unreal]
aliases: ["Camera Pipeline", "카메라 파이프라인", "카메라 임포트", "MOV 오버레이"]
roles: [animator]
---

# 🎥 카메라 (Basic)

> [[Cinematic|← 시네마틱 챕터]]

> [!note] 이 노트는 Basic — 형식 무관 공유 규칙입니다
> DCC 카메라 규칙·Export·UE 임포트·오토 포커스·MOV 오버레이는 시리즈·캠페인 공통입니다. 파일명·경로·시퀀서 이름 안의 ==콘텐츠 식별 구간==만 형식마다 다른 토큰열로 바뀌며, 그 값은 [[Campaign Cinematic|캠페인 콘텐츠 식별 구간]]·[[Episode Cinematic|에피소드 콘텐츠 식별 구간]]에서 정의합니다.

> [!quote] 이 문서의 대상과 내용
> **대상:** 애니메이터(카메라 담당), 파이프라인 TD
> **내용:** DCC 카메라 규칙 → Export → UE 임포트(키 시프트·CineCamera)·MOV 오버레이까지 ==카메라 데이터 흐름==. 전체 파이프라인 도식은 [[Pipeline Overview]] 참조.

> [!note] 캠페인 — 카메라는 따로 공정이 아닙니다 (2026-10-20)
> 캠페인의 카메라는 촬영 · 프리비즈(카메라 구도)에서 정해지고 ==가편집 컨펌으로 확정==됩니다. 빌드 뒤 카메라 손질은 ==애니메이션 공정의 리뷰에서== 봅니다 — [[Campaign Production SOP|캠페인 제작 SOP]].

---

> [!info] 관련 문서 (심층 학습)
> - [[Pipeline Overview]] — 전체 도식, 프레임 타이밍 규약
> - [[Layout Pipeline]] — 카메라가 확정되는 블로킹 단계
> - [[Animation Pipeline]] — 함께 Export되는 애니메이션 데이터
> - [[23 Quickstart Animator]] — DCC 카메라 설정 실무
> - [[14 Media Rules]] — 미디어 에셋 4종 세트
> - [[Sequencer Naming and Color]] — CAM SSEQ 컬러

---

> [!info] 표기 범례
> ⚙️ 표시는 ==CineWeaver에서 변경 가능한 값==입니다. 표기된 값은 기본값이며 프로젝트별로 조정할 수 있습니다.

---

## 1. 개요 — 카메라도 DCC 선행

카메라는 [[Layout Pipeline|블로킹 단계]]에서 ==DCC(마야)에서 애니메이션까지 확정==되고, 컷 데이터와 함께 Export되어 CineWeaver 빌드가 UE 시퀀서에 반영합니다. UE에서 카메라를 새로 만들지 않습니다.

```
[DCC (마야)]                    [DCC 서버]                                          [UE (CineWeaver 빌드)]
카메라 블로킹·애니 확정    →    Animation/{콘텐츠 식별 구간}/{씬}/{컷}/Publish/v###/  →  임시 임포트 → 키 이식 →
+ 검수용 MOV 렌더               CAM FBX + 참조 MOV                                    CineCamera + MOV 오버레이
```

---

## 2. DCC 카메라 규칙 (마야)

| 항목 | 규칙 | ⚙️ |
|------|------|:--:|
| 계층 | 카메라는 ==최상위 계층==에 위치 (그룹·컨스트레인 하위 금지) | |
| Film Back | `23.760 / 13.365` mm (Film Aspect Ratio 1.78) | |
| 시작 프레임 | `1001` (씬 공통 — UE 시퀀서 컷 로컬 시작과 ==동일 번호==) | |
| 키 허용 범위 | 컷 ==시작·끝 ±15프레임== 범위 밖 키 제거 (시작 1001 → 핸들 포함 986) | ⚙️ |
| 검수 | 카메라 뷰 기준 검수용 MOV 렌더 | |

상세 실무 절차 → [[23 Quickstart Animator]]

---

## 3. 산출물 (Export)

컷당 카메라 산출물 2종을 DCC 서버 `Animation/{콘텐츠 식별 구간}/{씬}/{컷}/Publish/v###/`에 둡니다 — 카메라는 ==항상 컷 범위==이므로 컷 계층까지 내려갑니다 (경로·버전 규칙 → [[Pipeline Overview]] 서버 소스 구조). 파일명·경로의 ==콘텐츠 식별 구간==은 형식이 정하는 토큰열이며, 그 값은 [[Campaign Cinematic|캠페인 콘텐츠 식별 구간]]·[[Episode Cinematic|에피소드 콘텐츠 식별 구간]]에서 정의합니다.

| 산출물 | 파일명 | 용도 |
|--------|--------|------|
| 카메라 FBX | `AS_{프로젝트코드}_{콘텐츠 식별 구간}_{씬}_{컷}_CAM_v###.fbx` | UE CineCamera로 키 이식 |
| 참조 MOV | `{프로젝트코드}_{콘텐츠 식별 구간}_{씬}_{컷}_v###.mov` | 시퀀서 MOV 오버레이 (DCC 검수 화면 대조) |

> [!example]- 파일명 예시 (예시 프로젝트코드 `WEVR`, 콘텐츠 식별 구간 자리 표시)
> | 산출물 | 예시 |
> |--------|------|
> | 카메라 FBX | `AS_WEVR_{콘텐츠 식별 구간}_S08_C0010_CAM_v003.fbx` |
> | 참조 MOV | `WEVR_{콘텐츠 식별 구간}_S08_C0010_v003.mov` |
>
> 콘텐츠 식별 구간 자리에 들어가는 실제 토큰열(형식별 결과 파일명)은 각 형식 노트가 정본입니다.

- 컨펌: ==최종 리뷰어== — 컷 단위 카메라 컨펌 ([[53 Production Phases]] §2.3)

---

## 4. UE 임포트 흐름 (CineWeaver 자동)

```
① Import Level Sequence FBX          ← 임시 카메라 생성
   (Create Cameras=true, Reduce Keys=false, Uniform Scale=1.0)
        ↓
② 키 이식 (임시 카메라 → CineCamera 바인딩)
   - Transform 키: ==프레임 번호 그대로== 재기록 (시프트 없음)
   - FocalLength 키: ==전체 삭제== — 마야→FBX 렌즈 키 이전이 불안정해 폐기. 오토 포커스(§5)가 기록할 키 자리를 비우는 클린업
        ↓
③ 임시 개체 정리
   - 임시 possessable(CameraComponent·ImagePlate) 제거
   - 임시 임포트 카메라 액터 삭제
        ↓
④ 카메라 스폰어블 + Camera Cut Track 바인딩
   - 프로젝트 카메라 BP(포커스 비활성)를 Spawnable로 등록
```

> [!note] 임시 임포트 → 이식 패턴인 이유
> `Import Level Sequence FBX`는 임포트한 카메라를 레벨 종속(possessable)으로 만듭니다. 키만 추출해 ==Spawnable CineCamera==에 재기록함으로써 시퀀스가 레벨과 무관하게 자립합니다.

> [!note] 프레임 정합 — 시프트가 없는 이유
> 마야 시작 프레임과 UE 시퀀서 컷 로컬 시작이 모두 ==`1001`==로 통일되어, 두 환경이 같은 프레임 번호를 씁니다. 따라서 임포트 시 키를 옮길 필요가 없고, 핸들도 ==앞뒤 15프레임 단일 값==(포함 시작 `986`)으로 DCC Export 버퍼와 일치합니다. 컷 로컬 0 시작 시절의 ==−5 시프트와 음수 프레임 구간은 폐기==되었습니다 — [[Frame Timing]].

---

## 5. 오토 포커스 (UE)

마야의 렌즈 키는 FBX로 신뢰성 있게 넘어오지 않으므로, 포커스는 ==UE에서 다시 만듭니다==.

- 컷의 ==캐릭터 헤드 조인트==를 기준으로 자동으로 포커스를 맞추고, 카메라에 키를 기록합니다.
- §4 ②의 FocalLength 키 삭제는 이 기능이 기록할 자리를 비우는 ==클린업==입니다.
- 카메라 BP는 포커스 비활성 상태로 스폰되며, 오토 포커스 키가 이를 대체합니다.

> [!question] 상세 절차 — 추후 작성
> 오토 포커스 기능의 실행 위치·설정값·키 기록 방식은 자료(스크린샷) 확보 후 보충합니다.

---

## 6. MOV 오버레이

==선택 기능==입니다 — `Publish/`에 플레이블라스트 MOV가 있으면 구성합니다. DCC 검수 화면(MOV)을 시퀀서 위에 겹쳐, 임포트된 카메라와 원본 연출을 즉시 대조하는 장치입니다.

```
참조 MOV
  → FMS_ (File Media Source)          ← Stream Media Source 금지 (14 준수)
  → MP_ (Media Player)
  → MT_ (Media Texture)
  → Material Instance (오버레이 머티리얼)
  → "MOV Overlay" 미디어 트랙 (SSEQ_CAM)
```

- 오버레이는 빌드 옵션(`Is MOVCamera`)으로 켜고 끕니다 — 끄면 체인 전체를 생성하지 않습니다.
- 미디어 에셋 명명·세트 규칙 → [[14 Media Rules]]

> [!question] 검토 중 — MPL(Media Playlist) 미생성
> [[14 Media Rules]]는 FMS·MP·MT·==MPL 4종 세트==를 요구하지만, 현 도구의 오버레이 체인은 MPL을 생성하지 않습니다. 오버레이용 자동 생성 에셋에도 4종 세트를 강제할지 예외로 둘지 검토 중입니다.

---

## 7. SSEQ_CAM 구성

| 항목 | 값 | ⚙️ |
|------|-----|:--:|
| 에셋 | `SSEQ_{프로젝트코드}_{콘텐츠 식별 구간}_{씬}_{컷}_CAM` (`.../Subsequence/`) | |
| 섹션 범위 | `1001 ~ 컷 끝` (컷 길이는 오디오가 결정 — [[Pipeline Overview]] 핵심 원칙) | |
| 무음 콘텐츠 컷 길이 | 오디오가 없는 콘텐츠(`PST`·`STC` 등)는 고정 길이 폴백 (값은 [[Frame Timing|프레임 타이밍]]) | ⚙️ |
| 트랙 | Camera Cut Track(CSEQ 생성 시 기본 부착) + 미디어 트랙(오버레이 사용 시) | |
| 컬러 | CAM 폴더·트랙 색 → [[Sequencer Naming and Color]] | |

---

## 8. 구버전 차이·범용화 대상

| 항목 | 정본 방향 | 구버전 구현 |
|------|-----------|-------------|
| 카메라 BP | 프로젝트 파라미터로 지정 | 특정 프로젝트 카메라 BP 하드코딩 |
| 키 시프트 값 | 시프트 없음 (마야·UE 모두 `1001` 시작) | 리터럴 `−5` |
| 파일명 버전 토큰 | `_v###` | `_R##` |
| 미디어 플레이어 | (동일) | WmfMedia 고정 |
