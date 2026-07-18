---
tags: [style-guide, quickstart, roles/rigger]
aliases: ["리거 퀵스타트", "리깅 퀵스타트"]
roles: [rigger]
---

# 🦴 리깅 퀵스타트

> [[00 Index|← 목차로 돌아가기]]
> [[01 Quickstart|← 퀵스타트 목록으로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 리깅 담당자 (내부 작업자 및 외주사)
> **내용:** 조인트 네이밍 컨벤션, 스키닝 규칙, 파이프라인 워크플로우

---

> [!info] 관련 문서 (심층 학습)
> - [[05 Naming Rules]] — 한정어 결합 원칙 (조인트 번호 표기 근거)
> - [[09 Asset Naming]] — 스켈레탈 메시, 피직스 에셋 Prefix
> - [[13 Asset Library Management]] — Character/Prop Rig 폴더 구조
> - [[18 Outsourcing Guide]] — 전체 외주 가이드

---

## 공통 준수 사항

### 사용 프로그램

- ==**Maya 2022**==

### Maya–언리얼 단위 설정

> [!note] 언리얼 엔진은 ==1 unit = 1 cm== 기준으로 작동합니다. 리깅 작업 전 단위 설정을 확인합니다.
>
> 설정 경로: `Window → Setting/Preference → Preference → Setting → Working Units → Linear` → **Centimeter**

---

## 조인트 네이밍 컨벤션

리깅 조인트명은 ==UE MetaHuman 표준==을 기반으로 한 전용 컨벤션을 따릅니다.

> [!warning] 리깅 조인트명은 에셋 파일명의 PascalCase 원칙이 적용되지 않는 예외 도메인입니다. 조인트명은 반드시 ==전체 소문자==로 작성합니다.

### 기본 형식

```
{name}{segment}_{side}
```

| 규칙 | 내용 |
|------|------|
| 대소문자 | ==전체 소문자== |
| 구분자 `_` | 방향(Side) 구분에만 사용 |
| 세그먼트 번호 | 이름에 ==직접 붙임== (`spine01`, `index02`) |
| 방향 Suffix | `_l` (좌) / `_r` (우) — 좌우 뼈에만 적용 |
| 중심 뼈 | 방향 Suffix 없음 (`root`, `pelvis`, `head`) |

### 기본 조인트 목록

> [!success]- 표준 조인트 목록
> ```
> # 중심 뼈
> root
> pelvis
> spine01   spine02   spine03
> neck01    head
>
> # 팔 (좌측 예시 — 우측은 _l → _r)
> clavicle_l
> upperarm_l   lowerarm_l   hand_l
>
> # 손가락 (좌측 예시)
> thumb01_l    thumb02_l    thumb03_l
> index01_l    index02_l    index03_l
> middle01_l   middle02_l   middle03_l
> ring01_l     ring02_l     ring03_l
> pinky01_l    pinky02_l    pinky03_l
>
> # 다리 (좌측 예시)
> thigh_l   calf_l   foot_l   ball_l
> ```

### 부적합 예시

> [!danger]- 부적합 예시
> ```
> spine_01       ← 숫자를 _로 분리 금지 (spine01이 맞음)
> index_01_l     ← 동일
> UpperArm_L     ← PascalCase 금지 (리깅 컨벤션 내 소문자 필수)
> L_upperarm     ← 방향이 Prefix에 위치 금지 (Suffix 원칙)
> ```

---

## 스키닝 규칙

> [!note] 스키닝 준수 사항
> 1. **최대 인플루언스**: 버텍스당 최대 ==4개== 조인트
> 2. **인플루언스 합산**: 각 버텍스의 웨이트 합계는 반드시 ==1.0==
> 3. **잔여 웨이트**: 0.001 미만 인플루언스는 정리합니다
> 4. **언바운드 버텍스**: 모든 버텍스는 반드시 ==하나 이상의 조인트==에 바인딩

### 스키닝 작업 순서

1. 모델 수령 후 **Freeze Transformations** 적용
2. 조인트 계층 구성 (네이밍 컨벤션 준수)
3. 스키닝 (`Skin → Bind Skin`)
4. 웨이트 페인팅 (`Mesh → Skin → Paint Skin Weights`)
5. 스키닝 완료 후 조인트를 ==바인드 포즈(Bind Pose)==로 복귀

### 스키닝 검수 체크리스트

> [!warning] 납품 전 아래 항목을 반드시 확인합니다.
> - [ ] `Mesh → Skin → Paint Skin Weights`에서 웨이트 누락(빨간 버텍스) 없음
> - [ ] Freeze Transformations 후 스키닝 진행 여부 확인
> - [ ] 버텍스당 인플루언스 최대 4개 이하
> - [ ] 모든 버텍스 바인딩 여부 확인
> - [ ] 스키닝 완료 후 바인드 포즈 복귀

---

## 언리얼 에셋 Prefix

리깅 관련 언리얼 에셋의 Prefix입니다.

| 에셋 타입 | Prefix | 예시 |
|-----------|--------|------|
| Skeletal Mesh | `SK_` | `SK_WEVR_CHR_Daehyeon_Suit_Fullbody` |
| Skeleton | `SKEL_` | `SKEL_WEVR_CHR_Daehyeon` |
| Physics Asset | `PHY_` | `PHY_WEVR_CHR_Daehyeon` |
| Animation Blueprint | `ABP_` | `ABP_WEVR_CHR_Daehyeon` |
| IK Rig Definition | `IK_` | `IK_WEVR_CHR_Daehyeon` |
| IK Retargeter | `RTG_` | `RTG_WEVR_CHR_Mocap_To_Daehyeon` |

> [!info] 전체 Prefix 목록 → [[09 Asset Naming]]

---

## 라이브러리 폴더 구조

검증이 완료된 리깅 에셋은 아래 경로에 위치합니다.

```
CharacterProp (UE 프로젝트)/
└── Content/
    └── Weaver/
        └── Asset/
            ├── Character/
            │   └── CharacterName/
            │       ├── Basic/
            │       │   └── Rig/        ← SK_, SKEL_, PHY_, ABP_ 에셋
            │       └── VariationName/
            │           └── Rig/
            └── Prop/
                └── PropName/
                    ├── Basic/
                    │   └── Rig/        ← 프랍 리깅 에셋 (해당 시)
                    └── VariationName/
                        └── Rig/
```

---

## 에셋 제작 파이프라인 개요

리깅은 모델링이 확정된 후 서피싱과 ==병렬로== 진행됩니다. Character에서는 필수, Prop에서는 선택입니다.

### Character (리깅 필수)

```
Modeling/Surfacing ──┐
                     ├──→ LDS 검증 → 라이브러리 → 시네마틱 이주
==Rigging== ─────────┘
```

| Discipline | 필수 여부 | 산출물 |
|------------|----------|--------|
| Modeling/Surfacing | 필수 | `SM_WEVR_CHR_Name_Var.fbx`, `T_WEVR_CHR_Name_Var_Dif.png` |
| ==Rigging== | 필수 | `SK_WEVR_CHR_Name_Var.fbx`, `SKEL_`, `ABP_`, `PHY_` |

### Prop (리깅 선택)

```
Modeling/Surfacing ──┐
                     ├──→ LDS 검증 → 라이브러리 → 시네마틱 이주
(선택) ==Rigging== ──┘
```

| Discipline | 필수 여부 | 산출물 |
|------------|----------|--------|
| Modeling/Surfacing | 필수 | `SM_WEVR_PRP_Name_Var.fbx`, `T_WEVR_PRP_Name_Var_Dif.png` |
| ==Rigging== | 선택 | `SK_WEVR_PRP_Name_Var.fbx` (리깅 필요 시) |

> [!note] Background에는 리깅이 없습니다
> 리깅이 필요한 배경 요소(문, 엘리베이터 등)는 별도 ==Prop으로 분리==하여 Background의 Layout에서 참조합니다 ([[13 Asset Library Management]] 참조).

> [!note] 병렬 진행
> 모델링이 확정되면 서피싱과 리깅이 동시에 진행됩니다. 모든 Discipline이 완료되어야 LDS 검증으로 넘어갑니다.

> [!note] 라이브러리 커밋
> 라이브러리 작업(UE 임포트 + SVN 커밋)은 프로젝트 내 권한 구성에 따라 담당자가 달라집니다. VDS 자동화가 예정되어 있습니다.

---

## 파이프라인 워크플로우 (리깅)

```
1. 모델 수령
   - WorkerServer의 FBX 파일 또는 LDS 프로젝트에서 수령
        ↓
2. 조인트 계층 구성
   - 네이밍 컨벤션 준수 (전체 소문자, 번호 직접 부착)
        ↓
3. 스키닝
   - Freeze Transformations 선행
   - 버텍스당 최대 4 인플루언스
   - 웨이트 합계 1.0
        ↓
4. 스키닝 검수
   - 빨간 버텍스 없음 확인
   - 바인드 포즈 복귀
        ↓
5. FBX Export
   - 리깅 완료 파일 → WorkerServer/.../FBX/
        ↓
6. LDS 임포트
   - 스켈레탈 메시 · 피직스 에셋 구성 확인
   - 룩 컨펌 (스켈레탈 메시 머티리얼 슬롯 세팅)
        ↓
7. VDS 검증 통과
        ↓
8. 라이브러리 커밋 (CharacterProp/Character/Name/Variation/Rig/)
```

---

## 납품 전 체크리스트

> [!tip] 체크리스트
> - [ ] 조인트명 전체 소문자 확인
> - [ ] 세그먼트 번호가 이름에 직접 붙어있음 (`spine01`, `index02`)
> - [ ] 방향 Suffix: `_l` / `_r` (Prefix 방향 금지)
> - [ ] Freeze Transformations 적용 후 스키닝
> - [ ] 버텍스당 인플루언스 최대 4개
> - [ ] 웨이트 누락(빨간 버텍스) 없음
> - [ ] 바인드 포즈 복귀 완료
> - [ ] FBX Export 파일명 PascalCase 준수
