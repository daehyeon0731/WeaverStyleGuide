---
tags: [style-guide, file, unreal, vfx]
aliases: ["UE VFX 파일 규칙"]
roles: [vfx]
---

# ✨ 언리얼 엔진 VFX 파일 명명 규칙

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** VFX 아티스트
> **내용:** 언리얼 엔진 내 VFX 에셋의 파일 명명 규칙
> **전제:** [[StyleGuide/FileRules/01 Common Rules]]의 공통 규칙, [[11 Unreal Common]]의 공통 준수 사항을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/FileRules/01 Common Rules]] — 파일 공통 명명 규칙
> - [[09 Asset Naming]] — 프리픽스/서픽스 리스트
> - [[10 Texture Suffix]] — 텍스처 서픽스 규칙
> - [[11 Unreal Common]] — VFX 소속 규칙
> - [[DirectoryRules/UnrealEngine/06 VFX]] — 언리얼 VFX 디렉토리 구조

---

## 1. 에셋 카테고리 코드

VFX 에셋은 카테고리 코드 ==`VFX`==를 사용합니다.

---

## 2. 에셋 유형별 파일명

| 에셋 유형 | 프리픽스 | 예시 |
|----------|---------|------|
| Niagara System | `NS_` | `NS_WEVR_VFX_Rain_Heavy.uasset` |
| Niagara Emitter | `NE_` | `NE_WEVR_VFX_Rain_Heavy_Drop.uasset` |
| Material | `M_` | `M_WEVR_VFX_Rain_Heavy.uasset` |
| Material Instance | `MI_` | `MI_WEVR_VFX_Rain_Heavy_Light.uasset` |
| Texture | `T_` | `T_WEVR_VFX_Rain_Heavy_Dif.png` |
| StaticMesh | `SM_` | `SM_WEVR_VFX_Rain_Heavy_Splash.fbx` |

> [!note] VFX 전용 Prefix
> Niagara System(`NS_`), Niagara Emitter(`NE_`) 등 VFX 전용 Prefix는 그 자체로 카테고리가 식별되지만, 파이프라인 스크립트의 ==일관된 파싱 구조==를 위해 `VFX` 코드를 동일하게 적용합니다.
