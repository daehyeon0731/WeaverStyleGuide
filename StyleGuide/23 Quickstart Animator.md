---
tags: [style-guide, quickstart, roles/animator]
aliases: ["애니메이터 퀵스타트", "애니메이팅 퀵스타트"]
roles: [animator]
---

# 🎬 애니메이팅 퀵스타트

> [[00 Index|← 목차로 돌아가기]]
> [[01 Quickstart|← 퀵스타트 목록으로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 애니메이팅 담당자 (내부 작업자 및 외주사)
> **내용:** 카메라 설정, 타임라인 규칙, Export 규칙, 납품 포맷

---

> [!info] 관련 문서 (심층 학습)
> - [[StyleGuide/FileRules/01 Common Rules]] — 시네마틱 파일명 형식 (EP·S·C 계층)
> - [[Cinematic Structure]] — 시네마틱 프로젝트 구조, 컷·씬 범위 규칙
> - [[Sequencer Naming and Color]] — 시퀀서 ANIM 트랙 컬러
> - [[18 Outsourcing Guide]] — 전체 외주 가이드
> - [[19 Glossary]] — MSEQ, CSEQ, SSEQ 정의

---

## 공통 준수 사항

### 사용 프로그램

- ==**Maya 2022**==

### Maya–언리얼 단위 설정

> [!note] 언리얼 엔진은 ==1 unit = 1 cm== 기준으로 작동합니다. 마야에서도 반드시 동일 단위로 작업합니다.
>
> 설정 경로: `Window → Setting/Preference → Preference → Setting → Working Units → Linear` → **Centimeter**

### 전방 방향 기준

| 환경 | 카메라 방향 | 캐릭터·오브젝트 방향 |
|------|-------------|----------------------|
| **언리얼** | X+ | X- |
| **마야** | Y+ | Y- |

---

## 카메라 설정

### Film Back (필름백)

> [!note] Camera Aperture 설정
> Camera Aperture를 ==**23.760 / 13.365 (mm)**==으로 설정하여 Film Aspect Ratio가 **1.78**이 되도록 맞춥니다.

> [!danger] Film Aspect Ratio를 1.78로 직접 강제 입력하지 않습니다. Aperture 값을 위 수치로 설정해야 자동으로 정확한 비율이 됩니다. 강제 설정 시 Aperture 비율이 달라집니다.

### 카메라 계층 위치

> [!warning] 카메라는 반드시 ==씬 최상위 계층==에 위치시킵니다. 그룹 안에 들어있으면 언리얼 임포트 시 X축이 90도 회전됩니다.

---

## 타임라인 규칙

> [!tip] 표기 범례
> ⚙️ 표시는 ==CineWeaver에서 변경 가능한 값==입니다. 표기된 값은 기본값이며 프로젝트별로 조정할 수 있습니다.

| 항목 | 값 | ⚙️ |
|------|-----|:--:|
| 컷 시작 프레임 | `1001` | |
| Export 핸들 (앞뒤) | `15` 프레임 | ⚙️ |
| 핸들 포함 시작 | `986` (= 1001 − 15) | |

### 시작 프레임

- 모든 애니메이션의 시작 프레임은 ==**1001 프레임**==입니다.

> [!note] 왜 1001부터인가
> 마야와 언리얼이 ==같은 프레임 번호==를 쓰도록 맞춘 값입니다. 마야에서 본 1053프레임이 언리얼 시퀀서에서도 1053프레임이라, 컷마다 오프셋을 암산할 일이 없습니다. 또한 `1001`은 VFX 업계 관행(Nuke·Houdini 기본값)이며, 컷이 길어져도 ==프레임 번호가 4자리로 유지==되어 이미지 시퀀스 파일명 정렬이 깨지지 않습니다.

### 금지 사항

> [!danger] 아래 사항을 반드시 준수합니다.
> 1. `root`, `geo` 등 최상위 그룹의 ==Visibility에 키를 넣지 않습니다.==
> 2. 블렌드 셰이프(Blend Shape)를 여러 개 섞어 사용하지 않습니다. 표정이 깨지는 현상이 발생합니다.

### 카메라 애니메이션 키 범위

카메라 애니메이션 키는 ==시작 프레임과 끝 프레임 이외의 키를 제거==합니다.

- **허용 범위**: 시작 프레임 −15 ~ 끝 프레임 +15
- 예: 시작 1001, 끝 1030 → **986~1045 이외의 키 금지**

---

## Export 규칙

### 앞뒤 프레임 버퍼

> [!warning] Cache Export 시 ==앞뒤 각각 15프레임을 추가==하여 Export합니다.
> - 대상: Camera FBX, Character Alembic, Character FBX 모두 해당

### 수동 Export 설정

**Alembic Export**: 담당자로부터 수령한 Export 옵션 문서를 참고합니다.

**FBX Export**:
- `FBX_Anim_Export set`의 하위 joint 전체 선택 후 Export 진행
- 파일명은 아래 납품 네이밍 규칙을 따릅니다.

---

## 납품 네이밍 규칙

리테이크 번호(`R01` 등)는 파일명에 포함하지 않습니다. 리테이크 이력은 디렉토리 구조(`Revision/v001/`)가 관리합니다.

### 캐릭터 (Alembic / FBX)

```
Prefix_ProjectCode_EpisodeNumber_SceneNumber_CutNumber_CHR_CharacterName_Variation.ext
```

> [!example]- 예시
> `AS_WEVR_EP07_S03_C0010_CHR_Dory_Basic.abc`
> `AS_WEVR_EP07_S03_C0010_CHR_Dory_Basic.fbx`

### 프랍 (Alembic / FBX)

```
Prefix_ProjectCode_EpisodeNumber_SceneNumber_CutNumber_PRP_PropName_Variation.ext
```

> [!example]- 예시
> `AS_WEVR_EP07_S03_C0010_PRP_Branch_Basic.abc`

### 카메라 (FBX)

```
Prefix_ProjectCode_EpisodeNumber_SceneNumber_CutNumber_CAM.fbx
```

> [!example]- 예시
> `AS_WEVR_EP07_S03_C0010_CAM.fbx`

---

## 납품 어셋 수량 검증

> [!note] 납품 파일 수 공식
> 한 컷 당 납품 파일의 총 개수:
> ```
> (등장 캐릭터 수) + (등장 프랍 수) + 마야 파일 1개 + 검수용 mov 1개
> ```
> 캐릭터·프랍 각각 확장자가 2종(abc + fbx)인 경우 그 수도 합산합니다.

---

## 전체 파이프라인에서의 위치

```
에셋 제작 → 라이브러리 → 시네마틱 이주 → ██ 애니메이팅 ██ → VFX → 라이팅 → 합성
```

애니메이팅은 에셋이 시네마틱 프로젝트에 이주된 후 시작됩니다. 리깅된 캐릭터·프랍을 수령하여 퍼포먼스를 만들고, 알렘빅/FBX를 후속 파이프라인(VFX, 라이팅)에 전달합니다.

> [!note] 에셋 제작 흐름
> 에셋 제작(모델링/서피싱 + 리깅/레이아웃)은 모델러·리거가 담당합니다. 각 카테고리별 제작 흐름은 [[21 Quickstart Modeler#에셋 제작 파이프라인 개요|모델러 퀵스타트]]를 참조하세요.

---

## 파이프라인 워크플로우 (애니메이팅)

```
1. 애니메틱 수령 (mov)
        ↓
2. 씬 구성
   - 캐릭터, 카메라, 프랍 배치
   - 카메라: 최상위 계층, Film Back 설정 (23.760 / 13.365)
        ↓
3. 레이아웃 / 블로킹
   - 시작 프레임 1001 기준
        ↓
4. 캐릭터 애니메이션
   - Visibility 키 금지
   - Blend Shape 혼용 금지
        ↓
5. 카메라 애니메이션
   - 시작·끝 ±15프레임 범위 외 키 제거
        ↓
6. 검수용 mov 렌더링
        ↓
7. Alembic / FBX Export
   - 앞뒤 +15프레임 버퍼 추가
   - 납품 네이밍 규칙 적용
        ↓
8. 납품 파일 수량 검수
   - (캐릭터 수) + (프랍 수) + maya 파일 + mov 확인
        ↓
9. 납품
```

---

## 납품 전 체크리스트

> [!tip] 체크리스트
> - [ ] 시작 프레임: 1001
> - [ ] Camera Film Back: 23.760 / 13.365 mm (Film Aspect Ratio 1.78)
> - [ ] 카메라 최상위 계층 위치 확인
> - [ ] Visibility 키 없음 (root, geo 등 최상위 그룹)
> - [ ] Blend Shape 혼용 없음
> - [ ] 카메라 키 범위: 시작−15 ~ 끝+15 이외 키 제거
> - [ ] Export 앞뒤 +15프레임 버퍼 적용
> - [ ] 납품 파일명 네이밍 규칙 준수
> - [ ] 납품 파일 수량: (캐릭터) + (프랍) + maya + mov
