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
> - [[15 Cinematic]] — 시네마틱 규칙 (레벨 구성, 에셋 사용 범위 등)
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
    ├── 📁S07/                                         씬
    ├── 📁S08/                                         씬
    │   ├── 📄MSEQ_WEVR_EP07_S08                      마스터 시퀀스 (S 바로 아래)
    │   ├── 📁Map/                                     레벨 파일 (ML, SL)
    │   ├── 📁Subsequence/                             씬 전체 서브시퀀스
    │   │   ├── SSEQ_WEVR_EP07_S08_ANIM               씬 단위 애니메이션
    │   │   └── SSEQ_WEVR_EP07_S08_VFX                씬 단위 VFX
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
> `EP07/` 하위에는 씬 디렉토리(`S##`)만 위치합니다. EP 레벨에 별도 파일은 없습니다.

---

## 3. 캠페인 — 코드네임 기반 구조

```
📁WeaverCinematic/
└── 📁PreDebut/                                        캠페인 코드네임
    └── 📁Shorts/                                      콘텐츠 카테고리 (풀네임)
        └── 📁CT01/                                    콘텐츠 번호 (CT##)
            └── 📁S01/                                 씬
                ├── 📄MSEQ_WEVR_PreDebut_SRT_CT01_S01
                ├── 📁Map/
                ├── 📁Subsequence/
                ├── 📁VFX/
                ├── 📁C0010/
                │   ├── 📄CSEQ_WEVR_PreDebut_SRT_CT01_S01_C0010
                │   ├── 📁Animation/
                │   ├── 📁VFX/
                │   └── 📁Subsequence/
                └── 📁C0020/
```

> [!note] 디렉토리는 항상 코드네임
> UE 프로젝트 디렉토리도 DCC와 ==동일한 `캠페인/콘텐츠카테고리/CT##` 계층==을 유지합니다. 디렉토리는 캠페인 ==코드네임(`PreDebut`)과 카테고리 풀네임(`Shorts`)==을 사용합니다. 에셋 이름의 캠페인 토큰은 코드네임 또는 캠페인 ==축약 코드==(채택 시)입니다 — [[DirectoryRules/WeaverCinematic/01 Campaign]] 참조.

> [!info] 캠페인 상세
> 캠페인 코드네임·축약 코드, 콘텐츠 카테고리 13종, 약자, 콘텐츠 번호(`CT##`) 규칙은 [[DirectoryRules/WeaverCinematic/01 Campaign]]을 참조하세요.

---

## 4. 컷 디렉토리 공통 구조

시리즈·캠페인 모두 컷 디렉토리(`C####`) 내부는 동일하게 구성됩니다.

```
C0010/
├── 📄CSEQ_...                        컷 시퀀스 (C 바로 아래)
├── 📁Animation/                      애니메이션 에셋 (abc, fbx)
├── 📁VFX/                            컷 전용 단발성 VFX
└── 📁Subsequence/                    컷 서브시퀀스 (SSEQ)
    ├── SSEQ_..._ANIM
    ├── SSEQ_..._LGT
    ├── SSEQ_..._CAM
    ├── SSEQ_..._VFX
    ├── SSEQ_..._Sound
    ├── SSEQ_..._LayoutAdjust
    └── SSEQ_..._Media
```

> [!note] 리테이크 관리
> `Animation/` 디렉토리에는 ==현재 Publish 버전의 알렘빅만== 보관합니다.
> 알렘빅 데이터는 에피소드당 30GB 이상 발생하므로, 이전 버전은 서버의 `Revision/` 디렉토리에서 관리하고 UE 프로젝트에는 보관하지 않습니다.
> 리비전 이력은 파일명이 아닌 ==서버 디렉토리 구조==(`Animation/Publish/v003/`, `Revision/v001/`)가 관리합니다.

---

## 5. 씬 단위 Subsequence

`S##/Subsequence/`는 씬 전체에 걸쳐 훅업이 맞아야 하는 요소를 담습니다.
씬 전반에 걸친 캐릭터 이동, VFX, MSEQ 미디어 트랙용 서브시퀀스 등이 이에 해당합니다.

```
S08/
├── Subsequence/
│   ├── SSEQ_WEVR_EP07_S08_ANIM              씬 단위 애니메이션 (시리즈)
│   └── SSEQ_WEVR_PreDebut_SRT_CT01_S01_ANIM     (캠페인)
└── VFX/                                     씬 전체 단발성 VFX
```

---

## 6. 에셋 사용 범위

시네마틱 프로젝트에서 단발성으로 생성하는 에셋(VFX, Animation 등)은 ==사용 범위에 따라 배치 위치가 결정==됩니다. 상세는 [[15 Cinematic#4. 에셋 사용 범위 규칙|15 Cinematic 4절]] 참조.

| 사용 범위 | 배치 위치 |
|-----------|-----------|
| 컷 | `C####/` 하위 |
| 씬 | `S##/` 하위 |
| 씬 초과 | ❌ 라이브러리로 이주 |
