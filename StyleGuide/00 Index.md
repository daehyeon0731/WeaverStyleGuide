---
tags: [style-guide, index]
aliases: ["목차", "인덱스"]
---

# Weaver Style Guide

> [!info] 본 스타일 가이드는 Weaver 프로젝트의 작업 규칙과 파이프라인을 정의합니다.

---

## 퀵스타트

| 문서 | 설명 |
|------|------|
| [[01 Quickstart]] | 직무별 워크플로우 — 처음 읽을 문서 |

## 이념

| 문서 | 설명 |
|------|------|
| [[02 Philosophy]] | 스타일 가이드 이념 — 대원칙, 레퍼런스 |
| [[03 StyleGuide Rules]] | 스타일 가이드 핵심 규칙 |
| [[04 Document Rules]] | 문서 작성 규칙 |

## 명명 규칙

| 문서 | 설명 |
|------|------|
| [[05 Naming Rules]] | 공통 명명법 — PascalCase, 금지사항 |
| [[StyleGuide/DirectoryRules/01 Common Rules\|DirectoryRules — Common Rules]] | 디렉토리 공통 규칙, 서버별 구조, Variation 의사결정 |
| [[StyleGuide/FileRules/01 Common Rules\|FileRules — Common Rules]] | 파일명 공통 규칙 |
| [[08 Extension Rules]] | 확장자 규칙 |
| [[09 Asset Naming]] | UE 에셋 Prefix/Suffix 통합 |
| [[10 Texture Suffix]] | 텍스처 서픽스 규칙 |

### 디렉토리 규칙 — DCC

| 문서 | 설명 |
|------|------|
| [[StyleGuide/DirectoryRules/DCCSource/01 Common Rules\|DCCSource — Common Rules]] | DCC 공통 — Discipline, Publish/Revision, v/r |
| [[StyleGuide/DirectoryRules/DCCSource/02 Background\|DCCSource — Background]] | DCC 배경 구조, Variation 케이스 |
| [[StyleGuide/DirectoryRules/DCCSource/03 Prop\|DCCSource — Prop]] | DCC 프랍 구조, Variation 케이스 |
| [[StyleGuide/DirectoryRules/DCCSource/04 Character\|DCCSource — Character]] | DCC 캐릭터 구조, Variation 케이스 |
| [[StyleGuide/DirectoryRules/DCCSource/05 Animation\|DCCSource — Animation]] | DCC 애니메이션 구조 |
| [[StyleGuide/DirectoryRules/DCCSource/06 MotionCapture\|DCCSource — MotionCapture]] | DCC 모션캡쳐 구조 |

### 디렉토리 규칙 — Unreal Engine

| 문서 | 설명 |
|------|------|
| [[StyleGuide/DirectoryRules/UnrealEngine/01 Common Rules\|UnrealEngine — Common Rules]] | UE 공통 — 에셋 타입 디렉토리, Core, Developers |
| [[StyleGuide/DirectoryRules/UnrealEngine/02 Background\|UnrealEngine — Background]] | UE 배경 Content 구조 |
| [[StyleGuide/DirectoryRules/UnrealEngine/03 Prop\|UnrealEngine — Prop]] | UE 프랍 Content 구조 |
| [[StyleGuide/DirectoryRules/UnrealEngine/04 Character\|UnrealEngine — Character]] | UE 캐릭터 Content 구조 |
| [[StyleGuide/DirectoryRules/UnrealEngine/05 Cinematic\|UnrealEngine — Cinematic]] | UE 시네마틱 구조 |
| [[StyleGuide/DirectoryRules/UnrealEngine/06 VFX\|UnrealEngine — VFX]] | UE VFX 소속 규칙, 독립/내장 구조 |

### 디렉토리 규칙 — 시네마틱 공통

| 문서 | 설명 |
|------|------|
| [[StyleGuide/DirectoryRules/WeaverCinematic/01 Campaign\|WeaverCinematic — Campaign]] | 캠페인 콘텐츠 구조 — 코드네임·축약 코드, 카테고리 디렉토리 16종, 콘텐츠 번호(CT##), DCC/UE 공통 |
| [[StyleGuide/DirectoryRules/WeaverCinematic/02 Content Category\|WeaverCinematic — Content Category]] | 콘텐츠 카테고리 16종 정의·경계 해설 — 약자 설계 원칙, 추가 절차, 무음 카테고리·출력 규격 |

### 파일 규칙 — DCC

| 문서 | 설명 |
|------|------|
| [[StyleGuide/FileRules/DCCSource/01 Background\|DCCSource — Background]] | DCC 배경 파일 명명 |
| [[StyleGuide/FileRules/DCCSource/02 Prop\|DCCSource — Prop]] | DCC 프랍 파일 명명 |
| [[StyleGuide/FileRules/DCCSource/03 Character\|DCCSource — Character]] | DCC 캐릭터 파일 명명 |
| [[StyleGuide/FileRules/DCCSource/04 Animation\|DCCSource — Animation]] | DCC 애니메이션 파일 명명 |
| [[StyleGuide/FileRules/DCCSource/05 MotionCapture\|DCCSource — MotionCapture]] | DCC 모션캡쳐 파일 명명 |

### 파일 규칙 — Unreal Engine

| 문서 | 설명 |
|------|------|
| [[StyleGuide/FileRules/UnrealEngine/01 Background\|UnrealEngine — Background]] | UE 배경 파일 명명 |
| [[StyleGuide/FileRules/UnrealEngine/02 Prop\|UnrealEngine — Prop]] | UE 프랍 파일 명명 |
| [[StyleGuide/FileRules/UnrealEngine/03 Character\|UnrealEngine — Character]] | UE 캐릭터 파일 명명 |
| [[StyleGuide/FileRules/UnrealEngine/04 Cinematic\|UnrealEngine — Cinematic]] | UE 시네마틱 파일 명명 |
| [[StyleGuide/FileRules/UnrealEngine/05 VFX\|UnrealEngine — VFX]] | UE VFX 파일 명명 |

### 에셋 구성 — Unreal Engine

| 문서 | 설명 |
|------|------|
| [[StyleGuide/AssetComposition/UnrealEngine/01 Common\|AssetComposition — Common]] | 에셋 결합 체인, 독립/공유, `Share##`, 혼재 케이스 (공통) |
| [[StyleGuide/AssetComposition/UnrealEngine/02 Background\|AssetComposition — Background]] | 배경 결합 체인 + 다이어그램 |
| [[StyleGuide/AssetComposition/UnrealEngine/03 Character\|AssetComposition — Character]] | 캐릭터 결합 체인 (종점 Blueprint 조립) + 다이어그램 |
| [[StyleGuide/AssetComposition/UnrealEngine/04 Prop\|AssetComposition — Prop]] | 프랍 결합 체인 + 다이어그램 |

## 에셋 관리

| 문서 | 설명 |
|------|------|
| [[11 Unreal Common]] | 언리얼 엔진 공통 규칙, 에셋 카테고리 스코핑 |
| [[12 Server Management]] | 서버 구성과 에셋 흐름 |
| [[13 Asset Library Management]] | 에셋 라이브러리 관리 프로젝트 (BackgroundVFX, CharacterProp) |
| [[14 Media Rules]] | 미디어 에셋 관리 |

## 프로덕션

| 문서 | 설명 |
|------|------|
| [[Cinematic Structure]] | 시네마틱 프로젝트 구조, 시퀀서, 레벨 |
| [[Sequencer Naming and Color]] | 시퀀서 트랙 컬러 규칙 |
| [[17 Render Guide]] | 렌더링 드라이브 — 디시플린별 폴더 구조, 버전, 후반 작업 |
| [[Pipeline Overview]] | 시네마틱 파이프라인 개요·도식 — 소스→빌드→시퀀서 계층 |
| [[Layout Pipeline]] | 레이아웃 파이프라인 — 씬 준비 (이주, 레벨 구성, 블로킹) |
| [[Animation Pipeline]] | 애니메이션 파이프라인 — 취득 방식, 데이터 플로우, Export |
| [[Camera Pipeline]] | 카메라 파이프라인 — DCC 규칙, UE 임포트(키 이식), MOV 오버레이 |
| [[VFX Pipeline]] | VFX 파이프라인 — 구조 골격 (SSEQ·트랙 구성 추후) |
| [[Lighting Pipeline]] | 라이팅 파이프라인 — 혼합 배치 확정 (서브레벨 베이스 + SSEQ Spawnable/Possessable) |
| [[Render Composite and Post]] | 렌더·합성 파이프라인 — 데이터 흐름 골격 (정본: 17) |
| [[Sound Data]] | 사운드·컬러 파이프라인 — 타이밍 마스터 원칙 + 후반 골격 |
| [[Motion Capture Pipeline]] | 모션캡쳐 파이프라인 — 레코딩 데이터 배치·재촬영 관리·타임코드·시네마틱 전환 |
| [[Production SOP]] | 시네마틱 제작 SOP — 스텝별 데이터 이동 |
| [[Decision SOP]] | 시네마틱 의사결정 SOP — 컷 × 공정 제출·리뷰·상태 전이 |

## 직무별 퀵스타트

| 문서 | 설명 |
|------|------|
| [[21 Quickstart Modeler]] | 모델링 & 텍스처링 — 규칙, 워크플로우, 납품 포맷 |
| [[22 Quickstart Rigger]] | 리깅 — 조인트 컨벤션, 스키닝 규칙, 워크플로우 |
| [[23 Quickstart Animator]] | 애니메이팅 — 카메라 설정, 타임라인, 납품 포맷 |
| [[24 Quickstart VFX]] | VFX — 소속 분류, 폴더 구조, 워크플로우 |
| [[25 Quickstart Lighter]] | 라이팅 & 렌더 — 레벨 구성, 렌더 드라이브 규칙 |
| [[26 Quickstart Compositor]] | 합성 — 렌더 수령, 미디어 에셋, 납품 워크플로우 |

## 의사결정

| 문서 | 설명 |
|------|------|
| [[50 Decision Philosophy]] | 위버 의사결정 이념 |
| [[51 Decision Pipeline]] | 퀄리티 의사결정 — 자리·리뷰 체인·상태 모델·반려·배정·조직 |
| [[52 Schedule Decision]] | 일정 의사결정 — 날짜 구조·쿠션·초과 확인·상신·공정 초과 작업물 |
| [[53 Production Phases]] | 제작 단계 — Phase 0~3 산출물·참여·전환 조건 |
| [[Decision SOP]] | 시네마틱 의사결정 SOP — 51의 시네마틱 인스턴스 |

## 플러그인 개발

| 문서 | 설명 |
|------|------|
| [[20 Plugin Development]] | 플러그인 공통 개발 컨벤션 — Config 구조, UI 패턴 |

## 협업 & 참조

| 문서 | 설명 |
|------|------|
| [[18 Outsourcing Guide]] | 외주 가이드 |
| [[19 Glossary]] | 용어집 — 핵심 용어 정의 및 폐기 용어 목록 |
| [[CONTRIBUTING]] | 기여 가이드 — 이슈·PR·리뷰 절차 |
| [[CHANGELOG]] | 스타일 가이드 버전 로그 — Major/Minor/Patch |

---

## 전체 문서 목록

```dataview
TABLE aliases AS "별칭", tags AS "태그"
FROM "StyleGuide"
WHERE file.name != "00 Index"
SORT file.name ASC
```

---

## 레퍼런스

- [ue5-style-guide](https://github.com/Allar/ue5-style-guide)
- [Class & Prefix Style Guide (스프레드시트)](https://docs.google.com/spreadsheets/u/0/d/11rsxs5ax8CZBRttt2h8Qx7Y4y6HJrMnCRJs8DwSctBI/edit)
