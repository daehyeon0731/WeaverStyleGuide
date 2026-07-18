---
tags: [style-guide, file, dcc, background]
aliases: ["DCC 배경 파일 규칙"]
roles: [modeler, surfacing, layout]
---

# 🏠 DCC 배경 파일 명명 규칙

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 배경 모델러, 서피싱 아티스트, 레이아웃 아티스트
> **내용:** DCC 작업 환경에서의 배경 에셋 파일명 규칙
> **전제:** [[StyleGuide/FileRules/01 Common Rules]]의 공통 규칙을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/FileRules/01 Common Rules]] — 파일 공통 명명 규칙
> - [[09 Asset Naming]] — 프리픽스/서픽스 리스트
> - [[10 Texture Suffix]] — 텍스처 서픽스
> - [[DirectoryRules/DCCSource/02 Background]] — DCC 배경 디렉토리 구조

---

## 1. 에셋 카테고리 코드

배경 에셋은 카테고리 코드 ==`BGD`==를 사용합니다.

---

## 2. 작업 파일 (DCC 씬)

| Discipline | 프리픽스 | 형식 | 확장자 |
|-----------|---------|------|--------|
| Modeling | `MDL_` | `MDL_WEVR_BGD_AssetName_Var.ma` | `.ma` |
| Surfacing | `SUR_` | `SUR_WEVR_BGD_AssetName_Var.ma` | `.ma` |
| Layout | `LAY_` | `LAY_WEVR_BGD_AssetName_Var.ma` | `.ma` |

> [!note] 작업 파일과 버전
> 작업 파일은 버전을 파일명에 포함하지 않습니다. 버전은 디렉토리 구조(`Publish/v003/`, `Revision/v001/`)가 관리합니다.

---

## 3. 퍼블리시 파일 (DCC 출력물)

| Discipline | 프리픽스 | 형식 | 확장자 |
|-----------|---------|------|--------|
| Modeling | `SM_` | `SM_WEVR_BGD_AssetName_Var.fbx` | `.fbx` |
| Surfacing | `T_` | `T_WEVR_BGD_AssetName_Var_Dif.png` | `.png` |
| Layout | `LAY_` | `LAY_WEVR_BGD_AssetName_Var.ma` | `.ma` |

> [!example]- 예시
> **DanceHall 배경 — Basic Variation:**
> - 작업: `MDL_WEVR_BGD_DanceHall_Basic.ma`
> - 퍼블리시: `SM_WEVR_BGD_DanceHall_Basic.fbx`
> - 텍스처: `T_WEVR_BGD_DanceHall_Basic_Wall_Dif.png`
> - 레이아웃: `LAY_WEVR_BGD_DanceHall_Basic.ma`
