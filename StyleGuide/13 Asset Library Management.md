---
tags: [style-guide, background, prop, character, unreal]
aliases: ["에셋 라이브러리 관리", "라이브러리 관리 프로젝트", "BackgroundVFX", "CharacterProp"]
roles: [modeler, rigger, vfx, pd]
---

# 🏞️ 라이브러리 관리 프로젝트

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 모델러, 텍스처 아티스트, 리거, 배경 아티스트, PD
> **내용:** 라이브러리 관리 프로젝트(BackgroundVFX, CharacterProp) 구조, 이주 절차, 에셋 스타일 가이드

---

> [!info] 관련 문서
> - [[11 Unreal Common]] — 언리얼 공통 준수 사항, 프랍 디렉토리 구조
> - [[05 Naming Rules]] — PascalCase, 금지사항
> - [[12 Server Management]] — 서버 구조
> - [[01 Quickstart]] — 배경 라이팅 톤 확인

---

## 목차

1. [라이브러리 관리 프로젝트란?](#라이브러리-관리-프로젝트란)
2. [BackgroundVFX 콘텐츠 브라우저 구조](#backgroundvfx-콘텐츠-브라우저-구조)
3. [CharacterProp 콘텐츠 브라우저 구조](#characterprop-콘텐츠-브라우저-구조)
4. [배경 이주 절차](#배경-이주-절차)
5. [배경 및 프랍 에셋 스타일 가이드](#배경-및-프랍-에셋-스타일-가이드)
6. [Level 구조](#level-구조-레벨)
7. [주의 사항](#주의-사항)

---

## 라이브러리 관리 프로젝트란?

라이브러리 관리 프로젝트는 제작이 완료된 에셋을 중앙에서 관리하고 각 시네마틱 프로젝트로 공급하는 언리얼 프로젝트입니다. 리소스 크기 관리를 위해 성격이 다른 두 프로젝트로 분리합니다.

| 프로젝트 | 포함 에셋 |
|---------|----------|
| ==BackgroundVFX== | Background + 환경 VFX (불, 비, 안개 등) |
| ==CharacterProp== | Character + Prop + 캐릭터/프랍 VFX |

제작이 완료된 모든 에셋은 ==해당 라이브러리 관리 프로젝트를 거쳐 각 시네마틱 프로젝트로 이주==되어야 합니다.

> [!danger] 편집 제한
> 라이브러리 관리 프로젝트는 전사되는 모든 프로젝트에서 상위 구조를 가지며, **에셋 작업자는 직접 편집하지 않습니다.** 수정이 필요한 경우 LDS를 통해 컨펌 후 이주합니다.

---

## BackgroundVFX 콘텐츠 브라우저 구조

```
Content/
└── Weaver/
    └── Asset/
        ├── Background/
        │   └── BackgroundName/
        │       ├── Basic/
        │       │   ├── StaticMesh/
        │       │   ├── Material/
        │       │   │   └── Utility/    (선택)
        │       │   ├── Texture/
        │       │   ├── Utility/        (선택)
        │       │   ├── ExternalAsset/ (선택 — 외부 에셋 원본 구조 반영)
        │       │   └── VFX/           (선택 — 이 배경의 기본 이펙트)
        │       │       └── FXName/
        │       │           ├── Niagara/
        │       │           ├── Material/
        │       │           ├── Texture/
        │       │           └── StaticMesh/ (선택)
        │       └── VariationName/
        │           ├── StaticMesh/
        │           ├── Material/
        │           │   └── Utility/    (선택)
        │           ├── Texture/
        │           ├── Utility/        (선택)
        │           ├── ExternalAsset/ (선택)
        │           └── VFX/           (선택 — 이 Variation 전용 이펙트)
        │               └── FXName/
        │                   ├── Niagara/
        │                   ├── Material/
        │                   ├── Texture/
        │                   └── StaticMesh/ (선택)
        ├── VFX/
        │   └── FXName/
        │       └── FXVariation/
        │           ├── Niagara/
        │           ├── Material/
        │           ├── Texture/
        │           └── StaticMesh/ (선택)
        └── Core/
            ├── Discard/
            ├── MaterialLibrary/
            │   └── Utility/
            └── Blueprint/
                ├── BlueprintLibrary/
                └── Utility/
```

---

## CharacterProp 콘텐츠 브라우저 구조

```
Content/
└── Weaver/
    └── Asset/
        ├── Character/
        │   └── CharacterName/
        │       ├── Basic/
        │       │   ├── Rig/
        │       │   ├── Animation/      ← 재사용 루프 애니메이션 (Idle, Walk 등)
        │       │   ├── Material/
        │       │   │   └── Utility/    (선택)
        │       │   ├── Texture/
        │       │   ├── Utility/        (선택)
        │       │   └── VFX/            (선택 — 기본 이펙트)
        │       │       └── FXName/
        │       │           ├── Niagara/
        │       │           ├── Material/
        │       │           ├── Texture/
        │       │           └── StaticMesh/ (선택)
        │       └── VariationName/
        │           ├── Rig/
        │           ├── Animation/
        │           ├── Material/
        │           │   └── Utility/    (선택)
        │           ├── Texture/
        │           ├── Utility/        (선택)
        │           └── VFX/            (선택 — 이 Variation 전용 이펙트)
        │               └── FXName/
        │                   ├── Niagara/
        │                   ├── Material/
        │                   ├── Texture/
        │                   └── StaticMesh/ (선택)
        ├── Prop/
        │   └── PropName/
        │       ├── Basic/
        │       │   ├── StaticMesh/
        │       │   ├── Material/
        │       │   │   └── Utility/    (선택)
        │       │   ├── Texture/
        │       │   ├── Rig/
        │       │   └── VFX/            (선택 — 기본 이펙트)
        │       │       └── FXName/
        │       │           ├── Niagara/
        │       │           ├── Material/
        │       │           ├── Texture/
        │       │           └── StaticMesh/ (선택)
        │       └── VariationName/
        │           ├── StaticMesh/
        │           ├── Material/
        │           │   └── Utility/    (선택)
        │           ├── Texture/
        │           ├── Rig/
        │           └── VFX/            (선택 — 이 Variation 전용 이펙트)
        │               └── FXName/
        │                   ├── Niagara/
        │                   ├── Material/
        │                   ├── Texture/
        │                   └── StaticMesh/ (선택)
        └── Core/
            ├── Discard/
            ├── MaterialLibrary/
            │   └── Utility/
            └── Blueprint/
                ├── BlueprintLibrary/
                └── Utility/
```

> [!note] 에셋 카테고리별 에셋 타입 디렉토리 구성
> 모든 에셋은 `AssetName/Variation` 계층을 공유하며, Variation 아래 에셋 타입 디렉토리 구성만 다릅니다.
> - ==Background==: `StaticMesh` `Material` `Texture` `Utility`(선택) `ExternalAsset`(선택)
>
> **에셋 카테고리 성격:**
> - ==Prop / Character== 단일 오브젝트 — 독립적으로 존재하는 개체
> - ==Background== 조합된 공간 — 여러 메시·레이어(Maya) 또는 서브레벨(UE)이 조합된 환경

> [!note] Background의 Rigging 처리 원칙
> 문, 엘리베이터 등 리깅이 필요한 요소는 **별도 Prop으로 분리**하여 Background의 Layout에서 배치합니다.
> - Prop 업데이트 시 참조하는 모든 Background에 자동 반영 (레퍼런스 유지)
> - Background 아티스트는 리깅 작업에서 분리됩니다
> - ==Prop==: `StaticMesh` `Material` `Texture` `Rig`
> - ==Character==: `Rig` `Animation` `Material` `Texture` `Utility`(선택)

> [!note] Character Animation
> `Animation/`에는 여러 씬에서 반복 사용하는 루프 애니메이션만 보관합니다. 시네마틱 전용 일회성 애니메이션은 작업자서버 `Animation/EP/S/C/` 디렉토리에 위치합니다.

> [!info] Core 디렉토리
> ==Core==는 에셋 제작에 직접 연관되지 않는 엔진 레벨 리소스를 관리합니다. 에셋 작업자는 원칙적으로 Core를 수정하지 않습니다.
> - `Discard/` — 레거시 에셋 보관. 호환성 유지 목적이며 신규 에셋은 추가하지 않습니다.
> - `MaterialLibrary/` — 프로젝트 전반에 사용되는 마스터 머티리얼. `Utility/`에는 참조 텍스처와 머티리얼 펑션이 위치합니다.
> - `Blueprint/` — 블루프린트 부모 클래스를 직하위에 배치. `BlueprintLibrary/`에는 매크로 라이브러리·인터페이스, `Utility/`에는 Structure·DataAsset·DataTable이 위치합니다.

---

## 공유 자원의 명명 규칙

여러 에셋이 함께 참조하는 ==머티리얼·텍스처==의 명명은 ==두 케이스로 분기==합니다.

### Case 1 — 전역 공유 (Master Material 라이브러리화)

여러 BackgroundName/Variation에서 사용되는 ==마스터 머티리얼·재사용 가능 텍스처==는 ==`Core/MaterialLibrary/`로 이동==합니다.

> [!quote] Allar UE5 Style Guide §2.8
> If your project makes use of master materials, layered materials, or any form of reusable materials or textures that do not belong to any subset of assets, these assets should be located in `Content/Project/MaterialLibrary`.

이름은 ==본질만== 표현합니다 (`M_Wood`, `M_Stone`). 공유 사실은 ==이름이 아닌 위치==(MaterialLibrary 폴더)로 표시.

### Case 2 — 단일 폴더 내 N:M (Material Instance 공유)

한 `BackgroundName/Variation/` 안에서 ==Material Instance가 여러 StaticMesh의 슬롯에 할당==되는 경우, 이름은 ==본질을 최대한 추출==합니다 (`MI_Wood`).

추출 정보원 우선순위 (T53c Asset Weaver):
1. Texture `ImportSource` 경로 토큰
2. StaticMesh의 `MaterialSlotName`
3. 기존 에셋 이름의 공통 토큰
4. 사용자 입력 (T53d UX)

위 4단계 모두 실패하면 ==`Share01` 한정어== 자동 폴백 ([[05 Naming Rules#Share 명명 규칙]]). Asset Weaver UI에서 ==빨강 색상==으로 표시되며, 사용자가 inline edit으로 ==설명적 이름==으로 교체하는 것이 권장됩니다.

> [!warning] 두 케이스의 구분
> - Case 1은 ==위치 이동==으로 해결 (`Core/MaterialLibrary/`)
> - Case 2는 ==이름 추출 시도 + Share 폴백==으로 해결
>
> 두 케이스는 ==배타적==이며, 진단은 ==참조 범위==(단일 BackgroundName vs 여러 BackgroundName)로 판단합니다.

---

## 배경 이주 절차

에셋 이주는 ==작업 단계별 3구간==으로 나뉩니다: **워크스페이스 → LDS → 라이브러리 → 각 프로젝트**

> [!info] 자동화 도구
> 아래 절차는 수동으로 수행할 수 있으며, ==Asset Weaver== 플러그인을 사용하면 1단계 임포트·빌드 작업을 자동화할 수 있습니다. 플러그인 상세 기능은 별도 툴 사용 가이드에서 다룹니다.

---

### 1단계 — 워크스페이스 → LDS (룩 컨펌)

작업자는 소스 파일(텍스처, FBX 등)을 LDS 프로젝트의 지정된 ==export 디렉토리== 이하에 배치합니다.

**1단계 처리 순서:**
1. 에셋명 스타일가이드 준수 여부 확인 및 교정
2. 블루프린트 생성
3. 텍스처·메시를 엔진으로 임포트
4. 머티리얼 라이브러리를 참고하여 머티리얼 인스턴스 빌드
5. 빌드된 머티리얼을 DataTable에 바인딩
6. DataTable을 블루프린트에 할당, 스켈레탈 메시 컴포넌트에 에셋 바인딩

**수행 시점:**

| 시점 | 목적 |
|------|------|
| 기초 모델링 완료 직후 (리깅 전) | 룩 컨펌. 리임포트 반복 및 머티리얼 값 조정 |
| 리깅 완료 후 | 리깅 에셋 구성 — 피직스, 스켈레탈 메시 머티리얼 슬롯 세팅 |
| 라이브러리/프로젝트 운영 중 | 룩 변경, 이슈 대응, 신규 베리에이션 추가 (DataTable row 추가 등) |

---

### 2단계 — LDS → 라이브러리 (최종 컨펌 후 이주)

LDS에서 룩 컨펌이 완료되면 다음 두 가지를 동시에 처리합니다.

**UE 에셋 이주:**
- LDS에서 라이브러리 프로젝트로 UE 에셋 마이그레이트

**소스 파일 복제:**
- 라이브러리 프로젝트의 ==소스 디렉토리==(Content 외부 완전 별도 경로)로 다음 파일들을 복제
  - 원본 텍스처 (LDS에서 스타일가이드 교정 완료 상태)
  - 리깅·모델링 마야 파일
  - 리깅·모델링 FBX
  - *(선택)* Substance Painter, ZBrush, Photoshop 파일

> [!note] 소스 범주 설정
> 라이브러리로 넘겨야 하는 소스 파일의 범주는 추후 Weaver Admin 설정에서 작업자별로 지정할 수 있도록 개발할 예정입니다.

**Import Source Path 재연결:**
- 라이브러리 프로젝트 내 텍스처 에셋의 import source path를 라이브러리 소스 디렉토리 경로(==상대경로==)로 변경합니다.
- 이후 소스 재임포트 시 라이브러리 소스 디렉토리를 기준으로 동작합니다.

---

### 3단계 — 라이브러리 → 각 프로젝트

라이브러리 프로젝트에서 필요한 프로젝트로 UE 에셋을 마이그레이트합니다.

> [!warning] 소스 파일 미포함
> 이 단계에서는 ==UE 에셋만== 이동합니다. 소스 파일(텍스처 원본, 마야 파일 등)은 라이브러리 소스 디렉토리에 남아 있으며 각 프로젝트로 넘어가지 않습니다.

> [!tip] 외주 애니메이션의 경우
> 애니메이션 외주 작업이 필요한 경우, 마야 에셋을 씬으로 구성하여 외주 서버로 전달합니다.

---

### Weaver의 역할

> [!info] 절차 확인 및 검증
> Weaver는 에셋의 직접 이동에 관여하지 않습니다. 에셋 이주는 작업자, VDS, 또는 Weaver 내 플러그인들이 수행하며, Weaver는 ==의사결정 및 절차 검증== 역할을 합니다.
>
> 이벤트 감지 방식(수동 체크 / VDS·SVN 레포지토리 감지 / n8n 자동화)은 현재 설계 검토 중입니다.

> [!example]- 지원사업 진행 당시 방식
> 1. 배경 제작이 완료된 후 배경 관리자가 `BackgroundProp`으로 임포트, LDS 참고해 머티리얼 구현
> 2. 시네마틱 프로젝트로 정리가 완료된 배경을 이주
> 3. 배경 수정사항 발생 시 리임포트, LDS를 참고해 해당 에셋을 `BackgroundProp`에서 수정
> 4. 시네마틱 프로젝트 및 LDS로 수정이 완료된 배경을 이주

---

## 배경 및 프랍 에셋 스타일 가이드

모든 언리얼 에셋은 [Background Class Style Guide (링크)](https://docs.google.com/spreadsheets/d/11rsxs5ax8CZBRttt2h8Qx7Y4y6HJrMnCRJs8DwSctBI/edit?gid=474840784#gid=474840784)에서 정의하는 스타일을 엄수해야 합니다.

스타일 가이드에 규정되지 않은 에셋 이름은 배경 스타일 가이드 담당자에게 문의 후 결정합니다.

> [!success]- 적합
> `📄T_DanceHall_Floor_Dif`

> [!danger]- 부적합
> `📄T_dance Hall_floor_basecolor`

에셋 이름은 ==공백 없이== 작성하며, ==PascalCase== 표기법을 사용하여 단어를 구분합니다. 계층 분리에는 ==언더바(`_`)==를 사용합니다.

---

## Level 구조 (레벨)

### 메인 레벨 규칙

> [!note] 메인 레벨 정의
> 메인 레벨은 모든 에피소드의 서브레벨들을 포함하는 ==최상위 레벨==입니다.

1. 메인 레벨은 서브레벨 외의 다른 요소를 가지지 않습니다.
2. 서브 레벨은 메인 레벨의 특정 영역이나 세부 요소를 **분리하여 담고 있는 하위 레벨**로서, ==에피소드 별로 관리==됩니다.
3. 언리얼 엔진의 메인/서브 레벨 구조는 **마야 파일의 계층 구조와 일관성을 유지**합니다.
4. 장소의 명명이 같을 때는 숫자를 Suffix에 넣습니다.

---

## 주의 사항

### 배경/프랍 공통

> [!warning] Variation 생략 금지
> 기본 배경이라도 ==AssetVariation/Basic== 디렉토리를 반드시 생성합니다. "기본이니까 Variation이 필요 없다"는 판단은 잘못된 것입니다. Basic 디렉토리 없이 에셋을 배치하면 이후 Variation 추가 시 디렉토리 구조가 무너지고, 기준 경로가 없어 파이프라인 전체에 영향을 줍니다.

> [!warning] 과도한 메시 분할 금지
> 메시를 지나치게 세분화하면 드로우콜이 급증하여 퍼포먼스가 저하됩니다. ==같은 머티리얼을 공유하는 파트는 Combine Mesh==로 합쳐서 임포트합니다. 단, 머티리얼이 다르거나 별도 제어가 필요한 파트는 분리합니다.

---

### 마야 작업자 공통 준수 사항

> [!note] 유닛 스케일
> 마야와 언리얼 엔진의 유닛을 반드시 통일합니다.
> - ==Maya==: 1 unit = **1 cm**
> - ==Unreal Engine==: 1 unit = **1 cm**
>
> 스케일이 다를 경우 임포트 후 에셋 크기가 틀어지며, 피직스 시뮬레이션과 애니메이션에도 영향을 줍니다.

> [!note] 축 방향 (Axis)
> 마야에서 작업 시 아래 방향을 기준으로 설정합니다.
> - ==Maya 업 축==: **Y-up**
> - ==언리얼 임포트 설정==: **Y-forward**
>
> 임포트 시 축 변환 옵션을 반드시 확인합니다. 설정 오류 시 에셋 전방이 틀어지며, 배경의 경우 레벨 배치 전체에 영향을 줍니다.

> [!warning] 원점(Pivot) 설정
> 에셋의 피벗(원점)은 ==월드 원점 또는 에셋의 논리적 기준점==에 맞춥니다. 모델링 과정에서 임의로 이동된 피벗은 언리얼에서 배치 시 위치 오류와 스냅 문제를 유발합니다.
> - 배경: 바닥 접지면 기준 원점
> - 프랍: 에셋의 하단 중심 기준 원점

> [!tip] 모델러 추가 체크리스트
> - [ ] 유닛 스케일 확인 (1 unit = 1 cm)
> - [ ] 업 축 확인 (Y-up)
> - [ ] 피벗 원점 확인
> - [ ] Combine Mesh 적용 여부 확인 (같은 머티리얼 파트)
> - [ ] 불필요한 히스토리·변환값 제거 (Freeze Transform, Delete History)
