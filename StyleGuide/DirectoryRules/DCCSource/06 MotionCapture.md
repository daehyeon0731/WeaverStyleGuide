---
tags: [style-guide, directory, dcc, motioncapture]
aliases: ["DCC 모션캡쳐 구조", "MotionCapture"]
roles: [animator]
---

# 🕺 DCC 모션캡쳐 구조

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 애니메이터, 모캡 테크니컬 아티스트
> **내용:** DCC 작업 환경에서의 모션캡쳐 디렉토리 구조 (시리즈·캠페인), 퍼블리시 계층 결정 규칙
> **전제:** [[StyleGuide/DirectoryRules/01 Common Rules]]와 [[StyleGuide/DirectoryRules/DCCSource/01 Common Rules]]의 공통 규칙을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/DirectoryRules/01 Common Rules]] — 디렉토리 공통 명명 규칙
> - [[DirectoryRules/DCCSource/01 Common Rules]] — DCC 디렉토리 공통 규칙 (Publish/Revision, 버전 체계)
> - [[DirectoryRules/DCCSource/05 Animation]] — DCC 애니메이션 구조 (퍼블리시 계층 규칙 공유)
> - [[FileRules/DCCSource/05 MotionCapture]] — DCC 모션캡쳐 파일 명명 규칙
> - [[DirectoryRules/WeaverCinematic/01 Campaign]] — 캠페인 콘텐츠 디렉토리 규칙
> - [[Animation Pipeline]] — 애니메이션 파이프라인 (취득 방식: 키/모캡)

---

## 1. MotionCapture 루트

DCC 서버에서 모션캡쳐는 ==`{프로젝트}Cinematic/MotionCapture/`==에 놓입니다. DCC·UE 모두 ==루트는 `{프로젝트}Cinematic/`로 통일==하며, 그 아래에서 ==DCC는 디시플린 축==으로 분기합니다 — `MotionCapture/`는 `Animation/`·`Sound/`와 형제입니다. 시네마틱 계층(캠페인·콘텐츠·씬·컷)은 그 아래에 놓입니다.

```
WeaverCinematic/             ← DCC·UE 공통 루트 (루트는 통일)
├── Animation/               ← 그 아래 DCC는 디시플린 축으로 분기
├── MotionCapture/           ← 이 문서
└── Sound/
```

> [!note] 최상위 구분자
> `MotionCapture/` 바로 아래 계층이 `EP##`로 시작하면 시리즈, PascalCase 캠페인 코드네임으로 시작하면 캠페인입니다.

> [!warning] UE 프로젝트에는 `MotionCapture/`가 존재하지 않습니다
> UE 프로젝트에는 ==시네마틱·에셋 2종만== 존재합니다. `MotionCapture/`·`Sound/` 디렉토리는 UE에 ==생기지 않습니다==.
> 모캡 데이터가 시네마틱에 쓰이면 ==DCC에서 정리를 거쳐 애니메이션으로 반입==됩니다. 즉 UE가 보는 것은 언제나 애니메이션이며, 모션캡쳐는 DCC 안에서 끝나는 취득 단계입니다.

---

## 2. 퍼블리시 계층 = 적용 범위

> [!quote] 원칙
> ==퍼블리시 계층은 데이터의 적용 범위가 결정한다.==

| 적용 범위 | DCC 경로 |
|-----------|----------|
| 씬 전체에 적용 | `{프로젝트}Cinematic/MotionCapture/{콘텐츠 식별 구간}/{S##}/Publish\|Revision/v###/` |
| 컷에만 적용 | `{프로젝트}Cinematic/MotionCapture/{콘텐츠 식별 구간}/{S##}/{C####}/Publish\|Revision/v###/` |

이는 [[DirectoryRules/DCCSource/05 Animation]]의 `Animation/`과 ==동일 규칙==입니다. 두 디시플린은 같은 정체성 트리(캠페인 계층)를 공유하며, 퍼블리시 계층을 정하는 판단 기준도 같습니다.

> [!note] 컷 하위에 디시플린 폴더를 다시 만들지 않습니다
> DCC에서는 디시플린(`MotionCapture/`)이 이미 루트 바로 아래 축에 있으므로 ==씬·컷 아래에 `Publish`/`Revision`이 직접 붙습니다==. `C0010/MotionCapture/Publish/`처럼 컷 아래에 디시플린 이름을 반복하지 않습니다 ([[StyleGuide/DirectoryRules/01 Common Rules]] §8 — 하위 디렉토리는 상위 디렉토리의 이름을 재사용하지 않습니다).

> [!note] 적용 범위는 촬영 시 재생한 음원 구간이 결정합니다
> 모션캡쳐는 음원을 재생하며 실연을 촬영합니다. ==촬영 시 재생한 음원 구간이 곧 데이터의 적용 범위==입니다 — 씬 전체 음원을 틀고 이어서 촬영한 테이크는 씬 범위, 특정 컷 구간만 재생하고 촬영한 테이크는 컷 범위입니다.

---

## 3. 시리즈 구조

시리즈의 콘텐츠 식별 구간은 ==`EP07` 1토큰==입니다.

```
WeaverCinematic/
└── MotionCapture/
    └── EP07/
        └── S08/
            ├── Publish/v003/                                        ← 씬 범위
            │   └── MC_EP07_S08_WEVR_CHR_Daehyeon_v003.fbx
            ├── Revision/v001/
            └── C0010/                                               ← 컷 범위
                ├── Publish/v003/
                │   └── MC_EP07_S08_C0010_WEVR_CHR_Daehyeon_v003.fbx
                └── Revision/v001/
```

---

## 4. 캠페인 구조

캠페인의 콘텐츠 식별 구간은 ==`{캠페인}/{카테고리}/{CT##}` 3계층==입니다. 계층 규칙은 [[DirectoryRules/WeaverCinematic/01 Campaign]]을 따릅니다.

```
WeaverCinematic/
└── MotionCapture/
    └── PreDebut/                                                            ← 캠페인 코드네임
        └── ShortForm/                                                       ← 콘텐츠 카테고리 (풀네임)
            └── CT01/                                                        ← 콘텐츠 번호 (CT##)
                └── S01/
                    ├── Publish/v003/                                        ← 씬 범위
                    │   └── MC_PreDebut_SHF_CT01_S01_WEVR_CHR_Daehyeon_v003.fbx
                    ├── Revision/v001/
                    └── C0010/                                               ← 컷 범위
                        ├── Publish/v003/
                        │   └── MC_PreDebut_SHF_CT01_S01_C0010_WEVR_CHR_Daehyeon_v003.fbx
                        └── Revision/v001/
```

콘텐츠 번호(`CT##`) 규칙은 [[DirectoryRules/WeaverCinematic/01 Campaign#3.3 콘텐츠 번호|Campaign 3.3절]], 카테고리 약자 16종은 [[DirectoryRules/WeaverCinematic/01 Campaign#3.2 콘텐츠 카테고리|Campaign 3.2절]]을 참조합니다.

---

## 5. Publish 내용물

`Publish/v###/`에는 ==OK 테이크 또는 1차 클린업을 마친 데이터==를 둡니다. 촬영 현장에서 나온 모든 테이크가 아니라, 채택되었거나 최소한의 정리를 마친 데이터만 승격됩니다.

`Publish`/`Revision` 분기와 버전(`v###`) 체계 자체는 [[DirectoryRules/DCCSource/01 Common Rules]]와 동일합니다.

> [!quote] 테이크는 `Revision`, 채택본은 `Publish`
> ==촬영 테이크마다 `Revision/v###/`가 하나씩 쌓이고, 채택된 테이크가 `Publish/v###/`로 승격==됩니다. 테이크 번호를 위한 ==별도 계층을 만들지 않습니다== — 볼트의 단일 버전 모델이 그대로 테이크 관리 수단이 됩니다.
>
> 렌더링 드라이브와 ==선정·승격 흐름과 단일 버전 모델을 공유==합니다 — "제출 버전을 리뷰 → VDS가 슈퍼바이저에게 제출 → 승인 시 `Publish/` 생성"([[12 Server Management#3.5 렌더링 드라이브 (Rendering Drive)|12 §3.5]]). 두 도메인 모두 테이크 계층을 두지 않습니다. 근거 → [[Motion Capture Pipeline]] §2.1

> [!quote] 타겟 캐릭터는 촬영 시점에 확정됩니다
> ==모캡 데이터는 촬영 단계에서 이미 캐릭터 라벨링이 끝나 있습니다.== 따라서 `Publish`·`Revision` 어느 쪽이든, 리타겟 수행 여부와 무관하게 ==데이터의 타겟 캐릭터가 정해져 있습니다==.
>
> 이 때문에 리타겟 전 로우 데이터에도 파일명에 `CHR_{캐릭터명}`을 쓸 수 있습니다 — 공정 중간에 파일명이 바뀌지 않습니다 ([[FileRules/DCCSource/05 MotionCapture]]).

> [!success] 다인 동시 촬영 — 액터 분리 규칙 (확정)
> 촬영은 주로 1인이지만 가끔 다인 동시 촬영이 발생합니다. 이때도 ==대상별로 파일이 나뉘므로== 캐릭터 이름이 ==자연 구분자== 역할을 합니다 — ==별도의 액터 구분 토큰을 두지 않습니다==.
>
> 모캡은 풀바디 데이터이므로 파일명은 대상 이름(`CHR_{캐릭터명}`·`PRP_{프랍명}`)에서 끝납니다. 명명 정본 → [[FileRules/DCCSource/05 MotionCapture#3. 적용 범위별 파일명|05 MotionCapture 3절]] · 상세 → [[Motion Capture Pipeline]] §1.3

> [!note] 리타겟 도구는 디렉토리 구조에 영향을 주지 않습니다
> 원본 로우 데이터의 리타겟은 ==Maya 또는 언리얼 엔진 중 하나==에서 수행하지만, 어느 쪽이든 ==디렉토리·명명·버전 체계는 동일==합니다. 언리얼에서 리타겟할 때 쓰는 `RTG_`·`IK_`·`MNSK_`는 모캡 데이터가 아니라 ==리타겟 설정 리그==이며 `Asset/` 소속입니다. 상세 → [[Animation Pipeline]] §5.2

> [!note] 저장 대상은 로우 파일 그 자체입니다
> `Revision`·`Publish`에 놓이는 것은 가공된 파생물이 아니라 ==촬영에서 나온 로우 파일==입니다. 따라서 ==별도의 장비 원본 보관소를 두지 않습니다== — 원본이 곧 내용물입니다. 상세 → [[Motion Capture Pipeline]] §2.3

> [!success] 확장자 `.fbx` 단일 · 캘리브레이션은 비저장 (확정)
> 퍼블리시 확장자는 ==`.fbx` 하나==입니다. 캡처 시스템의 ==캘리브레이션 산출물은 서버에 남기지 않습니다== — 모든 테이크가 촬영 전후로 ==T-pose를 포함==하므로 리타겟 기준을 테이크 자체가 갖기 때문입니다.
>
> 결과적으로 `MotionCapture/` 트리에는 ==촬영 세션 단위의 부속물이 존재하지 않습니다== — 테이크 파일만 있습니다. 상세 → [[Motion Capture Pipeline]] §1.4

---

## 6. 확정 예정 항목

> [!success] 페이셜 — 캐릭터 이름 뒤 `_Facial` 서픽스 (확정)
> 페이셜 데이터는 ==모캡 로우 데이터와 동위==입니다. 별도 디시플린이나 별도 트리를 만들지 않고 ==같은 `Publish`/`Revision` 폴더에 바디와 나란히== 놓입니다.
>
> 파일명은 ==캐릭터 이름 뒤에 `_Facial` 서픽스==를 붙여 구분합니다 — ==서픽스가 없으면 곧 풀바디==입니다.
> ```
> MC_PreDebut_SHF_CT01_S01_WEVR_CHR_Daehyeon_v003.fbx        ← 바디(풀바디)
> MC_PreDebut_SHF_CT01_S01_WEVR_CHR_Daehyeon_Facial_v003.fbx   ← 페이셜
> ```
> 구분자가 없으면 두 파일명이 ==완전히 동일==해져 같은 폴더에 놓을 수 없습니다. [[DirectoryRules/WeaverCinematic/01 Campaign#캠페인 토큰의 사용처|01 Campaign]]의 "토큰 생략 = 충돌 보장"과 같은 유형이며, `_Facial`가 이를 차단합니다.
>
> 명명 정본 → [[FileRules/DCCSource/05 MotionCapture#3. 적용 범위별 파일명|05 MotionCapture 3절]]

> [!note] 핑거는 별도 수록하지 않습니다
> 핑거 데이터를 별도 장치로 분리 수록하지 않으므로 ==핑거 전용 서픽스가 없습니다==. 모캡의 계통은 ==바디(풀바디)와 페이셜 둘==이며, 서픽스는 `_Facial` 하나뿐입니다.

> [!success] 바디·페이셜 합류는 `MotionCapture/` 대역입니다 (확정)
> 별도 수록한 바디와 페이셜을 하나로 합치는 작업은 ==`MotionCapture/` 디시플린 안에서== 이뤄집니다. `Animation/`으로 반입된 뒤가 아닙니다.
>
> 두 파일은 ==타임코드로 동기==되어 있으므로([[Motion Capture Pipeline]] §3.1) 합류의 기준이 데이터 자체에 있습니다. 시네마틱이 받는 것은 언제나 ==합류가 끝난 상태==입니다.
