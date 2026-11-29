---
tags: [style-guide, file, dcc, motioncapture]
aliases: ["DCC 모션캡쳐 파일 규칙"]
roles: [animator]
---

# 🕺 DCC 모션캡쳐 파일 명명 규칙

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 애니메이터, 모캡 테크니컬 아티스트
> **내용:** DCC 작업 환경에서의 모션캡쳐 파일명 규칙 (시리즈·캠페인), 적용 범위별 토큰 구성
> **전제:** [[StyleGuide/FileRules/01 Common Rules]]의 공통 규칙을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/FileRules/01 Common Rules]] — 파일 공통 명명 규칙 (시네마틱 에셋 파일명 형식 포함)
> - [[09 Asset Naming]] — 프리픽스/서픽스 리스트
> - [[14 Media Rules]] — 미디어 파일 규칙
> - [[DirectoryRules/DCCSource/06 MotionCapture]] — DCC 모션캡쳐 디렉토리 구조
> - [[Motion Capture Pipeline]] — 촬영·저장·시네마틱 전환 매뉴얼 (파이프라인 정본)
> - [[FileRules/DCCSource/04 Animation]] — DCC 애니메이션 파일 명명 규칙
> - [[DirectoryRules/WeaverCinematic/01 Campaign]] — 캠페인 콘텐츠 규칙

---

## 1. 시네마틱 에셋 파일명 형식

모션캡쳐 데이터는 특정 씬·컷에 종속되므로 ==시네마틱 에셋 파일명 형식==을 따릅니다. 시리즈와 캠페인은 ==콘텐츠 식별 구간만 다릅니다== — 시리즈는 ==1토큰==(`EP##`), 캠페인은 ==3토큰==(`{캠페인토큰}_{카테고리약자}_{CT##}`)입니다.

### 시리즈 (에피소드 기반)

```
MC_EPXX_SXX[_CXXXX]_PROJECTCODE_ASSETCATEGORY_AssetName_v###.ext
```

### 캠페인 (코드네임 기반)

```
MC_{캠페인토큰}_{카테고리약자}_CTXX_SXX[_CXXXX]_PROJECTCODE_ASSETCATEGORY_AssetName_v###.ext
```

`[_CXXXX]`는 ==컷 범위일 때만== 들어갑니다 — 씬 범위 데이터에는 컷 토큰이 없습니다 (§3).

캠페인 토큰은 ==생략하지 않습니다== ([[DirectoryRules/WeaverCinematic/01 Campaign#캠페인 토큰의 사용처|Campaign 3.1절]]). 콘텐츠 카테고리 약자 16종은 [[DirectoryRules/WeaverCinematic/01 Campaign#3.2 콘텐츠 카테고리|Campaign 3.2절]]을 참조하세요.

---

## 2. 접두 `MC_`

모션캡쳐 데이터의 프리픽스는 ==`MC_`==입니다.

> [!note] 접두 충돌 없음
> [[09 Asset Naming]]·[[14 Media Rules]]의 ==접두 전량과 대조 완료==했으며, `MC_`는 어느 것과도 충돌하지 않습니다. 근접군(`M_`·`MI_`·`MM_`·`MF_`·`MPC_`·`ML_`·`FMS_`·`MP_`·`MT_`·`MPL_`·`MSEQ_`·`MNSK_`)과도 전부 상이합니다.

---

## 3. 적용 범위별 파일명

파일명의 토큰 구성은 ==퍼블리시 계층(적용 범위)을 그대로 따릅니다==. 경로에 컷 계층이 있으면 파일명에도 컷 토큰이 들어가고, 없으면 들어가지 않습니다.

| 적용 범위 | 예시 |
|-----------|------|
| 캠페인 씬 범위 | `MC_PreDebut_SHF_CT01_S01_WEVR_CHR_Daehyeon_v003.fbx` |
| 캠페인 컷 범위 | `MC_PreDebut_SHF_CT01_S01_C0010_WEVR_CHR_Daehyeon_v003.fbx` |
| 시리즈 씬 범위 | `MC_EP07_S08_WEVR_CHR_Daehyeon_v003.fbx` |
| 프랍 (캠페인 씬 범위) | `MC_PreDebut_SHF_CT01_S01_WEVR_PRP_Chair_v003.fbx` |
| ==페이셜== (캠페인 씬 범위) | `MC_PreDebut_SHF_CT01_S01_WEVR_CHR_Daehyeon_Facial_v003.fbx` |

> [!quote] 풀바디는 대상 이름에서 끝나고, 페이셜만 서픽스를 붙입니다
> 모캡의 기본 산출은 ==풀바디==이므로 캐릭터는 `CHR_{캐릭터명}`, 프랍은 `PRP_{프랍명}`에서 ==멈춥니다==. ==페이셜은 캐릭터 이름 뒤에 `_Facial` 서픽스==를 붙여 구분합니다.
>
> | 데이터 | 파일명 | 비고 |
> |--------|--------|------|
> | 바디 (풀바디) | `..._WEVR_CHR_Daehyeon_v003.fbx` | ==서픽스 없음이 곧 풀바디== |
> | 페이셜 | `..._WEVR_CHR_Daehyeon_Facial_v003.fbx` | 캐릭터 이름 뒤 `_Facial` |
> | 프랍 | `..._WEVR_PRP_Chair_v003.fbx` | 프랍 이름에서 종료 |
>
> 페이셜은 ==바디와 별개 장치로 수록==되어 별도 파일로 나오므로([[Motion Capture Pipeline]] §3.1), 구분자가 없으면 두 파일의 이름이 ==완전히 동일==해집니다. `_Facial`가 그 충돌을 차단합니다.
>
> [!note] `Facial`은 부위가 아니라 캡처 계통입니다
> 볼트의 `BodyPart` 어휘(`Fullbody`·`Face` 등 — [[09 Asset Naming]]의 `SK_`·`GEOC_`·`T_` 자리)는 ==메시의 물리적 부위==를 가리킵니다. 모캡의 `_Facial`은 ==어느 캡처 계통에서 나온 데이터인가==를 가리키므로 다른 축입니다.
>
> 그래서 부위명 `Face`가 아니라 ==계통명 `Facial`==을 씁니다. 두 어휘가 파일명 안에서 혼동되지 않도록 하기 위함입니다.

> [!note] 핑거는 별도 수록하지 않습니다
> 핑거 데이터를 별도 장치로 분리 수록하지 않으므로 ==핑거 전용 서픽스가 없습니다==. 모캡의 서픽스는 `_Facial` 하나뿐이며, 그 외에는 서픽스 없이 풀바디입니다.

> [!note] 배리에이션 구분은 붙이지 않습니다
> [[FileRules/DCCSource/04 Animation|애니메이션]]의 프랍이 ==배리에이션 구분==을 갖는 것과 달리, 모캡은 붙이지 않습니다. ==퍼포먼스 취득==이지 에셋 배리에이션 관리가 아니기 때문입니다.
>
> 다인 동시 촬영에서도 ==대상별로 파일이 나뉘므로== 캐릭터 이름이 자연히 구분자 역할을 합니다 — 별도 액터 토큰은 두지 않습니다.

> [!note] 씬 범위는 컷 토큰을 생략합니다
> 경로↔파일명 1:1 대응 원칙([[DirectoryRules/WeaverCinematic/01 Campaign#4.1 경로↔파일명 1:1 대응|Campaign 4.1절]])에 따라, ==경로에 컷 계층이 없으면 파일명에도 컷 토큰이 없습니다==.
> 이는 [[DirectoryRules/WeaverCinematic/01 Campaign#5.2 전 산출물 풀 인코딩 — 최소 토큰 완화 폐지|Campaign 5.2절]] "전 산출물 풀 인코딩"의 ==위반이 아닙니다== — 풀 인코딩은 "경로 계층 전부를 파일명에 담는다"는 뜻이며, 없는 계층은 담을 것이 없습니다. 애니메이션도 동일합니다.

적용 범위를 결정하는 기준(촬영 시 재생한 음원 구간)은 [[DirectoryRules/DCCSource/06 MotionCapture#2. 퍼블리시 계층 = 적용 범위|06 MotionCapture 2절]]을 참조하세요.

> [!quote] `CHR_{캐릭터명}`은 리타겟 여부와 무관합니다
> ==모캡 데이터는 촬영 시점에 이미 캐릭터 라벨링이 끝나 있습니다.== 따라서 아직 리타겟되지 않은 로우 데이터에도 타겟 캐릭터명을 그대로 씁니다 — 액터명·스켈레톤 식별자를 별도로 두지 않습니다.
>
> ```
> MC_PreDebut_SHF_CT01_S01_WEVR_CHR_Daehyeon_v003.fbx
>                               └───────────┘
>                     촬영 시 확정된 타겟 — 리타겟 전후 동일
> ```
>
> 이 원칙이 없으면 같은 데이터의 파일명이 ==리타겟을 경계로 바뀌어== 버전 추적이 끊깁니다. 라벨링 선행이 이를 차단합니다. → [[Animation Pipeline]] §5.3

---

## 4. 버전과 리테이크

> [!note] 버전 스탬프 `_v###`
> 파일명 말미의 `_v###`는 ==퍼블리시 폴더와 동일한 버전 토큰을 VDS가 자동 스탬프==한 것입니다. 폴더↔파일명 불일치는 VDS 검증 항목입니다 ([[StyleGuide/DirectoryRules/DCCSource/01 Common Rules|DCC 공통 규칙]] 참조).

> [!note] 리테이크 정보
> 리테이크 정보는 파일명이 아닌 ==디렉토리(`Revision/v###/`)가 관리==합니다. 파일명에 테이크 번호·상태 접미사를 붙이지 않습니다.

---

## 5. 확장자

> [!success] `.fbx` 단일 (확정)
> 모션캡쳐 퍼블리시 확장자는 ==`.fbx` 하나==입니다. 캡처 시스템이 무엇이든 서버에 올라가는 형식은 통일합니다 — 장비별 네이티브 포맷을 두면 하류가 시스템마다 다른 임포트 경로를 가져야 하기 때문입니다.
>
> 알렘빅(`.abc`)은 쓰지 않습니다. 스키닝 없는 ==지오메트리 캐시==라 스켈레탈 데이터인 모캡에 적합하지 않습니다 ([[Pipeline Overview]]). 애니메이션이 `.abc`를 쓰는 것과 구분됩니다.
