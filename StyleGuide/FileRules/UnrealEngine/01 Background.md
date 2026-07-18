---
tags: [style-guide, file, unreal, background]
aliases: ["UE 배경 파일 규칙"]
roles: [lighter, vfx]
---

# 🏠 언리얼 엔진 배경 파일 명명 규칙

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 라이터, VFX 아티스트
> **내용:** 언리얼 엔진 BackgroundVFX 프로젝트 내 배경 에셋의 파일 명명
> **전제:** [[StyleGuide/FileRules/01 Common Rules]]의 공통 규칙, [[11 Unreal Common]]의 공통 준수 사항을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/FileRules/01 Common Rules]] — 파일 공통 명명 규칙
> - [[09 Asset Naming]] — 프리픽스/서픽스 리스트
> - [[11 Unreal Common]] — 언리얼 공통 준수 사항
> - [[DirectoryRules/UnrealEngine/02 Background]] — 언리얼 배경 디렉토리 구조

---

## 1. 에셋 카테고리 코드

배경 에셋은 카테고리 코드 ==`BGD`==를 사용합니다.

---

## 2. 에셋 유형별 파일명

| 에셋 유형 | 프리픽스 | 예시 |
|----------|---------|------|
| StaticMesh | `SM_` | `SM_WEVR_BGD_Home_Basic_Floor.fbx` |
| Material | `M_` | `M_WEVR_BGD_Home_Basic_Wall.uasset` |
| Material Instance | `MI_` | `MI_WEVR_BGD_Home_Basic_Wall_Bright.uasset` |
| Texture | `T_` | `T_WEVR_BGD_Home_Basic_Wall_Dif.png` |

---

## 3. ExternalAsset 파일명

> [!warning] ExternalAsset 규칙
> 외부 에셋은 원본 파일명을 ==그대로 유지==합니다. 종속성이 꼬이거나 끊어지는 것을 방지하기 위함입니다.

> [!info] 파일 명명 상세
> - [[09 Asset Naming]] — 프리픽스/서픽스 전체 리스트
> - [[10 Texture Suffix]] — 텍스처 서픽스 규칙
