---
tags: [style-guide, directory, unreal, cinematic]
aliases: ["UE 시네마틱 구조"]
roles: [lighter, animator, compositor]
---

# 🎬 언리얼 엔진 시네마틱 구조

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 라이터, 애니메이터, 컴포지터
> **내용:** 언리얼 엔진 시네마틱 프로젝트의 Content 구조 (시리즈·캠페인), 컷 내부 디렉토리 구성
> **전제:** [[StyleGuide/DirectoryRules/01 Common Rules]]와 [[StyleGuide/FileRules/01 Common Rules]]의 공통 규칙, [[11 Unreal Common]]의 공통 준수 사항을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/DirectoryRules/01 Common Rules]] — 디렉토리 공통 명명 규칙
> - [[DirectoryRules/UnrealEngine/01 Common Rules]] — 언리얼 엔진 디렉토리 공통 규칙
> - [[DirectoryRules/WeaverCinematic/01 Campaign]] — 캠페인 콘텐츠 디렉토리 규칙
> - [[DirectoryRules/DCCSource/05 Animation]] — DCC 애니메이션 구조
> - [[11 Unreal Common]] — 언리얼 공통 준수 사항
> - [[Cinematic Structure]] — 시네마틱 규칙 (레벨 구성, 에셋 사용 범위 등)
> - [[FileRules/UnrealEngine/04 Cinematic]] — 언리얼 시네마틱 파일 명명 규칙

---

## 1. Content 최상위 구조

```
Content/
├── 📁Weaver/                     ← 이주 에셋 루트 (라이브러리와 경로 동일)
│   └── 📁Asset/
│       ├── 📁Character/ ...
│       ├── 📁Prop/ ...
│       ├── 📁Background/ ...
│       ├── 📁VFX/
│       └── 📁Core/
├── 📁WeaverCinematic/            ← 시네마틱 작업 루트 (시리즈 + 캠페인 통합)
│   ├── 📁EP07/ ...               ← 시리즈
│   └── 📁PreDebut/ ...           ← 캠페인 (코드네임)
├── 📁Developers/                 ← 개인 로컬 에셋
└── (엔진 디폴트 디렉토리: MSPreset 등)              ← 이동 금지
```

> [!note] 두 루트를 분리하는 이유
> 이주 에셋은 `Weaver/`에 보관하여 라이브러리 프로젝트와 ==경로를 동일하게 유지==합니다. 경로가 같아야 이주 시 에셋 참조가 끊기지 않습니다. 시네마틱 작업 구조는 `WeaverCinematic/`에 분리하여 라이브러리 에셋과 시네마틱 고유 에셋을 명확히 구분합니다.

> [!warning] 엔진 디폴트 디렉토리
> ==MSPreset== 등 엔진이 자동 생성하는 디렉토리는 이동하지 않습니다. 폴리지 에셋 등을 다른 디렉토리로 옮기면 참조가 깨지는 경우가 잦기 때문입니다.

---

## 2. 시리즈 — 에피소드 기반 구조

```
📁WeaverCinematic/
└── 📁EP07/                                            에피소드
    ├── 📁TakeRecord/                                  테이크 녹화 원본 (§3.1 — 캠페인과 같은 구성)
    │   └── 📁SL01/                                    슬레이트 (TRP, 아래 v###/ = 테이크)
    ├── 📁S07/                                         씬
    ├── 📁S08/                                         씬
    │   ├── 📄MSEQ_WEVR_EP07_S08                      마스터 시퀀스 (S 바로 아래)
    │   ├── 📁Map/                                     레벨 파일 (ML, SL)
    │   ├── 📁Subsequence/                             씬 전체 서브시퀀스
    │   │   ├── SSEQ_WEVR_EP07_S08_ANIM               씬 단위 애니메이션
    │   │   └── SSEQ_WEVR_EP07_S08_VFX                씬 단위 VFX
    │   ├── 📁Animation/                               씬 범위 애니메이션 에셋
    │   ├── 📁VFX/                                     씬 전체 단발성 VFX
    │   ├── 📁C0010/                                   컷
    │   │   ├── 📄CSEQ_WEVR_EP07_S08_C0010            컷 시퀀스
    │   │   ├── 📁Animation/                           애니메이션 에셋
    │   │   ├── 📁VFX/                                 컷 전용 VFX
    │   │   └── 📁Subsequence/                         컷 서브시퀀스
    │   └── 📁C0020/                                   컷
    └── 📁S09/                                         씬
```

> [!note] EP 레벨
> `EP07/` 하위에는 씬 디렉토리(`S##`)와 테이크 녹화 `TakeRecord/`(§3.1)만 위치합니다. EP 레벨에 별도 파일은 없습니다.

---

## 3. 캠페인 — 코드네임 기반 구조

```
📁WeaverCinematic/
└── 📁PreDebut/                                        캠페인 코드네임
    └── 📁Cover/                                       콘텐츠 카테고리 (풀네임)
        └── 📁CT03/                                    콘텐츠 번호 (CT##)
            ├── 📁TakeRecord/                          테이크 녹화 원본 (§3.1)
            │   ├── 📄MRP_WEVR_PreDebut_CVR_CT03_TakeRecord      테이크 렌더 프리셋
            │   └── 📁SL01/                            슬레이트
            │       ├── 📄TRP_WEVR_PreDebut_CVR_CT03_SL01        Take Recorder Preset (슬레이트마다 하나)
            │       └── 📁v004/                        테이크 (v### = 테이크 번호) — 테이크의 모든 것이 이 안에
            │           ├── TSEQ_WEVR_PreDebut_CVR_CT03_SL01_v004  테이크 시퀀스
            │           ├── AS_…_SL01_CHR_JDH_Body_v004          테이크 애니메이션 (페이셜 원본 등 포함)
            │           ├── SW_…_SL01_v004                       테이크 오디오
            │           ├── TSEQ_…_SL01_v004_CAM01               카메라 분리 시퀀스
            │           └── MRQ_…_SL01_v004                      테이크 렌더 큐
            └── 📁S01/                                 씬
                ├── 📄MSEQ_WEVR_PreDebut_CVR_CT03_S01
                ├── 📁Map/                             레벨 (ML · SL) — 레벨의 최소 범주는 씬
                ├── 📁Subsequence/                     씬 SSEQ 7종
                ├── 📁Sound/                           씬 전체 음원 (§3.2)
                ├── 📁Data/                            렌더 프리셋 · 공유 렌더 큐 (§3.2)
                ├── 📁Media/                           씬 미디어 (FMS · MP · MT · MI)
                ├── 📁Utility/                         씬 커브 (C · CA)
                ├── 📁Animation/v###/                  씬 범위 애니메이션 — 있을 때만 (§5)
                ├── 📁C0010/                           컷 (§4)
                └── 📁C0020/
```

> [!note] 폴더는 있음/없음으로 말합니다
> `Animation/` · 컷 `Sound/`처럼 ==쓰일 때만 생기는== 폴더는 만들지 않으면 곧 "없음"을 뜻합니다(예: 씬 `Animation/`이 없으면 씬 단위 애니메이션이 없음). 반면 SSEQ는 ==형식을 채우고 비워 둡니다== — 7종을 늘 만들고, 빈 SSEQ가 "쓰지 않음"을 뜻합니다([[FileRules/UnrealEngine/04 Cinematic]] §1.2).

> [!note] 디렉토리는 항상 코드네임
> UE 프로젝트 디렉토리도 DCC와 ==동일한 `캠페인/콘텐츠카테고리/CT##` 계층==을 유지합니다. 디렉토리는 캠페인 ==코드네임(`PreDebut`)과 카테고리 풀네임(`ShortForm`)==을 사용합니다. 에셋 이름의 캠페인 토큰은 코드네임 또는 캠페인 ==축약 코드==(채택 시)입니다 — [[DirectoryRules/WeaverCinematic/01 Campaign]] 참조.

> [!info] 캠페인 상세
> 캠페인 코드네임·축약 코드, 콘텐츠 카테고리 16종, 약자, 콘텐츠 번호(`CT##`) 규칙은 [[DirectoryRules/WeaverCinematic/01 Campaign]]을 참조하세요.

### 3.1 테이크 녹화 — `CT##/TakeRecord/` · `EP##/TakeRecord/`

> [!note] 테이크 원본은 `TakeRecord/` 아래에
> UE 안에서 ==Take Recorder로 직접 녹화==한 테이크는 씬 밖 콘텐츠 범위 ==`CT##/TakeRecord/SL##/v###/`==(시리즈는 ==`EP##/TakeRecord/SL##/v###/`==)에 둡니다. 테이크는 시네마틱 씬이 아니라 ==슬레이트(`SL##`)==에 속하고, ==`v###`는 테이크 번호==이며 퍼블리시 버전이 아닙니다. DCC 모션캡처([[Motion Capture Pipeline]] §2.1)는 테이크 계층 없이 `Revision/v###/`에 쌓고 채택본을 `Publish/`로 올리지만, UE 테이크는 ==`v###/` 계층을 두고 Publish가 없습니다== — 테이크 OK 판정은 촬영 단계에 있고([[Campaign Production SOP]] §3), 그 기록 자리는 아직 정하지 않았습니다. 페이셜 원본 같은 테이크 원본도 여기에 둡니다 — 씬 `Animation/`에 두지 않습니다.
> - `SL##/`: Take Recorder Preset `TRP_`만(슬레이트마다 하나)
> - `SL##/v###/`: ==테이크 하나의 전부== — 테이크 시퀀스 `TSEQ_…_v###` · 테이크 애니메이션 `AS_` · 테이크 오디오 `SW_` · 카메라 분리 시퀀스 `TSEQ_…_CAM##` · 테이크 렌더 큐 `MRQ_`. 경로 단계 `v###`가 테이크 토큰과 1:1이고([[StyleGuide/DirectoryRules/01 Common Rules]] 두 트리 원칙), 테이크를 지우거나 보관하는 단위도 이 디렉토리입니다(2026-11-28, 옛 자리 `SL##/TSEQ_…`)
> - `TakeRecord/`: 테이크 렌더 프리셋 `MRP_…_TakeRecord`
> - 시리즈도 같은 구성이며 이름의 콘텐츠 식별자만 `{프로젝트코드}_{EP##}`입니다(예: `TRP_WEVR_EP07_SL01` · `TSEQ_WEVR_EP07_SL01_v004`).
>
> UE에 `MotionCapture/` 디렉토리를 만들지 않는다는 원칙([[StyleGuide/DirectoryRules/01 Common Rules]])은 그대로입니다. UE 테이크를 DCC에도 둘지는 광학 모션캡처 원본과의 병합 관리를 정한 뒤 확정합니다.

> [!note] Take Recorder가 만드는 것과 이름 (2026-11-28)
> - 테이크는 ==서브시퀀스로 나누지 않습니다==(Take Recorder의 Record Sources Into Sub Sequences 끔). 켜면 엔진이 소스마다 레벨 시퀀스를 만들고 그 이름을 애니메이션 에셋과 ==같은 설정값==으로 짓기 때문에 "접두가 종류를 말한다"([[FileRules/UnrealEngine/04 Cinematic]])를 지킬 수 없습니다. 애니메이션 · 오디오는 하위 디렉토리 없이 `TSEQ_`와 같은 `v###/`에 둡니다.
> - 녹화 대상 액터의 ==라벨은 캐릭터 토큰 `CHR_{캐릭터}_{컴포넌트}`==(예 `CHR_JDH_Body`)입니다. Take Recorder가 애니메이션 이름에 넣을 수 있는 값은 액터 라벨뿐이라, 라벨이 곧 이름의 캐릭터 구간이 됩니다(`AS_…_SL01_CHR_JDH_Body_v004`). 라벨이 규칙 밖이면 도구가 알립니다(막지는 않음). ==대상 액터가 레벨에 없으면 녹화하지 않습니다== — 엔진은 그대로 녹화해 깨진 바인딩을 남깁니다.
> - 테이크 오디오는 ==채널 하나==를 선언합니다(`SW_…_SL##_v###`). 다채널 녹화의 이름은 아직 정하지 않았습니다.

### 3.2 씬 폴더 — `Data/` · `Sound/` · `Media/` · `Utility/`

> [!note] 렌더 프리셋 · 렌더 큐 — `S##/Data/` · 개인 `Developers/`
> - ==렌더 프리셋(`MRP_`, 버전 없이)==은 씬 아래 ==`S##/Data/`==에 둡니다. 씬 기본 프리셋 `MRP_{콘텐츠 식별자}_S##` 하나와, 설정을 고쳐 새 프리셋으로 저장한 ==변형 `MRP_{콘텐츠 식별자}_S##_{PascalCase 설명}`==(예 `MRP_WEVR_PreDebut_CVR_CT03_S01_HeavyFog`)이 같은 자리에 놓입니다. 설명에도 버전(`v###`)을 넣지 않습니다.
> - 씬의 컷을 렌더하는 ==렌더 큐(`MRQ_`)==는 씬 단위 하나이고 컷마다 잡이 들어가며, 렌더 출력은 컷 아래 경로를 따릅니다 — [[17 Render Guide]] §2.
> - 도구(CineWeaver Render Assist)가 ==자동으로 만드는 렌더 큐는 작업자 개인 `Developers/{작업자}/WeaverCinematic/{캠페인}/{콘텐츠 카테고리}/CT##/`(프로젝트의 시네마틱 트리를 Developers 아래에 그대로 따름)==에 둡니다 — 공유 폴더에 자동으로 만들지 않습니다. 큐는 프로젝트의 시퀀스를 가리키기만 하고 프로젝트가 큐에 기대지 않아 Developers에 둘 수 있습니다([[11 Unreal Common]] §1.1).
> - 공유할 렌더 큐는 사람이 직접 `S##/Data/`에 올립니다.

> [!note] 씬 음원 — `S##/Sound/`
> ==사운드 범위는 디렉토리 위치가 정합니다== — `S##/Sound/`면 씬 전체, `C####/Sound/`면 그 컷 부분입니다. 곡 하나가 씬 전체를 흐르는 캠페인(커버 등)은 씬 아래에 두는 편이 쉽습니다. 재생 대상은 씬 Sound SSEQ가 정합니다.

> [!note] 씬 미디어 · 씬 커브 — `S##/Media/` · `S##/Utility/`
> 씬에서만 쓰는 미디어(`FMS_` · `MP_` · `MT_` · `MI_`)는 `S##/Media/`에, 커브 · 커브 아틀라스(`C_` · `CA_`)는 `S##/Utility/`에 둡니다. 이름은 콘텐츠 식별자 + 씬입니다([[09 Asset Naming]]).

> [!question] 확정 예정 — 씬 · 컷 전용 에셋
> 씬 · 컷에서만 쓰는 머티리얼 · 메시 · BP · 단발 VFX의 디렉토리와 이름 꼴은 ==확정 예정==입니다. 정해진 것은 이름에 ==콘텐츠 식별자가 반드시 들어간다==는 것뿐입니다([[09 Asset Naming#Cinematic]]).

---

## 4. 컷 디렉토리 공통 구조

시리즈·캠페인 모두 컷 디렉토리(`C####`) 내부는 동일하게 구성됩니다.

```
C0010/
├── 📄CSEQ_...                        컷 시퀀스 (C 바로 아래)
├── 📁Animation/
│   └── 📁v###/                       컷 애니메이션 (v### = DCC 애니메이션 Revision 번호)
│       └── 📁PhysicsBake/            피직스 베이크 결과 (같은 v###, 한 벌)
├── 📁Sound/                          컷 범위 음원 — 있을 때만
├── 📁VFX/                            컷 전용 단발성 VFX
└── 📁Subsequence/                    컷 서브시퀀스 (SSEQ 7종, 빈 SSEQ = 쓰지 않음)
    ├── SSEQ_..._ANIM
    ├── SSEQ_..._LGT
    ├── SSEQ_..._CAM
    ├── SSEQ_..._VFX
    ├── SSEQ_..._Sound
    ├── SSEQ_..._LayoutAdjust
    └── SSEQ_..._Media
```

> [!note] 애니메이션 버전 폴더 — `Animation/v###/` (2026-10-19~20)
> UE의 `Animation/v###/`는 ==작업 공간==이며, `v###`는 ==DCC 애니메이션 Revision 번호와 같은 뜻==입니다 — UE에서 만든 컷 애니메이션 버전은 DCC `Revision/v###/`로 들어가고, VDS를 거쳐 승격되면 ==Publish도 같은 번호==입니다([[DirectoryRules/DCCSource/05 Animation]]). 이전 버전을 UE에 얼마나 남길지는 프로젝트 운영에 맡깁니다(알렘빅은 에피소드당 30GB 이상이라 정리 대상).
>
> 피직스 베이크(`PhysicsBake/`)는 소스 애니메이션과 ==같은 버전 폴더 안==에 두고, 버전은 소스와 반드시 같으며 한 버전에 한 벌입니다.

> [!note] 같은 이름, 다른 축
> UE의 `Animation/`은 컷·씬 하위의 ==에셋 타입== 디렉토리이고, DCC 서버의 `Animation/`은 ==최상위 디시플린== 루트입니다. 이름만 같을 뿐 계층상 위치가 다릅니다 — DCC 서버에는 `WeaverCinematic/` 루트가 없으며, 씬·컷 아래에 `Publish/`·`Revision/`이 직접 붙습니다.

---

## 5. 씬 단위 Subsequence

`S##/Subsequence/`는 씬 전체에 걸쳐 훅업이 맞아야 하는 요소를 담습니다.
씬 전반에 걸친 캐릭터 이동, VFX, MSEQ 미디어 트랙용 서브시퀀스 등이 이에 해당합니다.

```
S08/
├── Subsequence/
│   ├── SSEQ_WEVR_EP07_S08_ANIM              씬 단위 애니메이션 (시리즈)
│   └── SSEQ_WEVR_PreDebut_SHF_CT01_S01_ANIM     (캠페인)
├── Animation/                               씬 범위 애니메이션 에셋
└── VFX/                                     씬 전체 단발성 VFX
```

> [!note] 씬 범위 애니메이션
> 씬 전체에 걸치는 애니메이션 에셋은 ==`S##/Animation/v###/`==에 둡니다. 씬 단위 애니메이션이 ==있을 때만== 만들며, 폴더가 없으면 곧 그 씬에 씬 단위 애니메이션이 없다는 뜻입니다. `v###`의 뜻은 컷과 같습니다(§4). 컷 범위 애니메이션이 `C####/Animation/`에 놓이는 것과 ==같은 사용 범위 규칙==(§6)이며, 대응하는 시퀀스는 `S##/Subsequence/SSEQ_..._ANIM`입니다.
> DCC 서버에서는 같은 데이터가 ==컷 계층 없이== `Animation/{콘텐츠 식별 구간}/{씬}/Publish/v###/`에 퍼블리시됩니다 — [[DirectoryRules/DCCSource/05 Animation]], [[Pipeline Overview]].

---

## 6. 에셋 사용 범위

시네마틱 프로젝트에서 단발성으로 생성하는 에셋(VFX, Animation 등)은 ==사용 범위에 따라 배치 위치가 결정==됩니다. 상세는 [[Cinematic Structure]] 참조.

| 사용 범위 | 배치 위치 |
|-----------|-----------|
| 컷 | `C####/` 하위 |
| 씬 | `S##/` 하위 |
| 콘텐츠 — 테이크 녹화 | 캠페인 `CT##/TakeRecord/` · 시리즈 `EP##/TakeRecord/` 하위 (§3.1) |
| 씬 초과 | ❌ 라이브러리로 이주 |

> [!warning] 레벨의 최소 범주는 씬
> 레벨(`ML_` · `SL_`)은 ==씬 단위==로만 만듭니다 — `C####/` 아래에 레벨(`Map/`)을 두지 않습니다.
