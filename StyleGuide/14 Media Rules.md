---
tags: [style-guide, media, unreal]
aliases: ["미디어 관리", "미디어 에셋"]
roles: [compositor, lighter]
---

# 🎬 미디어 에셋 관리

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 합성 아티스트, 시네마틱 아티스트
> **내용:** 미디어 에셋 4종 세트(MS/MT/MP/MPL), 미디어 시퀀서 트랙 구성

---

> [!info] 관련 문서
> - [[Sequencer Naming and Color]] — 미디어 시퀀서 컬러 (`#009416`)
> - [[Cinematic Structure]] — 시네마틱 시퀀서 구성
> - [[StyleGuide/FileRules/01 Common Rules]] — Prefix 규칙 (MS, MT, MP)

---

## 미디어 어셋 간의 연결 규칙

> [!note] 세트 사용 원칙
> ==`FileMediaSource(FMS)`==, ==`MediaTexture(MT)`==, ==`MediaPlayer(MP)`==, ==`MediaPlaylist(MPL)`==는 서로 연결되어 함께 동작하기 때문에 **항상 세트로 함께 생성**되어야 합니다.
> 단일 소스만 사용하더라도 `MPL`을 함께 생성합니다.

- 동일한 메쉬에서 여러 개의 `FMS`를 사용해야 하는 경우, 해당 메쉬의 `MT`와 `MP`가 여러 개의 `FMS`를 공유합니다.

> [!warning] StreamMediaSource 사용 금지
> `StreamMediaSource`는 URL/네트워크 스트리밍 전용 에셋으로, 로컬 파일 기반 파이프라인에서는 사용하지 않습니다. 반드시 `FileMediaSource(FMS)`를 사용합니다.

> [!note] 미디어 텍스처를 화면에 올리는 방법 — 이미지 플레이트 + 미디어 마스터 머터리얼
> `MediaTexture(MT)`는 직접 렌더링되지 않습니다. ==이미지 플레이트(Image Plate) 플러그인==에 머터리얼을 넣어 `MT`를 샘플링해 화면에 출력하며, 이때 쓰는 머터리얼은 ==미디어 전용 마스터 머터리얼 `MM_WEVR_CORE_Media`의 인스턴스==입니다 (`Core/MaterialLibrary/` 위치 → [[09 Asset Naming]] Master Material). 미디어 텍스처를 교체해도 마스터 머터리얼은 공유합니다.

---

## 이름 스타일 가이드

> [!tip] 기본 Variation은 ==`Basic`==으로 통일합니다.
> 기본 에셋에는 에피소드 suffix를 붙이지 않습니다. 에피소드 전용 에셋에만 `_EPXX` suffix를 사용합니다.

**기본 에셋** (Background 디렉토리 배치, EP suffix 없음)

| 에셋 타입 | 형식 | 예시 |
|-----------|------|------|
| **FMS** | `FMS_ProjectCode_LevelName_MeshName_Variation` | `FMS_WEVR_Stage_SideWall_Basic` |
| **MP** | `MP_ProjectCode_LevelName_MeshName` | `MP_WEVR_Stage_SideWall` |
| **MT** | `MT_ProjectCode_LevelName_MeshName` | `MT_WEVR_LightRoom_MediaPlane` |
| **MPL** | `MPL_ProjectCode_LevelName_MeshName` | `MPL_WEVR_Stage_SideWall` |

**에피소드/컷/씬 전용 에셋** (Cinematic 디렉토리 배치, `_EPXX` suffix 추가)

| 에셋 타입 | 형식 | 예시 |
|-----------|------|------|
| **FMS** | `FMS_ProjectCode_LevelName_MeshName_Variation_EPXX` | `FMS_WEVR_Stage_SideWall_Basic_EP91` |
| **MP** | `MP_ProjectCode_LevelName_MeshName_EPXX` | `MP_WEVR_Stage_SideWall_EP91` |
| **MT** | `MT_ProjectCode_LevelName_MeshName_EPXX` | `MT_WEVR_LightRoom_MediaPlane_EP91` |
| **MPL** | `MPL_ProjectCode_LevelName_MeshName_EPXX` | `MPL_WEVR_Stage_SideWall_EP91` |

---

## 사용 방법

### 시네위버 빌드 시 미디어 트랙

CineWeaver로 빌드 시, 기본적으로 미디어 트랙이 ==MSEQ==와 ==CSEQ==에 생성됩니다. (컬러: `#009416`)

| 레벨 | 용도 |
|------|------|
| **MSEQ의 Media** | 씬 단위로 사용하며, 전체적인 흐름을 볼 때 이용 |
| **CSEQ의 Media** | 컷 단위로 사용하며, 렌더 워밍업에 따라 시작 시점을 별도로 처리 |

> [!warning] Media 트랙을 사용하지 않을 때에는 ==임의로 삭제하지 않고 빈 칸으로== 둡니다.

### 미디어 시작 시점 처리

언리얼 엔진의 ==렌더 워밍업(Render Warm-up)==으로 인해 미디어 소스의 실제 재생 시작 타이밍이 영상과 어긋날 수 있습니다. 워밍업 길이에 따라 아래 두 가지 방법 중 하나를 선택합니다.

| 방법 | 설명 | 적합한 상황 |
|------|------|-------------|
| **이벤트 트랙** | 시퀀서에 Event Track을 생성하여 워밍업 길이만큼 앞당겨 미디어 플레이를 트리거 | 워밍업 길이가 가변적이거나 컷마다 다른 경우 |
| **소스 베이크** | 미디어 소스 파일 자체에 워밍업 프레임을 포함하여 구워둠 | 워밍업 길이가 고정적인 경우 |

> [!note] 워밍업 길이 기준
> 렌더 워밍업은 렌더 세팅(Movie Pipeline)에서 설정하며, 미디어 시작 시점은 워밍업 프레임 수와 일치해야 합니다.

### 미디어 에셋 배치 원칙

> [!note] 기본 원칙
> 미디어 소스는 **기본적으로 Background 디렉토리에 배치**합니다. 특정 컷·씬·타이밍에서만 필요한 미디어는 Cinematic 디렉토리 아래에 별도 배치합니다.

| 구분 | 위치 | 에셋 이름 |
|------|------|-----------|
| **기본 에셋** | `ProjectName/Asset/Background/LevelName/Basic/Media/` | EP suffix 없음 |
| **에피소드/컷 전용** | `ProjectName_Cinematic/Asset/Background/LevelName/EP07/Media/` | `_EPXX` suffix 추가 |

에피소드 전용 에셋이 필요한 경우, 기본 에셋을 Cinematic 디렉토리로 ==복제==한 후 이름을 수정합니다.

### 복제한 어셋 이름 수정

복제한 어셋을 스타일 가이드에 맞추어 이름을 수정합니다.

| 변경 전 (기본 에셋) | 변경 후 (에피소드 전용) |
|---------------------|------------------------|
| `FMS_WEVR_Stage_SideWall_Basic` | `FMS_WEVR_Stage_SideWall_Basic_EP91` |
| `FMS_WEVR_LightRoom_MediaPlane_Basic` | `FMS_WEVR_LightRoom_MediaPlane_Pink_EP91` |

에피소드 전용 Variation이 추가된 경우:
- `FMS_WEVR_LightRoom_MediaPlane_Basic` → `FMS_WEVR_LightRoom_MediaPlane_Yellow_EP91`

---

## 에셋 분류 기준

AssetVariation 디렉토리 하위에 `Material`, `StaticMesh`, `Texture` 분류에 ==`Media`를 추가==합니다.

| 에셋 | 위치 | 비고 |
|------|------|------|
| `MT_WEVR_Stage_Blue_02_EP91` | Cinematic | 에피소드 전용 |
| `MT_WEVR_Stage_Basic` | Background | 기본 에셋 (EP suffix 없음) |
| `File: WEVR_Stage_Basic` | BackgroundProp/Source 내 해당 레벨 하위 Media 디렉토리 | 기본 에셋 |

> [!note] 기본 에셋과 에피소드 전용 에셋의 구분
> 기본 에셋은 `AssetVariation/Basic` 디렉토리에 위치하며 EP suffix를 붙이지 않습니다. 에피소드 번호가 아닌 디렉토리 구조로 베리에이션을 구분하면, 에셋 이름만으로 기본/전용 여부를 즉시 파악할 수 있고, 에피소드 수가 늘어나도 네이밍 체계가 흔들리지 않습니다.
