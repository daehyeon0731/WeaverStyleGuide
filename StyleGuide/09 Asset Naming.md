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

---

## Level

| AssetType | Prefix | MiddleName | Suffix | Example | Note |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Level (Persistent) | `ML_` | Location |  | `ML_School` |  |
| Level (Sub) | `SL_` | Location_SubLocation | `_EPXX` (에피소드 전용만) | `SL_School_School_Basic SL_School_Class_EP01 SL_School_Class_EP01_Light*` | *Light 레벨은 필요시 생성. 기본 에셋은 Basic 사용 |

## Material

| AssetType | Prefix | MiddleName | Suffix | Example | Note |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Material | `M_` | Location_Target_Number | `_EPXX` (에피소드 전용만) | `M_Yard_Plant_01_Basic` | 기본 에셋은 Basic 사용 |
| Material Instance | `MI_` | Location_Target_Number | `_EPXX` (에피소드 전용만) | `MI_BabyRoom_Carpet_03_Basic` | 기본 에셋은 Basic 사용 |
| Master Material | `MM_` | ProjectCode_CORE_Category | — | `MM_WEVR_CORE_Character` | MI의 부모. ==`Core/MaterialLibrary/`에만 위치==. `CORE`를 고정 리터럴로 강제하고 풀 카테고리명(Character/Prop/Background/VFX) 사용. CategoryCode(CHR/PRP 등)는 텍스처·에셋 파일명 전용. 프로젝트별 패턴은 플러그인 config `MasterMaterialNamePattern`로 선언 |
| Material Function | `MF_` | Target or Type |  | `MF_OutlineOffset` |  |
| Material Parameter Collection | `MPC_` | Target or Type |  | `MPC_OpacityVector` |  |
| Physical Material | `PM_` | Target or Type |  | `PM_LandCrack` |  |
| Material Layer Blend | `MLB_` | Target or Type |  |  |  |
| Material Layer | `MLY_` | Target or Type |  |  |  |
| Material Layer Instance | `MLI_` | Target or Type |  |  |  |
| Post Process Material | `PPM_` | Type | `_Version _Variation` | `PPM_Shader_V143` |  |
| Post Process Material Instance | `PPMI_` | Type | `_Version _Variation` | `PPMI_Shader_V143_Stage` |  |

## Miscellaneous

| AssetType       | Prefix | MiddleName | Suffix          | Example           | Note |
| :-------------- | :----- | :--------- | :-------------- | :---------------- | :--- |
| Color Curve     | `C_`   | Target     | `_Type _Number` | `C_DepthCompiler` |      |
| Curve Atlas     | `CA_`  | Target     | `_Type _Number` | `CA_ShadowTable`  |      |
| Curve Table     | `CT_`  | Target     | `_Type _Number` | `CT_HSH_Facial`   |      |
| Data Table      | `DT_`  | Target     | `_Type _Number` | `DT_HSH_Material` |      |
| Land            | `FT_`  | Target     | `_Type _Number` |                   |      |
| Landscape Layer | `LL_`  | Target     | `_Type _Number` |                   |      |

## Media

| AssetType         | Prefix | MiddleName                 | Suffix  | Example                                                                   | Note |
| :---------------- | :----- | :------------------------- | :------ | :------------------------------------------------------------------------ | :--- |
| File Media Source | `MS_`  | Location_Target_Variation | `_EPXX` (에피소드 전용만) | `MS_LightRoom_MediaPlane_Basic MS_LightRoom_MediaPlane_Pink_01_EP91` | 기본 에셋은 suffix 없음 |
| Media Player      | `MP_`  | Location_Target            | `_EPXX` (에피소드 전용만) | `MP_LightRoom_MediaPlane`                                                 | 항상 MS·MT·MPL과 세트 생성 |
| Media Texture     | `MT_`  | Location_Target            | `_EPXX` (에피소드 전용만) | `MT_LightRoom_MediaPlane`                                                 | 항상 MS·MP·MPL과 세트 생성 |
| Media Playlist    | `MPL_` | Location_Target            | `_EPXX` (에피소드 전용만) | `MPL_LightRoom_MediaPlane`                                                | 단일 소스도 항상 생성 |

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
| Animation Sequence | `AS_` | EP_S_C_ProjectCode_CHR_CharacterName | — | `AS_EP07_S08_C0010_WEVR_CHR_Daehyeon_Suit` |  |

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
| Sound Wave | `SW_` |  |  |  |  |

## Cinematic

| AssetType | Prefix | MiddleName | Suffix | Example | Note |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Level Sequence | `MSEQ_` | 콘텐츠 식별자 | `_S0X` | `MSEQ_WEVR_EP07_S08` (리니어) / `MSEQ_WEVR_PreDebut_SRTIceBucket_S01` (비리니어) | 상세는 [[FileRules/UnrealEngine/04 Cinematic]] |
| Level Sequence | `CSEQ_` | 콘텐츠 식별자 | `_S0X_C00X0` | `CSEQ_WEVR_EP07_S08_C0010` / `CSEQ_WEVR_PreDebut_SRTIceBucket_S01_C0010` | |
| Level Sequence | `SSEQ_` | 콘텐츠 식별자 | `_S0X_Type` | `SSEQ_WEVR_EP07_S08_ANIM` / `SSEQ_WEVR_PreDebut_SRTIceBucket_S01_ANIM` | 씬 단위 (Subsequence/ 내) |
| Level Sequence | `SSEQ_` | 콘텐츠 식별자 | `_S0X_C00X0_Type` | `SSEQ_WEVR_EP07_S08_C0010_ANIM` / `SSEQ_WEVR_PreDebut_SRTIceBucket_S01_C0010_ANIM` | 컷 단위 |
| Movie Render Graph | `RG_` | YYMMDD | `_자유롭게 작성` | `RG_250312_EP91_S07` |  |
| Movie Pipeline Queue | `RQ_` | YYMMDD | `_자유롭게 작성` | `RQ_250312_EP91_S07` |  |
| Movie Pipeline Primary Config | `RP_` |  |  |  |  |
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

