---
tags: [style-guide, directory, dcc]
aliases: ["DCC 디렉토리 공통 규칙"]
roles: [modeler, rigger, surfacing, layout, animator]
---

# 🔧 DCC 디렉토리 공통 규칙

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** DCC(Maya 등)에서 작업하는 모든 아티스트
> **내용:** DCC 작업 환경의 디렉토리 공통 규칙 — Discipline 체계, Publish/Revision 분기, 버전(`v`) 관리
> **전제:** [[StyleGuide/DirectoryRules/01 Common Rules]]의 디렉토리 공통 규칙을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/DirectoryRules/01 Common Rules]] — 디렉토리 공통 규칙 (총괄서버 전체 트리·두 트리 원칙의 정본)
> - [[StyleGuide/FileRules/01 Common Rules]] — 파일 공통 명명 규칙
> - [[DirectoryRules/DCCSource/06 MotionCapture]] — DCC 모션캡쳐 구조 (최상위 디시플린)
> - [[12 Server Management]] — 서버 역할 및 에셋 흐름

> [!info] 에셋 카테고리별 구조
> - [[DirectoryRules/DCCSource/02 Background]] — 배경
> - [[DirectoryRules/DCCSource/03 Prop]] — 프랍
> - [[DirectoryRules/DCCSource/04 Character]] — 캐릭터
> - [[DirectoryRules/DCCSource/05 Animation]] — 애니메이션

---

## 1. Discipline 체계

> [!warning] "디시플린"은 두 층위에서 쓰입니다
> DCC 서버에서 "디시플린"이라는 말은 ==성격이 다른 두 층위==에 쓰입니다. 혼동하면 퍼블리시 경로를 잘못 잡습니다.
>
> | 층위 | 위치 | 디렉토리 | 트리 | 바로 아래 |
> |------|------|---------|------|----------|
> | ==최상위 디시플린== | DCC 서버 ==루트 직속== | `Animation/`·`MotionCapture/`·`Sound/` | 정체성 트리 | 캠페인·시리즈 토큰 (`EP07/S08/C0010/`) |
> | ==에셋 디시플린== | `Asset/.../{AssetVariation}/` ==하위== | `Modeling/`·`Rigging/`·`Surfacing/`·`Layout/` | 분류학 트리 | `Publish/`·`Revision/` |
>
> ==이 절이 정의하는 것은 「에셋 디시플린」==입니다. 최상위 디시플린은 에셋이 아니라 ==콘텐츠(씬·컷)에 종속==되므로 AssetVariation도 아래 Discipline 표도 거치지 않으며, 씬·컷 아래에 `Publish`/`Revision`이 직접 붙습니다. 전체 트리와 두 트리 원칙은 [[StyleGuide/DirectoryRules/01 Common Rules#1.2 총괄서버 전체 트리|디렉토리 공통 규칙 §1.2]]가 정본이며, 디시플린별 상세는 [[DirectoryRules/DCCSource/05 Animation]]·[[DirectoryRules/DCCSource/06 MotionCapture]]를 참조합니다.

DCC 작업 환경에서 에셋의 AssetVariation 디렉토리 아래에 ==Discipline 단위==로 디렉토리를 생성합니다. Discipline은 작업 행위를 나타내며, ==동명사(~ing)==로 명명합니다.

| Discipline | 설명 | 작업 파일 프리픽스 |
|-----------|------|-----------------|
| `Modeling/` | 3D 모델링 | `MDL_` |
| `Rigging/` | 리깅 (뼈대·컨트롤러) | `RIG_` |
| `Surfacing/` | 서피싱 (텍스처·셰이딩) | `SUR_` |
| `Layout/` | 레이아웃 (배경 배치) | `LAY_` |

### 1.1 카테고리별 Discipline 필수 여부

| Discipline | Prop | Character | Background |
|-----------|:----:|:---------:|:----------:|
| Modeling | 필수 | 필수 | 필수 |
| Rigging | ==선택== | ==**필수**== | ==없음== |
| Surfacing | 필수 | 필수 | 필수 |
| Layout | — | — | ==**필수**== |

> [!note] 차이가 발생하는 이유
> - **Character의 Rigging 필수**: 캐릭터는 움직여야 하므로 반드시 리깅이 필요합니다.
> - **Background의 Rigging 없음**: 리깅이 필요한 요소는 별도 Prop으로 분리하고 Layout에서 참조합니다 ([[13 Asset Library Management]] 참조).
> - **Background의 Layout 필수**: 배경은 다수의 스태틱 메시를 조합하여 공간을 구성하므로, 배치 정보를 관리하는 Layout이 필수입니다.

### 1.2 Discipline 병렬 작업

> [!note] Discipline 간 독립성
> Discipline 디렉토리는 ==병렬 작업이 가능==합니다. Modeling과 Surfacing이 동시에 진행될 수 있으며, 각 Discipline은 독립된 Publish/Revision 이력을 가집니다.

---

## 2. Publish / Revision 분기

각 Discipline 디렉토리 아래에 `Publish/`와 `Revision/`이 분기됩니다. 두 디렉토리 모두 ==`v`(Version) 토큰 하나==로 관리합니다.

```
Discipline/
├── 작업파일.ma                ← 현재 작업 중인 DCC 씬 파일
├── Publish/v003/            ← 파이널라이즈(컨펌 완료)된 버전만 승격 (불변·가산)
│   └── 퍼블리시파일.fbx
└── Revision/v001/           ← 매 제출마다 v 증가 (전체 이력 보존)
    └── 퍼블리시파일.fbx
```

| 디렉토리 | 역할 | 특성 |
|---------|------|------|
| `Revision/` | ==리뷰에 제출된== 모든 파일 보관. 제출마다 `v`가 +1 | **전체 이력 보존** — 승인·리젝 무관하게 모두 존치 |
| `Publish/` | ==컨펌(파이널라이즈)된== 버전만 승격 보관 | **불변·가산** — 덮어쓰지 않고 버전별로 누적 |

> [!note] Publish 불변 원칙 — 왜 덮어쓰지 않는가
> 이전 설계에서는 같은 스코프 내 수정 시 `Publish/`를 덮어썼습니다. 이 방식에는 세 가지 실질적 위험이 있습니다.
>
> 1. **다운스트림 자동 전파** — `Surfacing/`이 참조 중인 `Modeling/Publish/`의 메시가 덮어쓰이면 UV가 깨집니다. 참조 중인 모든 Discipline에 즉시 영향을 미칩니다.
> 2. **롤백 불가** — 이전 승인본이 사라져 `Publish/`에서 복구할 수 없습니다.
> 3. **스켈레톤-애니메이션 호환성** — 특정 애니메이션을 위해 조정한 리그가 모든 씬에 전파되면, 다른 애니메이션에서 문제를 일으킵니다.
>
> **불변·가산** 구조는 승인된 버전이 영원히 존재하므로, 다운스트림 Discipline이 ==명시적으로 버전을 선택==할 수 있습니다. 컷별 참조 버전은 Weaver DB(CineWeaver)가 관리합니다.

> [!note] 작업 파일 위치
> 작업 파일(`.ma`, `.mb` 등)은 Discipline 디렉토리 ==루트==에 위치합니다. `Publish/`나 `Revision/` 안에 넣지 않습니다.

---

## 3. Version(`v`) 체계

### 3.1 단일 `v` 토큰

과거 `r`(Revision) 토큰은 ==폐기==되었습니다. 제출·승인 모두 ==`v` 하나==로 표기합니다.

`Revision/`에서 매 제출마다 `v`가 +1 증가하고, 컨펌(파이널라이즈)되면 ==같은 번호==로 `Publish/`에 승격됩니다.

```
Revision/v003/ → 파이널라이즈 → Publish/v003/  (같은 번호)
```

이 설계 덕분에 매핑 테이블이 필요 없습니다. `Publish/v003/`을 보면 출처 `Revision/v003/`을 즉시 찾을 수 있습니다.

### 3.2 형식: 소문자 `v` + 3자리

| 항목 | 규칙 |
|------|------|
| 형식 | ==소문자 `v`== + 3자리 숫자 |
| 시작 | ==`v001`== |
| 증가 단위 | ==+1==씩 증가 (`v001`, `v002`, `v003`, ...) |
| 상한 | 999 — 한 Discipline의 제출 상한. 실무상 충분 |

> [!note] 퍼블리시 파일명 스탬프 (`_v###`)
> `Publish/v###/` 안의 파일명 ==말미==에 폴더와 동일한 버전 토큰을 붙입니다 (예: `C0010_Ducky_v003.fbx`). ==VDS가 퍼브 시점에 자동 스탬프==하며, 폴더↔파일명 불일치는 VDS 검증 항목입니다. 예외: 렌더 드라이브 출력물은 파일명에 버전을 붙이지 않습니다 — 이미지 시퀀스는 말미에 프레임 번호가 오기 때문입니다 ([[17 Render Guide]]).

> [!note] major.minor 인코딩 폐기 — 왜 3자리인가
> 이전 설계(4자리 `v0030`)는 마이너 자릿수로 base(`v0030`)와 컷 전용 패치(`v0031`)를 ==번호에 인코딩==했습니다. 이제 어떤 컷이 어떤 버전을 참조하는지(base vs 컷 핀)는 ==Weaver DB(CineWeaver)가 관리==하므로, 번호에 의미를 실을 필요가 없습니다. 순수 순번으로 단순화하여 3자리 `v001`을 사용합니다.

### 3.3 base 버전 vs 컷 핀 — DB가 관리

Publish에 여러 버전이 공존할 때, 어떤 버전을 참조할지의 원칙입니다.

| 원칙 | 내용 |
|------|------|
| ==기본 참조== | 일반적으로 ==가장 높은 `v`==(최신 파이널)를 참조합니다 |
| ==컷 핀== | 특정 컷만 다른 버전에 고정해야 하면, ==Weaver DB(CineWeaver)가 컷별 참조 버전을 관리==합니다. 번호 자체는 순번이며 base/patch 구분을 담지 않습니다 |
| ==불변·가산== | 이전 버전이 사라지지 않으므로, 컷별 버전 핀과 롤백이 안전합니다 |

> [!note] 번호는 순번, 의미는 DB
> 이전 설계는 번호(마이너 자릿수)만으로 base/patch를 읽었습니다. 새 모델은 그 판단을 ==Weaver 플랫폼(DB)==으로 옮깁니다. 파일시스템은 "몇 번째 제출/파이널인가"만, "어느 컷이 무엇을 쓰는가"는 DB가 답합니다.

> [!note] 파이널 = 최신 Publish (상태 접미사 없음)
> `_Fin`/`_Pin` 같은 상태 표기는 사용하지 않습니다. ==Publish의 최대 `v`가 곧 파이널==입니다. 이전 버전(예: `v002`)이 더 낫다고 판단되면 그 내용을 ==새 번호로 재퍼브==(`Revision/v004` 제출 → `Publish/v004` 승격)하여 최신으로 만듭니다 — 삭제·이름변경 없는 append-only 롤백.
> 재퍼브의 ==출처(예: v004 = v002 재퍼브)== 등 과정 정보는 ==Weaver(DB)가 관리==합니다. 파일은 결과물만 담습니다 — 과정을 파일(명)에 싣지 않습니다.

### 3.4 파일시스템에서 읽히는 정보

> [!note] 파일시스템만으로 알 수 있는 것
>
> | 질문 | 확인 방법 |
> |------|----------|
> | 총 제출(이터레이션) 수 | `Revision/` 항목 수 |
> | 총 파이널(승인) 수 | `Publish/` 항목 수 |
> | 현재 기본 버전 | 가장 높은 `Publish/v` |
> | 컷별 참조 버전 | Weaver DB(CineWeaver) |

### 3.5 `v`를 소문자로 쓰는 이유

> [!note] 소문자 사용 근거
> `v003`은 콘텐츠 이름이 아닌 ==메타데이터==입니다. PascalCase 콘텐츠 디렉토리(`Modeling/`, `Basic/`)와 시각적으로 즉시 구분하기 위해 소문자를 사용합니다.

---

## ★ 페르소나 워크스루: 대현의 캐릭터 에셋

> [!example]- 전체 시나리오 펼치기
>
> **등장인물:** 모델러 A, 리거 B, 라이터 C, 슈퍼바이저 D
>
> ---
>
> **① 모델링 — Modeling Discipline**
>
> 모델러 A가 대현 캐릭터의 Suit 모델링을 시작합니다.
>
> | 단계 | Revision | Publish | 설명 |
> |------|----------|---------|------|
> | 최초 제출 | `v001/` | — | A가 첫 모델을 제출 |
> | 리젝 → 수정 | `v002/` | — | D가 피드백, A가 수정 재제출 |
> | 파이널라이즈 | — | `v002/` | D가 승인 → VDS가 `Publish/v002/` 생성 |
>
> ```
> Modeling/
> ├── MDL_WEVR_CHR_Daehyeon_Suit.ma
> ├── Publish/v002/SM_WEVR_CHR_Daehyeon_Suit.fbx
> └── Revision/
>     ├── v001/SM_WEVR_CHR_Daehyeon_Suit.fbx  ← 리젝
>     └── v002/SM_WEVR_CHR_Daehyeon_Suit.fbx  ← 파이널 → Publish/v002
> ```
>
> ---
>
> **② 리깅 — Rigging Discipline (병렬 작업 가능)**
>
> 리거 B가 `Modeling/Publish/v002/`의 메시를 기반으로 리깅을 시작합니다.
>
> | 단계 | Revision | Publish | 설명 |
> |------|----------|---------|------|
> | 최초 제출 | `v001/` | — | B가 첫 리그를 제출 |
> | 파이널라이즈 | — | `v001/` | 전체 리그 OK |
>
> ---
>
> **③ 특정 컷 이슈 발생 — 컷 핀 (DB가 관리)**
>
> 라이터 C가 C0010(댄스 씬)을 렌더 중 대현의 어깨 웨이트가 부자연스러운 것을 발견합니다.
>
> - 슈퍼바이저 D: "이건 댄스 동작에서만 문제야, 다른 씬에는 영향 주지 마"
> - 리거 B → 댄스 전용으로 웨이트 조정, `v002`로 제출 → 파이널 → `Publish/v002/` 생성
> - ==번호로 "패치"임을 표시하지 않습니다.== 대신 **Weaver DB가 C0010만 `v002`에 핀**하고, 다른 씬은 계속 `v001`을 참조하도록 관리합니다.
>
> ```
> Rigging/
> ├── Publish/
> │   ├── v001/SK_WEVR_CHR_Daehyeon_Suit.fbx  ← 다른 씬 (DB 기본 참조)
> │   └── v002/SK_WEVR_CHR_Daehyeon_Suit.fbx  ← C0010 댄스 (DB가 이 컷만 핀)
> └── Revision/
>     ├── v001/  ← 파이널 → Publish/v001
>     └── v002/  ← 파이널 → Publish/v002
> ```
>
> - 다른 씬의 CineWeaver → `v001` 참조 (DB 기본)
> - C0010의 CineWeaver → `v002`로 고정 (DB 핀)
> - ==`v001`이 덮어쓰이지 않으므로==, 다른 씬에 영향 없음
>
> ---
>
> **④ 전면 업그레이드**
>
> 프로덕션 중반, 슈퍼바이저 D가 리그 전반의 업그레이드를 결정합니다.
>
> - 리거 B → `v003`으로 전면 리워크 제출
> - 리젝 → `v004` 재제출 → 파이널 → `Publish/v004/` 생성
> - ==모든 씬==의 기본 참조를 `v004`로 전환 (DB 기본 갱신). C0010 핀은 필요 시 유지/해제
> - 기존 `v001`, `v002`는 삭제하지 않고 이력 보존
>
> **최종 상태:**
> ```
> Rigging/
> ├── Publish/
> │   ├── v001/  ← 아카이브 (구 기본)
> │   ├── v002/  ← 아카이브 (C0010 핀)
> │   └── v004/  ← 현재 기본 버전
> └── Revision/
>     ├── v001/  ← 파이널 → v001
>     ├── v002/  ← 파이널 → v002
>     ├── v003/  ← 리젝
>     └── v004/  ← 파이널 → v004
> ```

---

## 4. 작업 파일 규칙

| 규칙 | 설명 |
|------|------|
| 프리픽스 필수 | `MDL_`, `RIG_`, `SUR_`, `LAY_`, `ANI_`, `MC_` |
| 버전 미포함 | 작업 파일명에 버전 번호를 넣지 않음. 버전은 디렉토리가 관리 |
| 위치 | Discipline 디렉토리 루트 |
| 형식 | `Prefix_PROJECTCODE_CATEGORY_AssetName_Variation.ext` |

> [!note] `ANI_`·`MC_`는 최상위 디시플린 대역의 프리픽스입니다
> `MDL_`·`RIG_`·`SUR_`·`LAY_`는 ==에셋 디시플린==의 작업 파일 프리픽스이며, 위의 「형식」 행을 그대로 따릅니다. 반면 `ANI_`(애니메이션)·`MC_`(모션캡쳐)는 ==최상위 디시플린== 대역에 속하므로 파일명이 ==시네마틱 에셋 파일명 형식==(`Prefix_PROJECTCODE_{콘텐츠 식별 구간}_S_C_...`)을 따릅니다 ([[StyleGuide/FileRules/01 Common Rules]]). 상세는 [[FileRules/DCCSource/04 Animation]]·[[FileRules/DCCSource/05 MotionCapture]]를 참조하세요.

> [!question] 확정 예정 — 모션캡쳐 작업 파일 프리픽스
> 애니메이션은 작업 파일(`ANI_`, `.ma`)과 퍼블리시 산출물(`AS_`, `.abc`·`.fbx`)의 프리픽스가 ==분리==되어 있습니다. 그러나 모션캡쳐는 현재 ==`MC_`가 퍼블리시 산출물에만 정의==되어 있습니다. 모캡 클린업 DCC 씬 같은 ==작업 파일에도 `MC_`를 쓰는지, 별도 프리픽스를 두는지== 미정입니다.

> [!example]- 예시
> ```
> Modeling/
> ├── MDL_WEVR_CHR_Daehyeon_Suit.ma         ← 작업 파일 (여기)
> ├── Publish/
> │   ├── v003/SM_WEVR_CHR_Daehyeon_Suit.fbx  ← 최초 승인본
> │   └── v005/SM_WEVR_CHR_Daehyeon_Suit.fbx  ← 현재 기본 버전
> └── Revision/
>     ├── v001/SM_WEVR_CHR_Daehyeon_Suit.fbx  ← 리젝
>     ├── v002/SM_WEVR_CHR_Daehyeon_Suit.fbx  ← 리젝
>     ├── v003/SM_WEVR_CHR_Daehyeon_Suit.fbx  ← 파이널 → v003
>     ├── v004/SM_WEVR_CHR_Daehyeon_Suit.fbx  ← 리젝
>     └── v005/SM_WEVR_CHR_Daehyeon_Suit.fbx  ← 파이널 → v005
> ```
