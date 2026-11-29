---
tags: [style-guide, directory, file, dcc, animation]
aliases: ["DCC 애니메이션 구조"]
roles: [animator]
---

# 🎬 DCC 애니메이션 구조

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 애니메이터
> **내용:** DCC 작업 환경에서의 애니메이션 디렉토리 구조 (시리즈·캠페인)
> **전제:** [[StyleGuide/DirectoryRules/01 Common Rules]]와 [[StyleGuide/FileRules/01 Common Rules]]의 공통 규칙을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/DirectoryRules/01 Common Rules]] — 디렉토리 공통 명명 규칙
> - [[DirectoryRules/DCCSource/01 Common Rules]] — DCC 디렉토리 공통 규칙
> - [[DirectoryRules/DCCSource/06 MotionCapture]] — DCC 모션캡쳐 디렉토리 구조
> - [[StyleGuide/FileRules/01 Common Rules]] — 파일 공통 명명 규칙
> - [[DirectoryRules/WeaverCinematic/01 Campaign]] — 캠페인 콘텐츠 디렉토리 규칙
> - [[DirectoryRules/UnrealEngine/05 Cinematic]] — 언리얼 엔진 시네마틱 구조
> - [[Cinematic Structure]] — 시네마틱 규칙
> - [[FileRules/DCCSource/04 Animation]] — DCC 애니메이션 파일 명명 규칙

---

## 1. Animation/ 루트

DCC와 UE는 ==모두 `WeaverCinematic/` 루트로 시작==합니다. 루트는 통일하되 그 아래 축만 분기합니다 — ==DCC는 디시플린 축==(`Animation`·`MotionCapture`·`Sound`)으로, UE는 콘텐츠/에셋 축으로 갈라집니다. 따라서 시네마틱 애니메이션은 ==`WeaverCinematic/Animation/` 디렉토리==에 저장되며, 그 아래에 시리즈(`EP##/`)와 캠페인(코드네임) 계층이 옵니다.

```
WeaverCinematic/                 ← DCC·UE 공통 루트
├── Animation/                   ← 디시플린 축 (DCC)
│   ├── EP07/                    ← 시리즈 (에피소드 접두)
│   │   └── S08/C0010/
│   └── PreDebut/                ← 캠페인 (코드네임)
│       └── ShortForm/CT01/S01/C0010/
├── MotionCapture/               ← 같은 계층 원리 (2절)
└── Sound/                       ← 컷 WAV, 평면 배치 (5절)
```

`MotionCapture/`는 [[DirectoryRules/DCCSource/06 MotionCapture]], `Sound/`는 이 문서 5절에서 다룹니다.

> [!note] `WeaverCinematic/` 루트는 DCC와 UE가 공유합니다
> DCC와 UE는 ==모두 `WeaverCinematic/` 루트로 시작==합니다. 다만 그 아래 축이 다릅니다 — DCC는 ==디시플린 축==(`Animation`·`MotionCapture`·`Sound`)으로, UE는 ==콘텐츠/에셋 축==으로 갈라집니다. "루트는 통일, 하위 축만 분기"가 원칙입니다. UE 측 경로(`Content/WeaverCinematic/`)는 [[DirectoryRules/UnrealEngine/05 Cinematic]]을 참조하세요.

> [!note] 최상위 구분자
> `Animation/` 바로 아래에서 `EP##`로 시작하면 시리즈, PascalCase 캠페인 코드네임으로 시작하면 캠페인입니다.

---

## 2. 퍼블리시 계층 = 적용 범위

> [!quote] 원칙
> ==퍼블리시 계층은 데이터의 적용 범위가 결정한다.==

DCC는 디시플린이 축의 최상위이므로, ==씬·컷 아래에 `Publish/`·`Revision/`이 직접 붙습니다.== 어느 계층에 붙는지는 그 데이터가 ==어디까지 적용되는가==로 판정합니다.

| 적용 범위 | DCC 경로 | 예시 |
|-----------|----------|------|
| ==씬 전체==에 적용 | `Animation/{캠페인}/{카테고리}/{CT##}/{S##}/Publish\|Revision/v###/` | `Animation/PreDebut/ShortForm/CT01/S01/Publish/v003/` |
| ==컷에만== 적용 | `Animation/{캠페인}/{카테고리}/{CT##}/{S##}/{C####}/Publish\|Revision/v###/` | `Animation/PreDebut/ShortForm/CT01/S01/C0010/Publish/v003/` |

- `Animation/`과 `MotionCapture/` 양쪽에 ==동일하게 적용==됩니다 ([[DirectoryRules/DCCSource/06 MotionCapture]]).
- 컷 폴더 하위의 `Animation/` 디시플린 폴더는 ==사라집니다==. 디시플린이 축의 최상위에 이미 존재하므로 컷 아래에서 이름을 반복하면 [[StyleGuide/DirectoryRules/01 Common Rules]] 8절(상위 디렉토리 이름 재사용 금지) 위반입니다.
- UE에서는 반대로 씬·컷 아래에 `Animation/` 디렉토리가 붙습니다. DCC는 ==Discipline 축==, UE는 ==에셋 타입 축==이기 때문입니다 ([[StyleGuide/DirectoryRules/01 Common Rules]] 2절, [[DirectoryRules/UnrealEngine/05 Cinematic]] 참조).

> [!note] UE `Animation/v###/`와의 번호 대응 (2026-10-20)
> UE에서 만든 컷 · 씬 애니메이션 버전(`C####/Animation/v###/`)은 ==같은 번호로 DCC `Revision/v###/`==에 들어가고, VDS를 거쳐 승격되면 ==`Publish/v###/`도 같은 번호==입니다. 작업자는 Publish에 쓰지 않으며, 번호는 승격으로 바뀌지 않습니다. UE 쪽은 작업 공간입니다 — [[DirectoryRules/UnrealEngine/05 Cinematic]] §4.

---

## 3. 시리즈 구조

```
WeaverCinematic/
└── Animation/
    └── EP07/
        └── S08/
            ├── Publish/v003/                    ← 씬 범위
            │   └── AS_WEVR_EP07_S08_CHR_Daehyeon_v003.abc
            ├── Revision/v001/
            │   └── AS_WEVR_EP07_S08_CHR_Daehyeon.abc
            └── C0010/                           ← 컷 범위
                ├── Publish/v003/
                │   └── AS_WEVR_EP07_S08_C0010_CHR_Daehyeon_v003.abc
                └── Revision/v001/
                    └── AS_WEVR_EP07_S08_C0010_CHR_Daehyeon.abc
```

---

## 4. 캠페인 구조

```
WeaverCinematic/
└── Animation/
    └── PreDebut/                                       ← 캠페인 코드네임
        └── ShortForm/                                  ← 콘텐츠 카테고리 (풀네임)
            └── CT01/                                   ← 콘텐츠 번호 (CT##)
                └── S01/
                    ├── Publish/v003/                   ← 씬 범위
                    │   └── AS_WEVR_PreDebut_SHF_CT01_S01_CHR_Daehyeon_v003.abc
                    ├── Revision/v001/
                    └── C0010/                          ← 컷 범위
                        ├── Publish/v003/
                        │   └── AS_WEVR_PreDebut_SHF_CT01_S01_C0010_CHR_Daehyeon_v003.abc
                        └── Revision/v001/
```

콘텐츠 번호(`CT##`) 규칙은 [[DirectoryRules/WeaverCinematic/01 Campaign#3.3 콘텐츠 번호|Campaign 3.3절]]을 참조합니다.

> [!note] 퍼블리시 폴더는 디시플린으로 나뉘지 않습니다
> 카메라 FBX·참조 MOV·캐릭터·프랍 캐시가 `Publish/v###/` ==한 폴더에 공존==합니다 ([[Pipeline Overview]] 참조). 컷(또는 씬) 단위 산출물은 종류를 가리지 않고 같은 버전 폴더에 모입니다 — 구분은 디렉토리가 아닌 ==파일 프리픽스==가 담당합니다.

> [!note] 제목은 Weaver DB가 관리
> 콘텐츠 디렉토리는 번호만 사용하며, 제목·공개일은 Weaver DB가 관리합니다. 상세는 [[DirectoryRules/WeaverCinematic/01 Campaign#5. 이름-코드 이원화 원칙|Campaign 5절]] 참조.

---

## 5. 컷 WAV는 Sound 디렉토리 소관

컷 WAV는 `Animation/` 트리에 들어오지 않습니다. 최상위 ==`Sound/` 디렉토리 하위==에, 콘텐츠(`CT##`) 직속 ==평면 배치==됩니다.

```
WeaverCinematic/
└── Sound/                                              ← 디시플린 축, 컷 WAV 전담
    ├── PreDebut/ShortForm/CT01/                        ← 콘텐츠(CT##) 직속 평면 배치
    │   ├── Publish/v003/WEVR_PreDebut_SHF_CT01_S01_C0010.wav
    │   └── Revision/v001/WEVR_PreDebut_SHF_CT01_S01_C0010.wav
    └── EP07/
        ├── Publish/v003/WEVR_EP07_S08_C0010.wav
        └── Revision/v001/WEVR_EP07_S08_C0010.wav
```

> [!note] `Sound/`는 씬·컷 계층 대신 콘텐츠 직속 평면 배치를 씁니다
> 컷 WAV는 ==컷 목록을 정의하는 입력==이므로 컷 계층보다 ==먼저 존재==해야 합니다. 따라서 2절의 적용 범위 규칙(씬·컷 아래 `Publish`/`Revision` 중첩)을 그대로 따르지 않고, `Sound/`는 ==콘텐츠(`CT##`) 직속 평면 배치==를 유지합니다. 다만 `Revision`/`Publish` 계층 ==자체는 다른 디시플린과 동일하게 존재==하며 — 과거의 "Publish 없는 예외"는 폐기됩니다 — 평면 배치 하위에 그대로 붙습니다. "컷 존재 SSOT = 사운드 경로 스캔" 근거는 그대로 유지됩니다.

> [!warning] 사운드 재퍼블리시 = 빌드 차단 + 씬·컷 전체 재빌드
> 컷 WAV는 컷 목록을 정의하는 입력이므로, 이미 퍼블리시된 사운드를 ==재퍼블리시==하면 해당 콘텐츠의 ==빌드가 차단==되고 ==씬·컷 전체가 재빌드==됩니다. 부분 갱신이 아니라 전체 재빌드로만 반영됩니다.

> [!question] 확정 예정 — `Sound/` ↔ `MediaSource/` ↔ `EditSource/` 경계
> `Sound/`는 컷 WAV(빌드 입력) 전담으로 신설되었으나, `MediaSource/`·`EditSource/`와의 소관 경계는 ==미확정==입니다.

---

## 6. 파일 명명

| 프리픽스 | 시리즈 예시 | 캠페인 예시 | 확장자 |
|---------|-------------|---------------|--------|
| `ANI_` | `ANI_WEVR_EP07_S08_C0010_CHR_Daehyeon_Suit.ma` | `ANI_WEVR_PreDebut_SHF_CT01_S01_C0010_CHR_Daehyeon.ma` | `.ma` |
| `AS_` | `AS_WEVR_EP07_S08_C0010_CHR_Daehyeon_Suit.abc` | `AS_WEVR_PreDebut_SHF_CT01_S01_C0010_CHR_Daehyeon_v003.abc` | `.abc` |
| `AS_` | `AS_WEVR_EP07_S08_C0010_CAM.fbx` | `AS_WEVR_PreDebut_SHF_CT01_S01_C0010_CAM_v003.fbx` | `.fbx` |

> [!note] 시네마틱 에셋 파일명 형식
> 애니메이션은 특정 씬·컷에 종속되므로 ==콘텐츠 식별자 토큰이 Prefix 바로 뒤==에 위치합니다. 시리즈는 `EP07` 단일 토큰, 캠페인은 ==`{캠페인토큰}_{CAT}_CT##` 세 토큰==(캠페인·카테고리 약자·콘텐츠 번호)이 들어갑니다 — 캠페인 토큰은 생략하지 않습니다.
>
> 파일명 전체 규칙은 [[FileRules/DCCSource/04 Animation]]과 [[StyleGuide/FileRules/01 Common Rules]]을 참조하세요.

> [!note] 씬 범위 파일명은 컷 토큰을 생략합니다
> 위 표는 모두 ==컷 범위== 예시입니다. 씬 범위(`.../S01/Publish/v###/`)에 놓이는 파일은 ==경로에 컷 계층이 없으므로 파일명에도 컷 토큰이 없습니다== — `AS_WEVR_PreDebut_SHF_CT01_S01_CHR_Daehyeon_v003.abc`, `AS_WEVR_EP07_S08_CHR_Daehyeon_v003.abc`. 상세는 [[FileRules/DCCSource/04 Animation]] 참조.

> [!note] 작업 파일과 버전
> 작업 파일은 버전을 파일명에 포함하지 않습니다. 버전은 디렉토리 구조(`Publish/v003/`, `Revision/v001/`)가 관리합니다. 퍼블리시 파일명 말미의 `_v###`는 폴더와 동일한 토큰을 VDS가 자동 스탬프한 것입니다 ([[StyleGuide/DirectoryRules/DCCSource/01 Common Rules|DCC 공통 규칙]] 참조).
