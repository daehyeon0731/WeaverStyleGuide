---
tags: [style-guide, plugin, development]
aliases: ["플러그인 개발"]
roles: [all]
---

# 플러그인 개발 (Plugin Development)

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** Weaver 플러그인 개발자
> **내용:** Weaver 플러그인 공통 개발 컨벤션 — Config 구조, 스키마, 유효성 검사

---

> [!info] 이 문서의 목적
> Weaver 생태계의 모든 플러그인(WeaverTools, AssetWeaver, CineWeaver 등)이 따르는 공통 개발 컨벤션을 정의합니다.

---

## 1. Config 파일 컨벤션

### 구조

모든 Weaver 플러그인은 동일한 Config 파일 구조를 따릅니다.

```
Plugins/{PluginName}/
└── Config/
    ├── {ConfigName}_default.json   ← 배포본 (Weaver 기본 룰, 읽기전용 취급)
    └── {ConfigName}_custom.json    ← 사용자 커스텀 (없으면 default fallback)
```

**예시**

| 플러그인 | 기본값 파일 | 커스텀 파일 |
|---------|------------|------------|
| WeaverTools | `WeaverNaming_default.json` | `WeaverNaming_custom.json` |
| AssetWeaver | `AssetWeaver_default.json` | `AssetWeaver_custom.json` |
| CineWeaver | `CineWeaver_default.json` | `CineWeaver_custom.json` |

### 원칙

- `_default.json` — 플러그인과 함께 배포. Weaver 기본 룰을 담습니다. 플러그인 업데이트 시 교체됩니다.
- `_custom.json` — 사용자가 직접 생성·편집. 플러그인 업데이트 시 건드리지 않습니다.

### 로드 우선순위

`_custom.json`이 존재하면 우선 사용하고, 없으면 `_default.json`으로 fallback합니다. 이렇게 고른 **공유 base** 위에, 프로젝트별 오버레이 파일 `{ConfigName}_<CODE>.json`을 `Project.Codes` 순서로 머지합니다 (파일이 있으면 해당 프로젝트 엔트리를 덮어씀).

```python
base = load(custom if custom.exists() else default)
for code in base["Project"]["Codes"]:               # 예: ["WEVR", "IRIS"]
    pf = plugin_dir / f"Config/{ConfigName}_{code}.json"
    if pf.exists():
        base["Paths"]["Projects"][code] = load(pf)  # 오버레이가 인라인을 덮어씀
```

> [!info] 공유 base ↔ 프로젝트 오버레이 분리
> 공유 설정(Prefix·전역 TextureSuffix·Hierarchy·Organize·DefaultMasterMaterial)은 `_default.json`에, 프로젝트 차이(AssetRoot·CategoryCodes·MasterMaterial·프로젝트 TextureSuffix)는 `{ConfigName}_<CODE>.json`에 둡니다. base의 `Paths.Projects`는 비워 둬 **드리프트를 방지**합니다. 이 머지는 Python 로더(`config._load_raw`)와 C++ 로더(`SMaterialSuggesterWidget::LoadConfigValues`)에 동일하게 구현돼 있습니다.

### 사용자 커스텀 방법

1. `_default.json`을 복사해 같은 디렉토리에 `_custom.json`으로 저장합니다.
2. 자신의 파이프라인에 맞게 값을 수정합니다.
3. 플러그인을 재로드하면 적용됩니다.

> [!tip] 팀 공유
> 플러그인이 프로젝트 `Plugins/` 디렉토리 안에 있는 경우, `_custom.json`을 git에 포함하면 팀 전체가 동일한 설정을 공유할 수 있습니다.

---

## 2. WeaverNaming Config 스키마

`WeaverNaming_default.json` / `WeaverNaming_custom.json`의 스키마입니다. 4개 도메인으로 구성됩니다.

### 2.1. project

프로젝트 코드 목록. 플러그인 UI의 콤보박스 항목을 자동 생성합니다.

```json
"Project": {
  "Codes": ["WEVR"]
}
```

### 2.2. naming

에셋 명명 규칙. `prefix`와 `texture_suffix`로 구성됩니다. 출처: [[09 Asset Naming]], [[10 Texture Suffix]]

**prefix** — 에셋 클래스 → Prefix 매핑

```json
"Naming": {
  "Prefix": {
    "Level_Persistent": "ML_",
    "Level_Sub":        "SL_",

    "Material":                    "M_",
    "MaterialInstance":            "MI_",
    "MaterialFunction":            "MF_",
    "MaterialParameterCollection": "MPC_",
    "PhysicalMaterial":            "PM_",
    "MaterialLayerBlend":          "MLB_",
    "MaterialLayer":               "MLY_",
    "MaterialLayerInstance":       "MLI_",
    "PostProcessMaterial":         "PPM_",
    "PostProcessMaterialInstance": "PPMI_",

    "Texture":             "T_",
    "VirtualTexture":      "T_",
    "RenderTarget":        "RT_",
    "TextureLightProfile": "IES_",
    "TextureCube":         "HDRI_",
    "Texture2DArray":      "T2DA_",

    "SkeletalMesh":       "SK_",
    "GeometryCache":      "GEOC_",
    "StaticMesh":         "SM_",
    "PhysicsAsset":       "PHY_",
    "Skeleton":           "SKEL_",
    "AnimationBlueprint": "ABP_",
    "PoseAsset":          "PA_",
    "IKRig":              "IK_",
    "IKRetargeter":       "RTG_",
    "ManusSkeleton":      "MNSK_",
    "AnimationSequence":  "AS_",

    "BlueprintClass":          "BP_",
    "BlueprintComponent":      "BPC_",
    "WidgetBlueprint":         "WBP_",
    "Structure":               "ST_",
    "Enumeration":             "E_",
    "BlendSpace":              "BS_",
    "BlendSpace1D":            "BS1D_",
    "BlueprintFunctionLibrary": "BPFL_",

    "NiagaraSystem":              "NS_",
    "NiagaraEmitter":             "NE_",
    "NiagaraSimCache":            "NSC_",
    "NiagaraParameterCollection": "NPC_",
    "ParticleCascade":            "PS_",

    "SoundWave": "SW_",

    "FileMediaSource": "FMS_",
    "MediaPlayer":     "MP_",
    "MediaTexture":    "MT_",
    "MediaPlaylist":   "MPL_",

    "ColorCurve":   "C_",
    "CurveAtlas":   "CA_",
    "CurveTable":   "CT_",
    "DataTable":    "DT_",
    "Land":         "FT_",
    "LandscapeLayer": "LL_",

    "LevelSequence_Master":      "MSEQ_",
    "LevelSequence_Cut":         "CSEQ_",
    "LevelSequence_Scene":       "SSEQ_",
    "MovieRenderGraph":          "RG_",
    "MoviePipelineQueue":        "MRQ_",
    "MoviePipelinePrimaryConfig": "MRP_",
    "ConsoleVariableCollection": "CVC_",

    "EditorUtilityBlueprint": "EUBP_",
    "EditorUtilityWidget":    "EUW_",
    "InterchangePipeline":    "ICPL_",
    "AnimSeqExportOption":    "ASEO_",

    "FleshAsset":        "FA_",
    "DataFlowAsset":     "DF_",
    "GeometryCollection": "GC_",

    "ActorFoliage":       "AF_",
    "LandscapeGrassType": "LGT_",
    "StaticMeshFoliage":  "SMF_"
  }
}
```

**texture_suffix** — 텍스처 용도 → Suffix + 허용 별칭 매핑

`aliases`는 검증 시 잘못된 suffix를 감지하고 canonical suffix로 교정 제안하는 데 사용합니다. 출처: [[10 Texture Suffix]]

```json
  "TextureSuffix": {
    "Diffuse":    { "Suffix": "_Dif", "Aliases": ["dif", "Alb", "Albedo", "albedo", "BaseColor", "basecolor", "BC", "Diffuse", "diffuse", "difuse", "Base", "D", "Col"] },
    "Metallic":   { "Suffix": "_Met", "Aliases": ["Metalic", "met"] },
    "Specular":   { "Suffix": "_Spe", "Aliases": ["specular", "spe", "spc"] },
    "Roughness":  { "Suffix": "_Rou", "Aliases": ["Roughness", "roughness", "rou", "rough", "Rough"] },
    "Normal":     { "Suffix": "_Nor", "Aliases": ["N", "Normal", "normal", "nor"] },
    "Alpha":      { "Suffix": "_Alp", "Aliases": ["Alpha", "alpha", "alp", "al", "AL", "Al", "opacity", "opa", "Opa", "Translucent", "translucent"] },
    "AO":         { "Suffix": "_AO",  "Aliases": ["AmbientOcclusion", "ambientocclusion", "ao", "Ao", "aO"] },
    "ORM":        { "Suffix": "_ORM", "Aliases": ["orm"] },
    "Bump":       { "Suffix": "_Bum", "Aliases": ["bum"] },
    "Emissive":   { "Suffix": "_Emi", "Aliases": ["emissive", "emi"] },
    "Mask":       { "Suffix": "_Mas", "Aliases": ["mask", "Mask", "Mas", "mas"] },
    "Glossiness": { "Suffix": "_Glo", "Aliases": ["glossiness", "glo", "glossy"] }
  }
```

### 2.3. hierarchy

에셋 클래스 → 목적지 서브디렉토리 매핑. 현재 콘텐츠 브라우저 경로가 root입니다.

**역방향 구조** — 키가 목적지 경로, 값이 해당 경로로 이동할 에셋 클래스 목록입니다. 출처: [[DirectoryRules/UnrealEngine/01 Common Rules]], [[11 Unreal Common]]

```json
"Hierarchy": {
  "StaticMesh":     ["StaticMesh"],
  "Rig":            ["SkeletalMesh", "GeometryCache", "Skeleton", "PhysicsAsset",
                     "AnimBlueprint", "PoseAsset", "IKRig", "IKRetargeter"],
  "Animation":      ["AnimSequence"],
  "Material":       ["Material", "MaterialInstanceConstant"],
  "Material/Utility": ["MaterialFunction", "MaterialParameterCollection",
                       "MaterialLayer", "MaterialLayerBlend", "MaterialLayerInstance"],
  "Texture":        ["Texture2D", "VirtualTexture"],
  "Niagara":        ["NiagaraSystem", "NiagaraEmitter", "NiagaraSimCache"],
  "Utility":        ["DataTable", "DataAsset", "CurveLinearColor", "CurveTable"]
}
```

> [!warning] 중복 클래스 타입 금지
> 동일한 클래스 타입이 두 개 이상의 키에 선언되면 Organize Asset Hierarchy 노드가 실행되지 않습니다. 플러그인 시작 시 및 노드 실행 시도 시 `EditorDialog`로 어떤 클래스가 어느 키에서 충돌하는지 표시합니다.

### 2.4. paths

경로 선언. `Shared`(프로젝트 공통)와 `Projects`(프로젝트별)로 구성됩니다. 출처: [[DirectoryRules/UnrealEngine/02 Background]], [[DirectoryRules/UnrealEngine/03 Prop]], [[DirectoryRules/UnrealEngine/04 Character]], [[DirectoryRules/UnrealEngine/06 VFX]], [[DirectoryRules/UnrealEngine/01 Common Rules]]

`Projects`의 키는 `Project.Codes`에 선언된 코드와 일치해야 합니다. 불일치 시 플러그인 시작 시 경고를 표시합니다. 각 프로젝트 엔트리는 ==오버레이 파일 `WeaverNaming_<CODE>.json`==에 두고, base의 `Paths.Projects`는 비웁니다(위 [[#로드 우선순위]] 머지 참조).

각 프로젝트는 ==단일 `AssetRoot` 앵커== 위에서 모든 경로를 도출합니다. `AssetRoot`는 **카테고리 직전까지의 모든 경로**를 흡수하므로, 프로젝트마다 깊이가 달라도(예: IRIS는 `Asset` 폴더 없이 `/Game/IRIS` 직하) 동일 코드로 처리됩니다. 카테고리 이후 Variation 깊이는 `AssetVariationDepth`로 조정합니다. (구조: `{AssetRoot}/{Category}/{Variation×depth}/…`)

`WeaverNaming_default.json` (공유 base — `Projects`는 빈 채):

```json
"Paths": {
  "DefaultMasterMaterial": "/AssetWeaver/Material/MM_Default",
  "Shared": {},
  "Projects": {}
}
```

`WeaverNaming_WEVR.json` (오버레이 — 파일 루트가 곧 프로젝트 엔트리):

```json
{
  "ProjectName": "Weaver",
  "AssetRoot": "/Game/Weaver/Asset",
  "AssetVariationDepth": 2,
  "Categories": ["Character", "Prop", "Background", "VFX"],
  "CategoryCodes": { "Character": "CHR", "Prop": "PRP", "Background": "BGD", "VFX": "VFX" },
  "MasterMaterialFolder": "/AssetWeaver/Core/MaterialLibrary",
  "MasterMaterialNamePattern": "MM_{ProjectCode}_CORE_{Category}"
}
```

`WeaverNaming_IRIS.json` (오버레이 — 프로젝트 전용 `TextureSuffix` 포함):

```json
{
  "ProjectName": "IRIS",
  "AssetRoot": "/Game/IRIS",
  "AssetVariationDepth": 2,
  "Categories": ["Character", "Prop", "Background", "VFX"],
  "CategoryCodes": { "Character": "CH", "Prop": "PRP", "Background": "BG", "VFX": "VFX" },
  "TextureSuffix": {
    "Diffuse":   { "Suffix": "_DIF", "ParameterName": "BaseColor Texture" },
    "Roughness": { "Suffix": "_ROG", "ParameterName": "Roughness Texture" },
    "Emissive":  { "Suffix": "_EMS", "ParameterName": "Emissive Texture" }
  },
  "MasterMaterialFolder": "Core/MaterialLibrary",
  "MasterMaterialNamePattern": "MM_IRIS_CORE_{Category}"
}
```

> [!info] 프로젝트 전용 `TextureSuffix` (선택)
> 프로젝트가 자체 텍스처 suffix 규약을 쓰면 엔트리에 `TextureSuffix`를 둡니다. 존재 시 전역 `Naming.TextureSuffix`를 **대체**(merge 아님)하며, 매칭·sRGB 교정·머티리얼 빌드가 이 맵을 씁니다. 예: **IRIS는 전부 대문자 + 고유 약어**(`_DIF`/`_NOR`/`_ROG`/`_MET`/`_SPC`/`_AO`/`_HIG`/`_EMS`/`_OPC`/`_OPM`/`_MSK`/`_ORM`) — 해당 프로젝트 자체 SOP 정본. 전역 PascalCase(`_Dif`…)는 WEVR 등 미정의 프로젝트가 사용. `ParameterName`은 해당 프로젝트 마스터가 노출해야 할 계약입니다.

#### 마스터 머티리얼 도출

마스터(부모) 머티리얼 경로는 `{MasterMaterialFolder}/{MasterMaterialNamePattern}`으로 도출하며, 다음 토큰을 치환합니다.

| 토큰 | 치환 값 | 예 (WEVR / Character) |
|------|---------|----------------------|
| `{ProjectCode}` | `Projects`의 키 | `WEVR` |
| `{Category}` | 카테고리 디렉토리명 | `Character` |
| `{CategoryCode}` | `CategoryCodes`의 축약 코드 (없으면 디렉토리명 폴백) | `CHR` |

- ==`MasterMaterialFolder`가 `/`로 시작하면 절대(마운트 루트) 경로==로 보고 `AssetRoot`를 **무시**합니다. 그 외에는 `{AssetRoot}/{MasterMaterialFolder}/…`로 앵커합니다.
  - **WEVR**: 마스터를 플러그인 콘텐츠에 두므로 `MasterMaterialFolder = /AssetWeaver/Core/MaterialLibrary`(절대) → `/AssetWeaver/Core/MaterialLibrary/MM_WEVR_CORE_Character`. 에셋 본체(`AssetRoot = /Game/Weaver/Asset`)와 마스터 위치가 분리됩니다.
  - **IRIS**: `MasterMaterialFolder = Core/MaterialLibrary`(상대) → `/Game/IRIS/Core/MaterialLibrary/MM_IRIS_CORE_Prop`.
- 마스터 머티리얼은 ==각 마운트의 `Core/MaterialLibrary/` 이하==에 둡니다 ([[09 Asset Naming#Material]], [[13 Asset Library Management]]).
- 이름은 `MM_{ProjectCode}_CORE_{Category}` 규약. 두 프로젝트 모두 `CORE` 고정 리터럴 + 풀 카테고리명. 예: `MM_WEVR_CORE_Character`, `MM_IRIS_CORE_Prop`. CategoryCode(CHR/PRP 등)는 텍스처·에셋 파일명 전용.

> [!info] DefaultMasterMaterial — 플러그인 폴백
> 프로젝트 마스터 머티리얼을 못 찾으면, Material Builder는 ==경고 후 사용자 확인(예/아니오)==을 거쳐 `Paths.DefaultMasterMaterial`(플러그인 내장 마스터, 마운트 경로 `/AssetWeaver/…`)로 빌드합니다. 미설정이면 폴백 없이 중단합니다.

#### 마스터 머티리얼 파라미터·스위치 규약

마스터 머티리얼은 다음 규약을 따릅니다. Material Instance 빌드 시 이 이름들을 기준으로 텍스처를 주입하고 스위치를 후처리합니다.

- ==텍스처 파라미터명== = **머티리얼 핀 이름(PascalCase·무공백) + ` Texture`**. `Naming.TextureSuffix[].ParameterName`이 단일 계약이며, 마스터는 이 이름들을 정확히 노출해야 합니다.
  - 예: `BaseColor Texture`, `Normal Texture`, `Roughness Texture`, `AmbientOcclusion Texture`, `ORM Texture`. (AO는 스타일가이드 무공백 원칙에 따라 `Ambient Occlusion`이 아닌 `AmbientOcclusion`)
- ==스태틱 스위치==는 핀마다 두 종류:
  - `Use {Feature}` — 피처 enable. **기본 True**, 빌드가 건드리지 않음.
  - `Use {Feature} Texture` — 텍스처 라우트. 기본 True로 두되, ==빌드 후 그 슬롯이 여전히 코어 콘텐츠 기본(플레이스홀더) 텍스처를 가리키면 False로 끔==. 실제 텍스처가 들어간 슬롯만 True로 남습니다.
- "코어 콘텐츠 기본" 판정 = 슬롯의 텍스처가 마스터의 `Core/` 서브트리(또는 플러그인 마스터의 콘텐츠 루트) 안에 있는지로 결정합니다.
