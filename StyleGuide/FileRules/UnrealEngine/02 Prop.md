---
tags: [style-guide, file, unreal, prop]
aliases: ["UE 프랍 파일 규칙"]
roles: [lighter]
---

# 🪑 언리얼 엔진 프랍 파일 명명 규칙

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 라이터
> **내용:** 언리얼 엔진 CharacterProp 프로젝트 내 프랍 에셋의 파일 명명
> **전제:** [[StyleGuide/FileRules/01 Common Rules]]의 공통 규칙, [[11 Unreal Common]]의 공통 준수 사항을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/FileRules/01 Common Rules]] — 파일 공통 명명 규칙
> - [[09 Asset Naming]] — 프리픽스/서픽스 리스트
> - [[11 Unreal Common]] — 언리얼 공통 준수 사항
> - [[DirectoryRules/UnrealEngine/03 Prop]] — 언리얼 프랍 디렉토리 구조

---

## 1. 에셋 카테고리 코드

프랍 에셋은 카테고리 코드 ==`PRP`==를 사용합니다.

---

## 2. 에셋 유형별 파일명

| 에셋 유형 | 프리픽스 | 예시 |
|----------|---------|------|
| StaticMesh | `SM_` | `SM_WEVR_PRP_Mic_Basic.fbx` |
| SkeletalMesh | `SK_` | `SK_WEVR_PRP_Mic_Basic.fbx` |
| Material | `M_` | `M_WEVR_PRP_Mic_Basic.uasset` |
| Material Instance | `MI_` | `MI_WEVR_PRP_Mic_Basic_Silver.uasset` |
| Texture | `T_` | `T_WEVR_PRP_Mic_Basic_Dif.png` |

> [!info] 파일 명명 상세
> - [[09 Asset Naming]] — 프리픽스/서픽스 전체 리스트
> - [[10 Texture Suffix]] — 텍스처 서픽스 규칙
