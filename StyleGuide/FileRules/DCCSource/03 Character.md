---
tags: [style-guide, file, dcc, character]
aliases: ["DCC 캐릭터 파일 규칙"]
roles: [modeler, rigger, surfacing]
---

# 🧑 DCC 캐릭터 파일 명명 규칙

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 캐릭터 모델러, 리거, 서피싱 아티스트
> **내용:** DCC 작업 환경에서의 캐릭터 에셋 파일명 규칙
> **전제:** [[StyleGuide/FileRules/01 Common Rules]]의 공통 규칙을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/FileRules/01 Common Rules]] — 파일 공통 명명 규칙
> - [[09 Asset Naming]] — 프리픽스/서픽스 리스트
> - [[10 Texture Suffix]] — 텍스처 서픽스
> - [[DirectoryRules/DCCSource/04 Character]] — DCC 캐릭터 디렉토리 구조

---

## 1. 에셋 카테고리 코드

캐릭터 에셋은 카테고리 코드 ==`CHR`==를 사용합니다.

---

## 2. 작업 파일 (DCC 씬)

| Discipline | 프리픽스 | 형식 | 확장자 |
|-----------|---------|------|--------|
| Modeling | `MDL_` | `MDL_WEVR_CHR_AssetName_Var.ma` | `.ma` |
| Rigging | `RIG_` | `RIG_WEVR_CHR_AssetName_Var.ma` | `.ma` |
| Surfacing | `SUR_` | `SUR_WEVR_CHR_AssetName_Var.ma` | `.ma` |

---

## 3. 퍼블리시 파일 (DCC 출력물)

| Discipline | 프리픽스 | 형식 | 확장자 |
|-----------|---------|------|--------|
| Modeling | `SM_` | `SM_WEVR_CHR_AssetName_Var.fbx` | `.fbx` |
| Rigging | `SK_` | `SK_WEVR_CHR_AssetName_Var.fbx` | `.fbx` |
| Surfacing | `T_` | `T_WEVR_CHR_AssetName_Var_Dif.png` | `.png` |

> [!example]- 예시
> **Daehyeon 캐릭터 — Suit Variation:**
> - 모델링 작업: `MDL_WEVR_CHR_Daehyeon_Suit.ma`
> - 모델링 퍼블리시: `SM_WEVR_CHR_Daehyeon_Suit.fbx`
> - 리깅 작업: `RIG_WEVR_CHR_Daehyeon_Suit.ma`
> - 리깅 퍼블리시: `SK_WEVR_CHR_Daehyeon_Suit_Fullbody.fbx`
> - GeoCache: `GEOC_WEVR_CHR_Daehyeon_Suit_Fullbody.abc`
> - 텍스처: `T_WEVR_CHR_Daehyeon_Suit_Vest_Black_Dif.png`
