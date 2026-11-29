---
tags:
  - style-guide
  - file
  - naming
aliases:
  - 파일 규칙
  - 파일명
roles:
  - all
---

# 📄 파일 공통 규칙

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 모든 작업자
> **내용:** 파일명의 공통 원칙, 구조, 구성 요소(Prefix·Project Code·Category Code·Suffix)
> **목표:** 파일명만으로 프로젝트·타입·카테고리를 즉시 식별할 수 있게 한다

---

> [!info] 관련 문서
> - [[05 Naming Rules]] — 기본 명명법 (PascalCase, 금지사항)
> - [[StyleGuide/DirectoryRules/01 Common Rules]] — 디렉토리 공통 규칙
> - [[08 Extension Rules]] — 확장자 규칙
> - [[09 Asset Naming]] — 프리픽스/서픽스 전체 리스트
> - [[10 Texture Suffix]] — 텍스처 서픽스
> - [[17 Render Guide]] — 렌더 출력 파일 명명 규칙
> - [[19 Glossary]] — EP, S, C 등 시네마틱 구분자 정의

---

## 1. 파일명 기본 원칙

파일명은 [[05 Naming Rules]]의 기본 명명법(PascalCase, 허용 문자, 금지사항)을 따릅니다.

### 1.1 `_`는 ==의미 그룹 단위의 구분자==

> [!warning] 구분자 사용 원칙
> 파이프라인 스크립트는 `split('_')`으로 파일명을 순차적으로 읽습니다.
> **파일명의 정보 순서는 절대로 바뀌어서는 안 되며, 언더스코어의 위치와 개수도 규칙을 엄격히 따라야 합니다.**

> [!success]- 적합
> `Daehyeon_Rig_v003.fbx`

> [!danger]- 부적합
> - `DaehyeonRigv003.fbx` (구분자 없음)
> - `Rig_Daehyeon_v003.mb` (순서 오류)
> - `Daehyeon__Rig____v003` (이중 언더바)

### 1.2 파일명에 ==메타데이터를 포함하지 않습니다==

> [!danger] 메타데이터 토큰 금지
> 버전, 날짜, 작업자명 등 ==메타데이터 성격의 토큰==을 파일명에 포함하지 않습니다.
>
> **금지하는 이유:**
> 1. **언리얼 엔진 리임포트 불가** — 파일명이 변경되면 언리얼 엔진이 소스 파일을 인식하지 못해 리임포트가 실패합니다. 메타데이터가 바뀔 때마다 파일명이 변경되므로 자동화 파이프라인이 깨집니다.
> 2. **에셋 가용성 저하** — 메타데이터 토큰이 추가될수록 파일명이 길어지고, 스크립트 파싱 시 불필요한 분기가 늘어납니다.
>
> 버전은 디렉토리(`Publish/v003/`, `Revision/v001/`)가, 날짜·작업자 등은 파이프라인 시스템(DB 또는 로그)이 관리합니다.

### 1.3 에셋명의 암시적 표현

> [!success]- 적합 (암시적 표현)
> - `📄MI_CharacterName_Face_Emissive`
> - `📄MI_CharacterName_Face_Bright`
> - `📄MI_CharacterName_Face_Basic`

> [!danger]- 부적합
> - `📄MI_CharacterName_Face_WayToHappy` (비직관적)

에셋 고유명사가 복수형인 경우 그대로 사용합니다 ([[05 Naming Rules#단수형 이름 사용|단수형 원칙 예외]] 참조):
- `📄SM_CharacterName_Shoes`
- `📄SM_CharacterName_TShirts`
- `📄SM_CharacterName_Glasses`

---

## 2. 파일명 기본 구조

파일명 형식은 에셋의 성격에 따라 두 가지로 분기합니다.

### 2.1 일반 에셋 파일명

에피소드·씬·컷에 종속되지 않는 에셋(캐릭터, 프랍, 배경 머티리얼, 텍스처 등)에 사용합니다.

```
Prefix_PROJECTCODE_ASSETCATEGORY_AssetName_AssetVariation_..._Suffix.ext
```

> [!example]- 예시
> **작업 파일 (DCC 씬):**
> - `MDL_WEVR_CHR_Daehyeon_Suit.ma`
> - `RIG_WEVR_CHR_Daehyeon_Suit.ma`
> - `SUR_WEVR_CHR_Daehyeon_Suit.ma`
> - `LAY_WEVR_BGD_DanceHall_Basic.ma`
>
> **퍼블리시 파일 (DCC 출력물):**
> - `SM_WEVR_CHR_Daehyeon_Suit.fbx`
> - `SK_WEVR_CHR_Daehyeon_Suit_Fullbody.fbx`
> - `GEOC_WEVR_CHR_Daehyeon_Suit_Fullbody.abc`
> - `T_WEVR_CHR_Daehyeon_Suit_Vest_Black_Dif.png`
>
> 버전은 파일명이 아닌 디렉토리(`Publish/v003/`, `Revision/v001/`)가 관리합니다.

### 2.2 시네마틱 에셋 파일명

특정 씬·컷에 종속되는 에셋(애니메이션 Alembic, 카메라 FBX 등)에 사용합니다. ==PROJECTCODE가 Prefix 바로 뒤에 오고, 그 뒤에 콘텐츠 식별 구간·씬·컷 구분자가 위치==합니다(일반 에셋과 동일하게 프로젝트코드 선행).

시리즈(에피소드 기반)와 캠페인(코드네임 기반)은 ==콘텐츠 식별 구간만 다릅니다== — 시리즈는 ==1토큰==(`EP##`), 캠페인은 ==3토큰==(`{캠페인토큰}_{카테고리}_{CT##}`)이며, 씬·컷 이하 구조는 동일합니다.

#### 시리즈 (에피소드 기반)

```
Prefix_PROJECTCODE_EPXX_SXX_CXXXX_ASSETCATEGORY_AssetName_..._Suffix.ext
```

#### 캠페인 (코드네임 기반)

```
Prefix_PROJECTCODE_{캠페인토큰}_{카테고리약자}_CTXX_SXX_CXXXX_ASSETCATEGORY_AssetName_..._Suffix.ext
```

| 구분자 | 자릿수 | 의미 |
|--------|--------|------|
| `EP` | 2자리 (`EP07`) | Episode 번호 (시리즈) |
| `{캠페인토큰}` | 코드네임(PascalCase, `PreDebut`) 또는 축약 코드(대문자 4자, `PDBT`) | 캠페인 식별 — ==모든 파일명에 포함==. 축약 코드는 선택이며 캠페인 단위 ==전부 아니면 전무== (혼용 금지, 디렉토리는 항상 코드네임) |
| `{카테고리약자}` | 3자 ==단독 토큰== (`SHF`, `MSV`) | 캠페인 콘텐츠 카테고리 — 에셋 카테고리 `_CHR_`와 동일 관용구. 구 융합(`SHF01`) 폐지 |
| `CT` | 2자리 (`CT01`) | 캠페인 콘텐츠 번호(Content) — `01`부터 +1 증가(`00` 미사용), 캠페인별×카테고리별 스코프 |
| `S` | 2자리 (`S08`) | Scene 번호 |
| `C` | 4자리 (`C0010`) | Cut 번호 (10 단위 증가, 분할 컷 5 단위, ==CT·EP 안에서 씬을 가로질러 누계==) — ==컷 범위 산출물에만== |

> [!note] 씬 범위 — 컷 구분자 생략
> 씬 전체에 적용되는 산출물(씬 범위 애니메이션·모션캡쳐 등)은 ==경로에 컷 계층이 없으므로 파일명에서도 컷 구분자(`CXXXX`)를 생략==합니다. 나머지 토큰과 순서는 위 형식 그대로입니다.
> - `AS_WEVR_EP07_S08_CHR_Daehyeon_v003.abc` (시리즈 · 씬 범위)
> - `AS_WEVR_PreDebut_SHF_CT01_S01_CHR_Daehyeon_v003.abc` (캠페인 · 씬 범위)
>
> 경로↔파일명 1:1 대응([[DirectoryRules/WeaverCinematic/01 Campaign#4.1 경로↔파일명 1:1 대응|Campaign 4.1절]])의 귀결이며, 풀 인코딩 원칙(5.2절)의 위반이 아닙니다 — 없는 계층은 담을 것이 없습니다. 상세는 [[FileRules/DCCSource/04 Animation]] 참조.

> [!example]- 시리즈 예시
> - `ANI_WEVR_EP07_S08_C0010_CHR_Daehyeon_Suit.ma`
> - `AS_WEVR_EP07_S08_C0010_CHR_Daehyeon_Suit.abc`
> - `AS_WEVR_EP07_S08_C0010_CAM.fbx`

> [!example]- 캠페인 예시
> - `ANI_WEVR_PreDebut_SHF_CT01_S01_C0010_CHR_Daehyeon.ma`
> - `AS_WEVR_PreDebut_SHF_CT01_S01_C0010_CHR_Daehyeon.abc`
> - `AS_WEVR_PreDebut_MSV_CT01_S01_C0010_CAM.fbx`

> [!note] 캠페인 토큰은 모든 파일명에 포함합니다
> 캠페인 토큰은 UE 에셋명뿐 아니라 ==DCC 파일명·WAV를 포함한 모든 파일명==에 들어갑니다. 구 "경로 전담"(DCC 파일명에서 캠페인 토큰 생략) 완화는 폐지되었습니다 — 번호제에서는 캠페인 토큰이 없으면 `PreDebut`와 `HypeUp`의 쇼츠 1호 파일명이 ==완전히 동일==해져, 캠페인 간 충돌이 우발이 아닌 ==보장==이 됩니다(납품 폴더 덮어쓰기). 축약 코드 규칙은 [[19 Glossary#시리즈 & 캠페인|Glossary]] 참조.

> [!note] 제목·날짜는 파일명에 포함하지 않는다
> 캠페인 콘텐츠의 ==제목과 공개일은 Weaver DB가 관리==하며, 파일명·디렉토리 어디에도 적지 않습니다. 콘텐츠 식별은 `{캠페인토큰}_{카테고리}_{CT##}` 구간이 담당합니다. 구 `YYYYMMDD` 날짜 디렉토리는 번호제 전환으로 은퇴했습니다 ([[19 Glossary#5. 용어 변경 이력]]). 상세는 [[DirectoryRules/WeaverCinematic/01 Campaign|Campaign]] 참조.

> [!note] 리테이크 정보
> 리테이크 정보는 파일명이 아닌 디렉토리(`Revision/v001/`)가 관리합니다.

> [!note] 일반 에셋과의 구조적 차이
> 일반 에셋과 시네마틱 에셋 모두 `Prefix_PROJECTCODE_...` 순서로, ==PROJECTCODE가 Prefix 바로 뒤==에 옵니다. 시네마틱은 그 뒤에 콘텐츠 식별 구간·씬·컷이 이어져 `Prefix_PROJECTCODE_{콘텐츠 식별 구간}_S_C_...` 형태가 됩니다. 파이프라인 스크립트가 `split('_')`으로 순차 파싱하므로 ==순서를 절대 바꿔서는 안 됩니다.== 파서는 ==PROJECTCODE 다음 토큰==이 `EP\d{2}` 패턴이면 시리즈, 아니면 캠페인으로 분기합니다.

> [!info] 렌더 출력 파일 명명
> 렌더 드라이브의 출력 파일 명명 규칙은 [[17 Render Guide]]에서 별도로 다룹니다.

---

## 3. 퍼블리시 파일 규칙

> [!note] 퍼블리시 파일이란
> `Publish/` 디렉토리에 들어가는 ==컨펌된 출력물==입니다. 작업 파일(`.ma`, `.mb`)이 아닌, DCC에서 내보낸 결과물(`.fbx`, `.abc`, `.png` 등)을 의미합니다.

### 3.1 허용 확장자

퍼블리시 파일은 ==지정된 확장자==만 허용합니다. 상세는 [[08 Extension Rules]]를 참조하세요.

| 용도 | 허용 확장자 |
|------|-----------|
| 메시 (StaticMesh, SkeletalMesh) | `.fbx` |
| 캐시 (GeoCache, Animation) | `.abc` |
| 텍스처 | `.png`, `.exr` |
| 카메라 데이터 | `.fbx` |
| 레이아웃 (배경 전용) | `.ma` |

### 3.2 프리픽스 준수

퍼블리시 파일은 반드시 ==에셋 타입에 맞는 프리픽스==를 사용해야 합니다. 작업 파일 프리픽스(`MDL_`, `RIG_`, `SUR_`)가 아닌, 출력물 프리픽스(`SM_`, `SK_`, `T_` 등)를 사용합니다.

| 출력물 | 프리픽스 | 예시 |
|--------|---------|------|
| StaticMesh | `SM_` | `SM_WEVR_PRP_Mic_Basic.fbx` |
| SkeletalMesh | `SK_` | `SK_WEVR_CHR_Daehyeon_Suit.fbx` |
| GeoCache | `GEOC_` | `GEOC_WEVR_CHR_Daehyeon_Suit_Fullbody.abc` |
| Texture | `T_` | `T_WEVR_CHR_Daehyeon_Suit_Dif.png` |
| Camera | `AS_` | `AS_WEVR_EP07_S08_C0010_CAM.fbx` |
| Layout | `LAY_` | `LAY_WEVR_BGD_DanceHall_Basic.ma` |

> 📌 [[09 Asset Naming|프리픽스 전체 리스트]]

---

## 4. ==Prefix== (접두사)

> [!note] Prefix 목적
> 이름의 가장 앞에 파일(에셋)의 ==대분류(Type)==를 Prefix로 명시하여, 파일 탐색기나 아웃라이너에서 해당 에셋의 종류를 즉시 파악할 수 있습니다.

**규칙:**
1. 모든 글자는 **대문자**
2. **4글자를 넘지 않습니다**
3. 4글자로 일부러 맞추지 않아도 됩니다
4. 숫자 접두사를 사용하지 않습니다
5. `_` 접두사를 사용한 임의 파일은 허용하지만, ==Archive·형상관리 과정에서 일괄 삭제==됩니다

> 📌 [[09 Asset Naming|프리픽스 리스트 (에셋별 상세)]]

---

## 5. ==Project Code== (프로젝트 코드)

> [!note] Project Code 목적
> Prefix 뒤에 파일을 사용한 프로젝트를 명시하여, 해당 파일이 사용된 프로젝트를 즉시 파악할 수 있습니다.

**규칙:**
1. 모든 글자는 **대문자**
2. 글자 수는 ==4자 고정==
3. 숫자로 시작하지 않습니다

> [!note] 프로젝트 코드는 ==코드네임 단위==로 부여합니다
> 각 프로덕션(시즌, 영화, 스핀오프 등)은 고유한 코드네임과 4자 코드를 가집니다. 동일 IP의 다른 프로덕션이라도 코드네임이 다르면 코드도 다릅니다.
>
> **이유 1.** 콘텐츠 파생 이름은 지역별 제목 변경, IP 확장 시 혼란을 유발합니다. 코드네임은 콘텐츠와 무관하므로 불변입니다.
> **이유 2.** 프로덕션 간 에셋 충돌은 코드네임 자체가 방지합니다. 별도의 시즌 접미사가 불필요합니다.
> **이유 3.** 코드네임-시즌 매핑은 Weaver 플랫폼 또는 어드민이 관리하며, 파일시스템에는 반영하지 않습니다.

> [!success]- 적합
> `📄T_SGPC_CHR_Daehyeon_Suit_Vest_Black_Dif.png`

> [!danger]- 부적합
> `📄T_StyleGuideProjectCode_CHR_Daehyeon_Suit_Vest_Black_Dif.png`

---

## 6. ==Asset Category Code== (에셋 카테고리 코드)

> [!note] Asset Category Code 목적
> Project Code 뒤에 에셋의 ==카테고리==를 명시하여, 같은 Prefix를 공유하는 에셋 간 소속을 즉시 식별할 수 있습니다.

**규칙:**
1. 모든 글자는 **대문자**
2. ==3자 고정==

| 코드 | 카테고리 | 비고 |
|------|----------|------|
| `CHR` | Character | 캐릭터 (리깅된 인간, 로봇 등) |
| `PRP` | Prop | 프랍 (소품, 오브젝트) |
| `BGD` | Background | 배경 (환경, 세트) |
| `VFX` | VFX | 시각 효과 |
| `CAM` | Camera | 카메라 리그/데이터 |

> [!note] 3자 고정 근거
> 1. **가독성** — 고정 길이로 파일명을 스캔할 때 카테고리 코드 뒤 에셋 이름의 시작점이 항상 일정합니다.
> 2. **VFX 호환** — VFX는 업계에서 3글자로 굳어진 약어입니다. 4자 고정 시 자연스러운 VFX 코드를 만들 수 없습니다.
> 3. **업계 선례** — VFX 파이프라인에서 3글자 에셋 카테고리 코드 체계가 검증되어 있습니다 (`chr`, `prp`, `set`, `veh`, `crt` 등).

> [!info] 카테고리 코드의 역할 — 같은 Prefix 내 소속 구분
> `SM_`(StaticMesh), `T_`(Texture), `M_`(Material) 등 여러 카테고리가 공유하는 Prefix에서 카테고리 코드가 소속을 구분합니다.
> - `SM_WEVR_CHR_...` vs `SM_WEVR_PRP_...` vs `SM_WEVR_BGD_...`
> - `T_WEVR_CHR_...` vs `T_WEVR_BGD_...`
>
> Niagara System(`NS_`), Niagara Emitter(`NE_`) 등 ==VFX 전용 Prefix==는 그 자체로 카테고리가 식별되지만, 파이프라인 스크립트의 ==일관된 파싱 구조==를 위해 `VFX` 코드를 동일하게 적용합니다.

> [!example]- 예시
> - `SM_WEVR_BGD_Home_Basic_Floor.fbx`
> - `T_WEVR_BGD_Home_Basic_Wall_Dif.png`
> - `NS_WEVR_VFX_Rain_Heavy.uasset`

---

## 7. 단독 문자 사용 금지 및 한정어 결합

[[05 Naming Rules#단독 숫자/문자 금지 및 한정어 결합 원칙]]의 공통 원칙을 따릅니다. 공식 한정어 목록, Variation 명명 규칙, 혼용 금지 등 상세 규칙은 해당 문서를 참조하세요.

> [!warning] 단독 문자 금지 이유
> - 단독 숫자는 서수인지 Variation인지 알 수 없어 **모호**합니다.
> - 일부 스크립트 언어에서 변수로 오인식될 수 있습니다.
> - 플랫폼에 따라 **정렬 문제**가 발생합니다.

**규칙:**

| 케이스 | 처리 방법 |
|--------|-----------|
| 단독 숫자 | 한정어에 붙입니다 (`_01` → `Var01`) |
| 단독 알파벳 | 대응되는 숫자로 변경 (`A`→`01`, `F`→`16`, `Z`→`26`) |
| 단독 `0` | 사용 금지 |
| 단독 특수 문자 | 사용 금지 |

> [!tip] 권장: ==설명적 이름== 우선 사용
> - ~~`AssetType_MiddleName_01`~~ → `AssetType_MiddleName_Red`
> - ~~`AssetType_MiddleName_04`~~ → `AssetType_MiddleName_Green`
> - 대량 Variation 시: `AssetType_MiddleName_Var01`

> [!tip]- 예외: 매우 흔하게 쓰는 Prefix 컨벤션
> - `Texture → T_`
> - `Material → M_`

---

## 8. ==Suffix== (접미사) — CapitalCase (첫 글자 대문자, 이후 소문자)

**규칙:**
1. ==CapitalCase== 사용
2. **4글자를 넘지 않습니다**
3. 4글자로 일부러 맞추지 않아도 됩니다
4. 숫자 접두사를 사용하지 않습니다
5. Suffix를 중복으로 사용하지 않습니다

> [!tip]- 예외
> 언리얼 엔진의 에셋 명명(예: `MI_`, `MPC_` 등)은 Suffix가 아닌 Prefix에서 타입을 구분하므로, 파일명 끝에 별도 Suffix를 붙이지 않는 경우가 있습니다.

> 📌 [[09 Asset Naming|서픽스 리스트 (에셋별 상세)]]

---

## 9. `_` 접두사 임의 파일

> [!info] 허용하지만 ==Archive·형상관리 시 일괄 삭제==
> - `_` 접두어 사용은 IT, 개발, 3D/VFX 파이프라인 전반에서 매우 일반적인 관례입니다.
> - `_` 파일은 작업자가 관리하되, **형상관리에서 제외**됩니다.
> - Archive는 보존 가치가 있는 최종 결과물을 저장하는 과정이므로, `_` 접두사 파일은 임의 성격입니다.
>
> **규칙:** 두 개 이상의 `_`을 사용하지 않습니다.
