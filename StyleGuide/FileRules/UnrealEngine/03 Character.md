---
tags: [style-guide, file, unreal, character]
aliases: ["UE 캐릭터 파일 규칙"]
roles: [lighter, animator]
---

# 🧑 언리얼 엔진 캐릭터 파일 명명 규칙

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 라이터, 애니메이터
> **내용:** 언리얼 엔진 CharacterProp 프로젝트 내 캐릭터 에셋의 파일 명명
> **전제:** [[StyleGuide/FileRules/01 Common Rules]]의 공통 규칙, [[11 Unreal Common]]의 공통 준수 사항을 숙지한 상태

---

> [!info] 관련 문서
> - [[StyleGuide/FileRules/01 Common Rules]] — 파일 공통 명명 규칙
> - [[09 Asset Naming]] — 프리픽스/서픽스 리스트
> - [[11 Unreal Common]] — 언리얼 공통 준수 사항
> - [[DirectoryRules/UnrealEngine/04 Character]] — 언리얼 캐릭터 디렉토리 구조

---

## 1. 에셋 카테고리 코드

캐릭터 에셋은 카테고리 코드 ==`CHR`==를 사용합니다.

---

## 2. 에셋 유형별 파일명

| 에셋 유형 | 프리픽스 | 예시 |
|----------|---------|------|
| SkeletalMesh | `SK_` | `SK_WEVR_CHR_Daehyeon_Suit.fbx` |
| AnimSequence | `AS_` | `AS_WEVR_CHR_Daehyeon_Suit_Idle.uasset` |
| Material | `M_` | `M_WEVR_CHR_Daehyeon_Suit_Face.uasset` |
| Material Instance | `MI_` | `MI_WEVR_CHR_Daehyeon_Suit_Face_Emissive.uasset` |
| Texture | `T_` | `T_WEVR_CHR_Daehyeon_Suit_Vest_Black_Dif.png` |

---

## 3. Animation 파일

> [!note] 루프 애니메이션만
> `Animation/` 디렉토리에는 여러 씬에서 반복 사용하는 ==루프 애니메이션==만 보관합니다 (Idle, Walk 등). 시네마틱 전용 일회성 애니메이션은 별도 시네마틱 파이프라인을 따릅니다.

> [!info] 파일 명명 상세
> - [[09 Asset Naming]] — 프리픽스/서픽스 전체 리스트
> - [[10 Texture Suffix]] — 텍스처 서픽스 규칙
