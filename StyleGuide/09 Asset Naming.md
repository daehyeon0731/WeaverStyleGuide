---
tags: [style-guide, naming, unreal]
aliases: ["언리얼 프리픽스", "에셋 명명 규칙", "스타일 가이드 통합본"]
roles: [modeler, rigger, animator, vfx, lighter, compositor]
---

# 🏷️ 언리얼 엔진 에셋 프리픽스 & 서브픽스

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 언리얼 엔진 작업자
> **내용:** 언리얼 에셋 Prefix/Suffix 통합 표

---

이 문서는 언리얼 엔진 에셋의 대분류를 나타내는 접두사(Prefix), 중간 이름(MiddleName), 접미사(Suffix) 목록입니다.

> [!note] 이 문서의 범위 — 프로젝트 전체 프리픽스 레지스트리
> 본문 대부분은 ==언리얼 엔진 에셋== 프리픽스이지만, 이 문서는 [[05 Naming Rules]]와 [[StyleGuide/FileRules/01 Common Rules]]가 ==「프리픽스 전체 리스트」로 참조==하는 문서이기도 합니다 — ==새 프리픽스는 여기서 충돌을 대조==합니다.
> - DCC 퍼블리시 산출물 중 ==UE 에셋으로 반입되는 것==(`SM_`·`SK_`·`GEOC_`·`T_`·`AS_`)은 파일명과 UE 에셋명이 동일하므로 각 에셋 타입 표에 함께 실려 있습니다.
> - ==UE에 반입되지 않는 DCC 전용 프리픽스==는 문서 말미의 [[#DCC Publish (UE 미반입)|DCC Publish (UE 미반입)]] 절에 모읍니다.
> - DCC ==작업 파일== 프리픽스(`MDL_`·`RIG_`·`SUR_`·`LAY_`·`ANI_`)는 이 문서가 아니라 [[StyleGuide/DirectoryRules/DCCSource/01 Common Rules]]가 관리합니다.

---

## Level

| AssetType | Prefix | MiddleName | Suffix | Example | Note |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Level (Persistent) | `ML_` | Location |  | `ML_School` |  |
| Level (Sub) | `SL_` | Location_SubLocation | `_EPXX` (에피소드 전용만) | `SL_School_School_Basic SL_School_Class_EP01 SL_School_Class_EP01_Light*` | *Light 레벨은 필요시 생성. 기본 에셋은 Basic 사용 |
| Level (Persistent) — 캠페인 시네마틱 | `ML_` | 콘텐츠 식별자_S0X | — | `ML_WEVR_PreDebut_CVR_CT03_S01` | ==배경 정보를 넣지 않습니다== — 레벨의 정체성은 씬이고, 쓰는 배경은 Weaver DB의 에셋 사용이 압니다. 레벨의 최소 범주는 씬입니다(컷 레벨 없음) |
| Level (Sub) — 캠페인 시네마틱 | `SL_` | 콘텐츠 식별자_S0X | `_Type` (필수) + `_자유` | `SL_WEVR_PreDebut_CVR_CT03_S01_LGT` `SL_WEVR_PreDebut_CVR_CT03_S01_LGT_Day` | 표준은 서브레벨 타입(`_LGT` 등)까지, 그 뒤 덧붙임은 자유. 라이브러리 배경 서브레벨은 씬 폴더로 복사하지 않고 그대로 참조합니다 |

## Material

| AssetType                      | Prefix  | MiddleName                | Suffix                | Example                                       | Note                                                                                                                                                                                                                                                                                                    |
| :----------------------------- | :------ | :------------------------ | :-------------------- | :-------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Material                       | `M_`    | Location_Target_Number    | `_EPXX` (에피소드 전용만)    | `M_Yard_Plant_01_Basic`                       | 기본 에셋은 Basic 사용                                                                                                                                                                                                                                                                                         |
| Material Instance              | `MI_`   | Location_Target_Number    | `_EPXX` (에피소드 전용만)    | `MI_BabyRoom_Carpet_03_Basic`                 | 기본 에셋은 Basic 사용                                                                                                                                                                                                                                                                                         |
| Master Material                | `MM_`   | ProjectCode_CORE_Category | —                     | `MM_WEVR_CORE_Character` `MM_WEVR_CORE_Media` | MI의 부모. ==`Core/MaterialLibrary/`에만 위치==. `CORE`를 고정 리터럴로 강제하고 풀 카테고리명(Character/Prop/Background/VFX/**Media**) 사용 — `Media`는 ==이미지 플레이트가 미디어 텍스처(`MT_`)를 샘플링할 때 쓰는 기능형 마스터 머터리얼==(→ [[14 Media Rules]]). CategoryCode(CHR/PRP 등)는 텍스처·에셋 파일명 전용. 프로젝트별 패턴은 플러그인 config `MasterMaterialNamePattern`로 선언 |
| Material Function              | `MF_`   | Target or Type            |                       | `MF_OutlineOffset`                            |                                                                                                                                                                                                                                                                                                         |
| Material Parameter Collection  | `MPC_`  | Target or Type            |                       | `MPC_OpacityVector`                           |                                                                                                                                                                                                                                                                                                         |
| Physical Material              | `PM_`   | Target or Type            |                       | `PM_LandCrack`                                |                                                                                                                                                                                                                                                                                                         |
| Material Layer Blend           | `MLB_`  | Target or Type            |                       |                                               |                                                                                                                                                                                                                                                                                                         |
| Material Layer                 | `MLY_`  | Target or Type            |                       |                                               |                                                                                                                                                                                                                                                                                                         |
| Material Layer Instance        | `MLI_`  | Target or Type            |                       |                                               |                                                                                                                                                                                                                                                                                                         |
| Post Process Material          | `PPM_`  | Type                      | `_Version _Variation` | `PPM_Shader_V143`                             |                                                                                                                                                                                                                                                                                                         |
| Post Process Material Instance | `PPMI_` | Type                      | `_Version _Variation` | `PPMI_Shader_V143_Stage`                      |                                                                                                                                                                                                                                                                                                         |

## Miscellaneous

| AssetType       | Prefix | MiddleName | Suffix          | Example           | Note |
| :-------------- | :----- | :--------- | :-------------- | :---------------- | :--- |
| Color Curve     | `C_`   | Target     | `_Type _Number` | `C_DepthCompiler` |      |
| Curve Atlas     | `CA_`  | Target     | `_Type _Number` | `CA_ShadowTable`  |      |
| Curve Table     | `CT_`  | Target     | `_Type _Number` | `CT_HSH_Facial`   |      |
| Data Table      | `DT_`  | Target     | `_Type _Number` | `DT_HSH_Material` |      |
| Land            | `FT_`  | Target     | `_Type _Number` |                   |      |
| Landscape Layer | `LL_`  | Target     | `_Type _Number` |                   |      |

> [!note] 캠페인 시네마틱 전용 `C_` · `CA_`
> 씬에 딸린 커브 · 커브 아틀라스는 레벨과 같이 ==콘텐츠 식별자 + 씬==으로 이름을 짓고, 그 뒤 덧붙임은 자유입니다 — `CA_WEVR_PreDebut_SHF_CT03_S01`, `C_WEVR_PreDebut_SHF_CT03_S01_Shadow`. 위치는 `S##/Utility/`입니다([[DirectoryRules/UnrealEngine/05 Cinematic]]).

## Media

| AssetType         | Prefix | MiddleName                 | Suffix  | Example                                                                   | Note |
| :---------------- | :----- | :------------------------- | :------ | :------------------------------------------------------------------------ | :--- |
| File Media Source | `FMS_` | ProjectCode_Location_Target_Variation | `_EPXX` (에피소드 전용만) | `FMS_WEVR_LightRoom_MediaPlane_Basic FMS_WEVR_LightRoom_MediaPlane_Pink_01_EP91` | 기본 에셋은 suffix 없음. 접두는 `FMS_` 하나(옛 `MS_` 폐지, 2026-10-20). 상세 → [[14 Media Rules]] |
| Media Player      | `MP_`  | ProjectCode_Location_Target            | `_EPXX` (에피소드 전용만) | `MP_WEVR_LightRoom_MediaPlane`                                                 | 항상 FMS·MT·MPL과 세트 생성 |
| Media Texture     | `MT_`  | ProjectCode_Location_Target            | `_EPXX` (에피소드 전용만) | `MT_WEVR_LightRoom_MediaPlane`                                                 | 항상 FMS·MP·MPL과 세트 생성 |
| Media Playlist    | `MPL_` | ProjectCode_Location_Target            | `_EPXX` (에피소드 전용만) | `MPL_WEVR_LightRoom_MediaPlane`                                                | 단일 소스도 항상 생성 |

> [!note] 배경 미디어와 캠페인 시네마틱 미디어
> 위 표의 `{Location}_{Target}` 꼴은 ==배경(라이브러리) 에셋의 미디어==입니다. 캠페인 시네마틱 전용 미디어(`FMS_` · `MP_` · `MT_` · `MI_`)는 레벨과 같이 ==콘텐츠 식별자 + 씬==으로 이름을 짓고, 그 뒤 덧붙임은 자유입니다 — `FMS_WEVR_PreDebut_SHF_CT03_S01`, `MT_WEVR_PreDebut_SHF_CT03_S01`. 위치는 `S##/Media/`입니다([[DirectoryRules/UnrealEngine/05 Cinematic]]).

## Texture

| AssetType | Prefix | MiddleName | Suffix | Example | Note |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Texture | `T_` | Location_Target | `_Type _EPXX` (에피소드 전용만) | `T_BabyRoom_Brick_Dif_Basic *T_Toy_Bus_Nor` | *프랍의 경우 Location과 EP를 표기하지 않음. 기본 에셋은 Basic 사용 |
| Virtual Texture | `T_` | Location_Target | `_Type _EPXX` (에피소드 전용만) | `T_BabyRoom_Brick_Dif_Basic *T_Toy_Bus_Nor` | *프랍의 경우 Location과 EP를 표기하지 않음. 기본 에셋은 Basic 사용 |
| Render Target | `RT_` | Target |  | `RT_CameraScreen` |  |
| Texture Light Profile | `IES_` | IES Type |  | `IES*_RoundLight` | *IES = Illuminating Engineering Society |
| Texture Cube | `HDRI_` |  |  |  |  |
| Texture 2D Array | `T2DA_` |  |  |  |  |

### Texture Suffix (텍스처 서브픽스)

> [!info] 상세 규칙
> 텍스처 용도별 서브픽스 상세 목록은 **[[10 Texture Suffix]]** 문서에서 확인하세요.

## Character & Animation

| AssetType | Prefix | MiddleName | Suffix | Example | Note |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Skeletal Mesh | `SK_` | ProjectCode_CHR_CharacterName_Variation_BodyPart | — | `SK_WEVR_CHR_Daehyeon_Suit_Fullbody` | ​버전은 DCC Publish 디렉토리가 관리 |
| Geometry Cache | `GEOC_` | ProjectCode_CHR_CharacterName_Variation_BodyPart | — | `GEOC_WEVR_CHR_Daehyeon_Suit_Fullbody` |  |
| Static Mesh | `SM_` | ProjectCode_CHR_CharacterName_Variation_BodyPart | — | `SM_WEVR_CHR_Daehyeon_Suit` | 룩뎁 |
| Texture | `T_` | ProjectCode_CHR_CharacterName_Variation_BodyPart | `_TextureSuffix` | `T_WEVR_CHR_Daehyeon_Suit_Vest_Black_Dif` |  |
| Physics Asset | `PHY_` | ProjectCode_CHR_CharacterName | — | `PHY_WEVR_CHR_Daehyeon` | ​ |
| Skeleton | `SKEL_` | ProjectCode_CHR_CharacterName | — | `SKEL_WEVR_CHR_Daehyeon` | 풀바디 사용 |
| Animation Blueprint | `ABP_` | ProjectCode_CHR_CharacterName | — | `ABP_WEVR_CHR_Daehyeon` | ​ |
| Pose Asset | `PA_` | ProjectCode_CHR_CharacterName | — |  |  |
| IK Rig Definition | `IK_` | ProjectCode_CHR_CharacterName | — | `IK_WEVR_CHR_Daehyeon` |  |
| IK Retargeter | `RTG_` | ProjectCode_CHR_MocapSource_To_CharacterName | — | `RTG_WEVR_CHR_Mocap_To_Daehyeon` |  |
| Rokoko Studio Bonemap | `BP_` | ProjectCode_CHR_CharacterName | `_RBM` | | ​ |
| Manus Skeleton | `MNSK_` | ProjectCode_CHR_CharacterName | — | `MNSK_WEVR_CHR_Daehyeon_Winter` | Fullbody가 아닌 Hand Chain Bone Mapping용 |
| Animation Sequence | `AS_` | ProjectCode_EP_S_C_CHR_CharacterName | — | `AS_WEVR_EP07_S08_C0010_CHR_Daehyeon_Suit` | 시리즈 |
| Animation Sequence — 캠페인 컷 | `AS_` | 콘텐츠 식별자_S_C_CHR_CharacterName_Component | `_v###` | `AS_WEVR_PreDebut_CVR_CT03_S01_C0010_CHR_JDH_Body_v002` | ==컴포넌트(파트) 이름은 늘 씁니다== — 바디도 생략하지 않습니다. 파트 가운데 하나를 나머지 파트가 따라 움직이는 기준 파트(리더 포즈, UE Leader Pose)로 쓸 뿐, 기준 파트만을 위한 이름은 없습니다. 의상(Variation)은 넣지 않습니다. 위치 `C####/Animation/v###/`, `v###` = DCC 애니메이션 Revision 번호(승격되면 Publish도 같은 번호) |
| Animation Sequence — 캠페인 피직스 베이크 | `AS_` | (컷 애니메이션과 같음) | `_v###` | `AS_WEVR_PreDebut_CVR_CT03_S01_C0010_CHR_JDH_Hair_v002` | 위치 `C####/Animation/v###/PhysicsBake/`. 버전은 소스 애니메이션과 ==반드시 같고==, 한 버전에 베이크 결과는 한 벌 |
| Animation Sequence — 테이크 | `AS_` | 콘텐츠 식별자_SL_CHR_CharacterName_Component | `_v###` | `AS_WEVR_PreDebut_CVR_CT03_SL01_CHR_JDH_Body_v004` (캠페인) / `AS_WEVR_EP07_SL01_CHR_JDH_Body_v004` (시리즈) | 위치 `CT##/TakeRecord/SL##/v###/` · 시리즈 `EP##/TakeRecord/SL##/v###/`, `v###` = 테이크 번호. 캐릭터 구간 `CHR_{캐릭터}_{컴포넌트}`는 ==녹화 대상 액터의 라벨 그대로==입니다([[DirectoryRules/UnrealEngine/05 Cinematic]] §3.1). 페이셜 원본 같은 테이크 원본도 여기에 둡니다 |

## Prop

| AssetType | Prefix | MiddleName | Suffix | Example | Note |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Static Mesh | `SM_` | Prop Name | `_Type _Number` | `SM_Smartphone_01 SM_Smartphone_02 SM_Smartphone_02_Cover` | ​ |

## Blueprint

| AssetType | Prefix | MiddleName | Suffix | Example | Note |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Blueprint Class | `BP_` |  |  |  |  |
| Blueprint Component | `BPC_` |  |  |  |  |
| Widget Blueprint | `WBP_` |  |  |  |  |
| Structure | `ST_` |  | `​` |  |  |
| Enumeration | `E_` |  |  |  |  |
| BlendSpace | `BS_` |  |  |  |  |
| BlendSpace1D | `BS1D_` |  |  |  |  |
| Blueprint Function Library | `BPFL_` |  |  |  |  |

## VFX

| AssetType | Prefix | MiddleName | Suffix | Example | Note |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Niagara System | `NS_` | Type |  | `NS_Fireworks_Radial` |  |
| Niagera Emitter | `NE_` | Type |  | `NE_Burst` |  |
| Niagara Sim Cache | `NSC_` |  |  |  |  |
| Niagara Parameter Collection | `NPC_` |  |  |  |  |
| Particle System(Cascade) | `PS_` |  |  |  |  |

## Sound

| AssetType | Prefix | MiddleName | Suffix | Example | Note |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Sound Wave | `SW_` | ProjectCode_콘텐츠 식별 구간_S_C | — | `SW_WEVR_EP07_S08_C0010` (시리즈) `SW_WEVR_PreDebut_SHF_CT01_S01_C0010` (캠페인) | 컷 가이드 WAV가 UE로 반입된 에셋. 콘텐츠 식별 구간은 시리즈 1토큰(`EP07`)·캠페인 3토큰(`PreDebut_SHF_CT01`). 상세 → [[Sound Data]] |
| Sound Wave — 캠페인 씬 | `SW_` | 콘텐츠 식별자_S0X | `_자유` | `SW_WEVR_PreDebut_CVR_CT03_S01_Full` | ==사운드 범위는 디렉토리 위치가 정합니다== — `S##/Sound/`면 씬 전체, 컷 아래면 그 컷 부분(컷 범위는 위 행처럼 `_C####`까지). 표준은 씬까지, 뒤 덧붙임(음원 종류 이름, 예: `_Full`)은 자유. 재생 대상은 씬 Sound SSEQ가 정합니다 |
| Sound Wave — 테이크 | `SW_` | 콘텐츠 식별자_SL | `_v###` | `SW_WEVR_PreDebut_CVR_CT03_SL01_v004` / `SW_WEVR_EP07_SL01_v004` | 테이크 오디오. 위치 `CT##/TakeRecord/SL##/v###/` · 시리즈 `EP##/TakeRecord/SL##/v###/`. 채널 하나만 선언(다채널 이름은 미정) |

## Cinematic

> [!note] 씬 단위 · 시네마틱 에셋은 콘텐츠 식별자를 반드시 담습니다
> 씬 · 컷 · 테이크에 딸린 에셋의 이름에는 ==콘텐츠 식별자==(프로젝트코드 + 콘텐츠 식별 구간 — 캠페인 `{프로젝트코드}_{캠페인 토큰}_{콘텐츠 카테고리 코드}_{CT##}`, 시리즈 `{프로젝트코드}_{EP##}`)가 반드시 들어갑니다 — 라이브러리 에셋 이름을 그대로 쓰지 않습니다. 씬 · 컷 전용 에셋(머티리얼 · 메시 · BP 등)의 디렉토리와 이름 꼴은 ==확정 예정==입니다.

> [!warning] 시퀀서 이름의 버전은 `TakeRecord/` 아래에서만
> `MSEQ_` · `CSEQ_` · `SSEQ_`와 씬 `MRQ_` · `MRP_`에는 버전을 붙이지 않습니다. 예외는 `TakeRecord/` 아래뿐입니다 — `TSEQ_`와 같은 테이크의 `AS_` · `SW_` · `MRQ_`가 `_v###`(==테이크 번호==)를 씁니다. 컷 애니메이션 `AS_`의 `_v###`는 테이크 번호가 아니라 ==DCC Revision 번호==입니다([[#Character & Animation]]).

| AssetType | Prefix | MiddleName | Suffix | Example | Note |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Level Sequence | `MSEQ_` | 콘텐츠 식별자 | `_S0X` | `MSEQ_WEVR_EP07_S08` (시리즈) / `MSEQ_WEVR_PreDebut_SHF_CT01_S01` (캠페인) | 상세는 [[FileRules/UnrealEngine/04 Cinematic]] |
| Level Sequence | `CSEQ_` | 콘텐츠 식별자 | `_S0X_C00X0` | `CSEQ_WEVR_EP07_S08_C0010` / `CSEQ_WEVR_PreDebut_SHF_CT01_S01_C0010` | |
| Level Sequence | `SSEQ_` | 콘텐츠 식별자 | `_S0X_Type` | `SSEQ_WEVR_EP07_S08_ANIM` / `SSEQ_WEVR_PreDebut_SHF_CT01_S01_ANIM` | 씬 단위 (Subsequence/ 내) |
| Level Sequence | `SSEQ_` | 콘텐츠 식별자 | `_S0X_C00X0_Type` | `SSEQ_WEVR_EP07_S08_C0010_ANIM` / `SSEQ_WEVR_PreDebut_SHF_CT01_S01_C0010_ANIM` | 컷 단위. 7종을 늘 만들고, ==빈 SSEQ는 그 컷에서 쓰지 않는다는 뜻==입니다(예: 사운드를 씬에 둔 컷의 Sound SSEQ) |
| Level Sequence | `TSEQ_` | 콘텐츠 식별자 | `_SLXX_v###` | `TSEQ_WEVR_PreDebut_CVR_CT03_SL01_v004` / `TSEQ_WEVR_EP07_SL01_v004` | ==테이크 시퀀스==(Take Sequence) — TakeRecorder 녹화 시퀀스. 위치 `CT##/TakeRecord/SL##/v###/` · 시리즈 `EP##/TakeRecord/SL##/v###/`(테이크의 다른 에셋과 같은 디렉토리, 2026-11-28 — 옛 자리 `SL##/`). `_v###` = 테이크 번호. 캠페인 · 시리즈 |
| Level Sequence | `TSEQ_` | 콘텐츠 식별자 | `_SLXX_v###_CAMXX` | `TSEQ_WEVR_PreDebut_CVR_CT03_SL01_v004_CAM01` / `TSEQ_WEVR_EP07_SL01_v004_CAM01` | 테이크의 ==카메라 분리 시퀀스==(Camera Plot Sequencer Build 산출). 위치 `…/TakeRecord/SL##/v###/`. 옛 `SEQ_` 폐지 |
| Movie Render Graph | `RG_` | YYMMDD | `_자유롭게 작성` | `RG_250312_EP91_S07` |  |
| Movie Pipeline Queue | `MRQ_` | 콘텐츠 식별자 | `_S0X` | `MRQ_WEVR_EP07_S08` / `MRQ_WEVR_PreDebut_SHF_CT01_S01` | 씬 단위 큐(컷마다 잡). 도구가 자동으로 만드는 큐는 작업자 개인 `Developers/`, 공유할 큐는 `S##/Data/`([[DirectoryRules/UnrealEngine/05 Cinematic]] §3.2) |
| Movie Pipeline Queue — 테이크 | `MRQ_` | 콘텐츠 식별자 | `_SLXX_v###` | `MRQ_WEVR_PreDebut_CVR_CT03_SL01_v004` / `MRQ_WEVR_EP07_SL01_v004` | 프리비즈 테이크 렌더 큐. 위치 `…/TakeRecord/SL##/v###/`. 말미 `_TakeRecord`는 쓰지 않습니다(`SL##` 토큰이 테이크 렌더임을 말함, 2026-10-19) |
| Movie Pipeline Primary Config | `MRP_` | 콘텐츠 식별자 | `_S0X` · `_S0X_{PascalCase 설명}`(변형) 또는 `_TakeRecord` | `MRP_WEVR_PreDebut_CVR_CT03_S01` / `MRP_WEVR_PreDebut_CVR_CT03_S01_HeavyFog` / `MRP_WEVR_PreDebut_CVR_CT03_TakeRecord` / `MRP_WEVR_EP07_TakeRecord` | 렌더 큐 프리셋 — 접두 `MRP_`(옛 `RP_` 폐지). 두 자리만: 씬용 `S##/Data/`(버전 없이 — 기본 하나와, 설정을 고쳐 새로 저장한 변형 `_S##_{설명}`), 테이크용 `CT##/TakeRecord/` · 시리즈 `EP##/TakeRecord/` |
| Take Recorder Preset | `TRP_` | 콘텐츠 식별자 | `_SLXX` | `TRP_WEVR_PreDebut_CVR_CT03_SL01` / `TRP_WEVR_EP07_SL01` | 슬레이트마다 하나. 위치 `CT##/TakeRecord/SL##/` · 시리즈 `EP##/TakeRecord/SL##/` |
| Console Variable Collection | `CVC_` |  |  |  |  |

## Pipeline & Utility Tool

| AssetType | Prefix | MiddleName | Suffix | Example | Note |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Editor Utility Blueprint | `EUBP_` | Target |  |  |  |
| Editor Utility Widget | `EUW_` | Target |  |  |  |
| Interchange Pipeline | `ICPL_` | Target |  |  |  |
| Anim Seq Export Option | `ASEO_` |  |  |  | 피직스 베이크할때 참조하는 피직스 파라미터 에셋 |
| Enumeration | `E_` |  |  |  |  |

## Simulation

| AssetType | Prefix | MiddleName | Suffix | Example | Note |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Flesh Asset | `FA_` |  |  |  |  |
| Data Flow Asset | `DF_` |  |  |  |  |

## Foliage

| AssetType | Prefix | MiddleName | Suffix | Example | Note |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Actor Foliage | `AF_` |  |  |  |  |
| Landscape Grass Type | `LGT_` |  |  |  |  |
| Static Mesh Foliage | `SMF_` |  |  |  |  |

## Physics

| AssetType          | Prefix | MiddleName  | Suffix | Example                 | Note |
| :----------------- | :----- | :---------- | :----- | :---------------------- | :--- |
| GeometryCollection | `GC_`  | ProjectCode |        | `GC_KOBA_Candle_Single` |      |
|                    |        |             |        |                         |      |

## DCC Publish (UE 미반입)

DCC 서버에만 존재하며 ==언리얼 엔진 에셋으로 반입되지 않는== 퍼블리시 산출물의 프리픽스입니다. 대응하는 UE 에셋 타입이 없으므로 위의 언리얼 에셋 표와 분리해 등재합니다.

| AssetType | Prefix | MiddleName | Suffix | Example | Note |
| :--- | :--- | :--- | :--- | :--- | :--- |
| MotionCapture | `MC_` | 콘텐츠 식별자_S_C_ProjectCode_AssetCategory_AssetName | `_Facial`(페이셜만) + `_v###` | `MC_PreDebut_SHF_CT01_S01_WEVR_CHR_Daehyeon_v003.fbx` | DCC 모션캡쳐 퍼블리시 파일. ==UE에는 `MotionCapture/`가 생성되지 않으며==, 모캡은 DCC에서 정리를 거쳐 `AS_` 애니메이션으로 반입됩니다. 씬 범위는 컷 토큰(`C####`)을 생략합니다. ==서픽스 없음 = 풀바디, `_Facial` = 페이셜==. 상세는 [[FileRules/DCCSource/05 MotionCapture]] |

> [!note] `_v###`는 퍼블리시 스탬프입니다
> 이 절의 프리픽스는 ==DCC 파일==이므로, 파일명 말미에 퍼블리시 폴더와 동일한 버전 토큰이 붙습니다 (VDS 자동 스탬프). UE 에셋명에는 원칙적으로 버전 토큰이 없습니다 ([[StyleGuide/DirectoryRules/DCCSource/01 Common Rules]] 참조) — 예외는 캠페인 컷 · 피직스 베이크 애니메이션(`C####/Animation/v###/`)과 `TakeRecord/` 아래 에셋입니다([[#Character & Animation]] · [[#Cinematic]]).

> [!question] 확정 예정 — DCC 전용 프리픽스의 관할 문서
> `MC_`는 UE 에셋이 아니지만, [[05 Naming Rules]]·[[StyleGuide/FileRules/01 Common Rules]]가 이 문서를 ==프리픽스 충돌 대조의 단일 출처==로 지목하고 있어 여기에 등재했습니다. ==DCC 전용 프리픽스를 이 문서에 계속 모을지, 별도 레지스트리 문서로 분리할지== 미확정입니다.

