---
tags: [style-guide, meta, changelog]
aliases: ["변경 이력", "버전 이력"]
---

# CHANGELOG

> [[00 Index|← 목차로 돌아가기]]

Weaver StyleGuide 문서의 주요 변경 이력입니다.

> [!info] 포맷 규약
> 버전은 [Semantic Versioning](https://semver.org/) 을 참고하되 **문서 범위**에서 적용합니다.
> - **Major (x.0.0)**: 규칙의 근본적 변경 — 기존 에셋·파일을 rename해야 하는 수준 (명명 토큰 체계, 서버 구조)
> - **Minor (0.x.0)**: 신규 섹션·규칙 추가, 비파괴적 확장
> - **Patch (0.0.x)**: 오타, 링크 정비, 경미한 명확화
>
> 변경 그룹: `Added`(신규), `Changed`(변경), `Deprecated`(곧 폐기), `Removed`(제거), `Fixed`(수정)

---

## [Unreleased]

### Added — 2026-07-18
- 컬러 그레이딩 ==최종 편집 소관== 확정 + 합성 툴체인 방향 확정 — 합성은 렌더 드라이브 소스 기준(언리얼 무관)으로 Nuke 등에서 수행, 소스 해석·구성은 ==Nuke용 CineWeaver 플러그인==(개발 예정)이 담당. [[37 Sound Color Pipeline]], [[36 Render Composite Pipeline]], [[26 Quickstart Compositor]]
- 파이프라인 내 사운드 역할 ==확정== — 컷 WAV는 ==가이드 오디오==(타이밍 마스터 + 이펙트·렌더본 확인용)이며 파이널 사운드 아님. 사운드 믹싱은 ==최종 편집 소관==(시네마틱 파이프라인 범위 밖). [[37 Sound Color Pipeline]]
- 시네마틱 라이팅 배치 방식 ==확정== (T27 해소) — 혼합: 기본 배경 라이트=`SL_LGT` 서브레벨, 연출 라이트(캐릭터 키/림/필)=`SSEQ_LGT` ==Spawnable==, 레벨 기존 라이트·환경 요소의 컷별 조절===Possessable== 트랙. [[35 Lighting Pipeline]], [[15 Cinematic]], [[25 Quickstart Lighter]]
- ==34~37 골격 신설== — 30번대 대역 완성(구조 우선). 34 VFX(SSEQ·트랙 구성 의도적 비움, `FX`→`VFX` 정본 표기), 35 라이팅(배치 방식 검토 중 플래그), 36 렌더/합성(v/t 흐름 골격, 정본=17), 37 사운드/컬러(타이밍 마스터 원칙 + 믹싱·그레이딩 추후). [[34 VFX Pipeline]], [[35 Lighting Pipeline]], [[36 Render Composite Pipeline]], [[37 Sound Color Pipeline]]
- ==33 Camera Pipeline== 신설 — DCC 카메라 규칙(최상위 계층·Film Back·키 ±15) → Export 산출물 2종(CAM FBX·참조 MOV) → UE 임포트 흐름(임시 임포트→키 −5 이식→FocalLength 삭제→임시 정리→Spawnable CineCamera) → MOV 오버레이(MS/MP/MT 체인). 검토 중 2건 플래그: 시퀀서 핸들 −5↔Export ±15 정합, 오버레이 MPL 미생성 vs 14 4종 세트. [[33 Camera Pipeline]]
- ==31 Layout Pipeline== 신설 — 씬 준비 스테이지: 에셋 이주 → 레벨 구성(ML/SL) → 레이아웃/블로킹(==DCC 선행 전제== — 마야에서 카메라 애니까지 확정). 셋드레싱은 ==레벨 관리 영역==으로 31에서 제외(보류). 51 "산출물 MSEQ"와 23 "마야 블로킹"의 어긋남을 "작업=마야, 확인·컨펌=빌드된 MSEQ"로 정합. [[31 Layout Pipeline]]
- ==30 Cinematic Pipeline== 신설 — 시네마틱 파이프라인 개요·도식 (30번대 대역 첫 문서). 서버 소스 구조(사운드 SSOT + 컷/리테이크 폴더), CineWeaver 빌드 흐름, 시퀀서 계층, 소스→트랙 임포트 매핑, 프레임 타이밍 규약, 구버전↔정본 차이표. 실제 구현(CineWeaver 042스텝) 분석 기반. [[30 Cinematic Pipeline]]

### Changed — 2026-07-18
- 시네마틱 빌드 임포트 소스 확정 — 구 `R##`(`_Fin`/`_Pin`) 리테이크 폴더 대신 ==`Publish/` 최신 `v###`==에서 임포트. ==파이널 = 최대 v==(상태 접미사 폐지, 이전 버전 재선택은 새 번호로 재퍼브 — append-only 롤백). [[30 Cinematic Pipeline#2. 서버 소스 구조 (빌드 입력)]], [[StyleGuide/DirectoryRules/DCCSource/01 Common Rules]]
- DCC 퍼블리시 파일명 ==말미 `_v###` 스탬프== 신설 — 폴더와 동일 토큰, VDS가 퍼브 시 자동 스탬프+일치 검증 (예: `C0010_Ducky_v003.fbx`). 렌더 출력물은 예외(이미지 시퀀스 프레임 번호와 충돌 → 무버전 유지). [[05 Naming Rules]], [[17 Render Guide]], [[30 Cinematic Pipeline]]
- **버전 모델 리팩터 (BREAKING)** — `r`(Revision) 토큰 ==폐기==, 단일 `v` ==3자리 평면 순번==(`v001`, +1 증가)으로 통일. `Publish/`·`Revision/` 디렉토리는 유지 — 같은 번호 공간 공유(Revision=모든 제출 이력, Publish=파이널라이즈된 버전만, `Revision/v003/` 승인 → `Publish/v003/` 생성). base/컷 패치 구분은 번호 인코딩(구 4자리 메이저.마이너) 대신 ==Weaver DB(CineWeaver) 핀==으로 이관. 렌더·합성은 `v` + `t[작업자1자리][테이크2자리]` 유지. [[StyleGuide/DirectoryRules/DCCSource/01 Common Rules]], [[17 Render Guide]], [[05 Naming Rules]], [[19 Glossary]], [[12 Server Management]]
- 애니메이션 Export 앞뒤 핸들 버퍼 ==5→15프레임== 상향 — CG 업계 관행(플레이트 핸들 통상 8~16프레임)에 맞춰 트림·시뮬 정착 여유 확보. 카메라 키 허용 범위도 시작±5→시작±15로 동반 조정(핸들 구간에 카메라 키 존재를 보장). CineWeaver 툴 기본 핸들값(15)과 일치. [[23 Quickstart Animator]], [[32 Animation Pipeline]]

### Added — 2026-06-21
- 프로젝트 전용 텍스처 suffix(`Paths.Projects.<CODE>.TextureSuffix`) — 존재 시 전역 `Naming.TextureSuffix`를 **대체**(merge 아님). 매칭·sRGB 교정·머티리얼 빌드가 이 맵을 사용. **MANU는 전부 대문자 + 고유 약어**(`_DIF`/`_NOR`/`_ROG`/`_MET`/`_SPC`/`_AO`/`_HIG`/`_EMS`/`_OPC`/`_OPM`/`_MSK`/`_ORM`, 해당 프로젝트 자체 SOP 정본). 종전 전역 PascalCase만 인식해 MANU 텍스처가 빌드 시 누락되던 문제 해소. [[20 Plugin Development#2.4. paths]]
- config 프로젝트별 파일 분리 — 공유 base(`WeaverNaming_default.json`) + 오버레이 `WeaverNaming_<CODE>.json`을 `Project.Codes`로 머지. base의 `Paths.Projects`는 비워 드리프트 방지. Python·C++ 로더 동일 구현. [[20 Plugin Development#로드 우선순위]]
- 머티리얼 빌더 미인식 suffix 알림 — 빌드 시 해당 프로젝트 `TextureSuffix`에 없는 suffix 텍스처는 스킵하고 사용자에게 명시(신규·오타 suffix 감지). [[20 Plugin Development#마스터 머티리얼 파라미터·스위치 규약]]
- 마스터 머티리얼 전용 프리픽스 ==`MM_`== 신설 — 이름 `MM_{ProjectCode}_CORE_{Category}`(예: `MM_WEVR_CORE_Character`). `CORE` 고정 리터럴 + 풀 카테고리명(Character/Prop/Background/VFX). CategoryCode(CHR/PRP 등)는 텍스처·에셋 파일명 전용. `Core/MaterialLibrary/`에만 위치. 종전 "프리픽스 미정의" 오픈 항목 확정. [[09 Asset Naming#Material]], [[AssetComposition/UnrealEngine/01 Common]]
- 마스터 명명 통일 — WEVR `MM_WEVR_CORE_{Category}`, MANU `MM_MANU_CORE_{Category}` — 두 프로젝트 모두 `CORE` 고정 리터럴 구조로 통일. [[20 Plugin Development#마스터 머티리얼 도출]]
- 마스터 머티리얼 폴더 절대경로 지원 — `MasterMaterialFolder`가 `/`로 시작하면 마운트 루트 절대경로로 보고 `AssetRoot`를 무시. WEVR은 마스터를 플러그인 콘텐츠(`/AssetWeaver/Core/MaterialLibrary`)에 두어 에셋 본체(`/Game/Weaver/Asset`)와 분리. [[20 Plugin Development#마스터 머티리얼 도출]]
- 플러그인 config `Paths.DefaultMasterMaterial` — 프로젝트 마스터 미발견 시 경고→사용자 확인 후 빌드에 쓰는 플러그인 내장 폴백 마스터. [[20 Plugin Development#2.4. paths]]
- 플러그인 config 명명 토큰 `{Category}` — 마스터 머티리얼 이름에 풀 카테고리명 삽입. `{CategoryCode}`는 텍스처·에셋 파일명 전용으로 구분. [[20 Plugin Development#마스터 머티리얼 도출]]
- 마스터 머티리얼 텍스처 파라미터·스위치 규약 명문화 — 파라미터명 = 핀 이름(PascalCase·무공백) + ` Texture`(AO는 `AmbientOcclusion Texture`), 스위치는 `Use {Feature}`(enable, 기본 True 불변) + `Use {Feature} Texture`(텍스처 라우트, 빌드 후 코어 기본 슬롯만 OFF). [[20 Plugin Development#마스터 머티리얼 파라미터·스위치 규약]]

### Changed — 2026-06-21
- 마스터 머티리얼 도출을 `{AssetRoot}/{MasterMaterialFolder}/{MasterMaterialNamePattern}` 토큰 치환으로 정립 — 프로젝트별 디렉토리 깊이 차(예: MANU는 `Asset` 폴더 없음)는 `AssetRoot`가 흡수, Variation 깊이는 `AssetVariationDepth`로 조정. [[20 Plugin Development#2.4. paths]]
- `20 Plugin Development` §2.4 paths 예시를 실제 플러그인 config 스키마(`AssetRoot`·`CategoryCodes`·`MasterMaterial*`·`DefaultMasterMaterial`)로 갱신 — 구 `Import`/`Migrate`/`MasterMaterials` 예시 대체.

### Added — 2026-05-22
- `Share01~Share99` 한정어 신설 — 공유 자원 자동 분류 폴백 (관계 한정어). [[05 Naming Rules#Share 명명 규칙]], [[19 Glossary#Share (공유 자원 한정어)]]
- 한정어 표기 정책 명문화 — 한정어(PascalCase) vs 약어(전체대문자) 분류, 속성 한정어(`Var`·`Part`) vs 관계 한정어(`Share`) 구분. [[05 Naming Rules#한정어 표기 정책]]
- 공유 자원의 명명 규칙 — 전역 공유(Master Material → `Core/MaterialLibrary/`, Allar §2.8) vs 단일 폴더 N:M(`Share` 한정어) 분기. [[13 Asset Library Management#공유 자원의 명명 규칙]]

### Changed — 2026-05-22
- EBNF `Qualifier` 정의에 `Share` 추가 — [[05 Naming Rules#EBNF]]
- `_Discussion.md` 자동 분류 폴백 한정어 잠정안(`Part` 재활용) ==폐기==. T53c 자동 분류에 `Share` 신설 채택

### Added (예정)
- 위기 모드 의사결정 규약, 편집 리뷰 ↔ 컷 리테이크 연계 규약, 스코프 변경 규약 — `51 Decision Pipeline` 부록
- 조기경보 대상 상황 + 파이프라인 KPI 사전 — `51 Decision Pipeline` 부록
- 외주 수령 검수 사이클 + Discipline별 기술 QC 체크리스트 — `18 Outsourcing Guide` 확장
- Philosophy·Naming Rules·Decision Philosophy·Common Rules 2종 영문 병기 (v1.0 공개 조건)

---

## [0.9.1] — 2026-04-19

### Changed
- `DirectoryRules/**`, `FileRules/**` 하위 문서 23종에 정렬용 번호 프리픽스 부여 — 독자 독해 순서를 알파벳 정렬이 아닌 의도된 순서(공통 → 배경 → 프랍 → 캐릭터 → 시네마틱 → VFX/애니)로 강제
- `00 Index`의 DirectoryRules / FileRules 섹션 위키링크가 새 경로 반영

### Added
- `00 Index` 협업 & 참조 섹션에 `CHANGELOG` / `CONTRIBUTING` 등재 — 기여자·리뷰어가 목차에서 바로 접근 가능

---

## [0.9.0] — 2026-04-19

### Added
- `CHANGELOG.md` 신규 (본 문서) — 문서 버전 이력 추적
- `CONTRIBUTING.md` 신규 — 기여·이슈·PR 규약
- `05 Naming Rules`에 EBNF 형식 문법 부록 — 기계 판독 가능 문법 정의
- `08 Extension Rules`에 환경 매핑 대조표 — UE / Unity / Godot / Maya / Blender 기본값 대응
- `19 Glossary`에 예외 일람 테이블 + 3자 약자 예약 테이블 — 규칙 예외·네임스페이스 충돌 방지

### Meta
- `ClaudeDocs/EvaluationReport.md` — 스타일가이드 역할별 사용성 평가 보고서 (Feedback.md 구조적 완성도 평가와 별도 축)

---

## [0.8.0] — 2026-04-18

### Changed
- **T40** 비리니어 명명 체계 확정
  - 13종 콘텐츠 카테고리 약자 신설(MSV/SRT/CSG/CDC/PRF/PMV/TSR/PST/STL/ITW/BTS/DOC/BCT)
  - 캠페인 코드네임 — 번호 접미사 금지
  - YYYYMMDD 날짜는 디렉토리 전담(파일명 침투 금지)
  - 레드라인 "정보전달 정확도 > 가독성" 명문화

### Added
- `WayToWeaver` 06장 — 비리니어 명명법 원칙 문답

---

## [0.7.0] — 2026-04-17

### Changed
- **T42** v/r 4자리 메이저.마이너 체계 재설계 (BREAKING)
  - Retake → Revision 명칭 변경
  - Publish 불변·가산 — 다운스트림 자동 전파/롤백 불가
  - 4자리 인코딩: `v0030` / `r0010`
  - 패치 서브스텝: `v0031`
  - `r`과 `v` 같은 번호 공간 공유 (`r0030` 승인 → `v0030` 생성)

### Added
- DCCSource/Common Rules 페르소나 워크스루 — 모델링→리깅 병렬→C0010 패치→메이저 업그레이드

---

## [0.6.0] — 2026-04-초순

### Changed
- **T36** DirectoryRules / FileRules 22종 카테고리별 분할 (DCCSource, UnrealEngine × 에셋 카테고리)
- **T37** `Part` 한정어 신설 — 이름 없는 부위 넘버링 (`Part01`), Var와 구분 명문화
- **T38** Variation 케이스 + 페르소나 + 의사결정 다이어그램 — BGD / PRP / CHR
- **T39** 문서 피드백 및 링크 일관성 정비 — 전체 22종 상호 링크
- **T41** 비리니어 콘텐츠 디렉토리 구조 확정

---

## [0.5.0] — 2026-03-말

### Changed
- **T31** DCC 워크스페이스 Discipline 구조 확정 — Modeling/Rigging/Surfacing/Layout, Publish/Revision/v/r
- **T33** 렌더 도메인 v/r/t 구조 확정 — Rendering/Compositing 동명사, `_Pin` 제거, `t` 포맷
- **T33** `17 Render Guide` 전면 재작성

### Added
- **T22** 직무별 퀵스타트 6종 (`21 Modeler`, `22 Rigger`, `23 Animator`, `24 VFX`, `25 Lighter`, `26 Compositor`)
- **T35** 에셋 제작 파이프라인 개요 — 21~26 퀵스타트 전체 추가

---

## [0.4.0] — 2026-03-중순

### Changed
- **T23** Naming Rules 공통 / 디렉토리 / 파일 분리 재구조화
- **T24** 한정어 결합 원칙 + `Var` 한정어 + Variation 명명 규칙
- **T25** 단수형·기능적 분류 원칙 명문화
- **T26** Animation 디렉토리 및 VFX 구조 확정
- **T28** FX → VFX 용어 전체 통일

### Added
- **T29** 전체 문서 대상/내용 블록 추가
- **T30** `01 Quickstart` 직무별 링크 디렉토리로 개편
- 전체 문서 `roles:` YAML 태그 일괄 추가 (Dataview 필터 기반)

---

## [0.3.0] — 초기 구조 정비

### Added
- **T14** `19 Glossary` 생성 — 핵심 용어 정의 중앙화
- **T21** `13 Asset Library Management` 툴 무관 재작성
- **T04a~d** `11 Unreal Common` 에셋 카테고리 스코핑
- **T10a** `18 Outsourcing Guide` Rigging 섹션

### Changed
- **T09** 서버 코드네임 이중 체계 정리 — Prism → WorkerServer, Fennel → LibraryServer
- **T12** 회사 특정 표현 범용화 — 상상방·개인 연락처 등 제거
- **T15** ProjectCodeFullname → ProjectName — 시즌 접미사 제거 포함
- **T16** `07 File Rules` 파일명 일반 / 시네마틱 분기 정의
- **T17** `04 Document Rules` Obsidian 전환 — 사문화 해소

### Removed
- **T01~T02** Google Sheets 외부 의존 제거 — Prefix/Suffix 09·10 문서로 흡수
- SSB_BackgroundProp → BackgroundProp 교체
- `Season` 한정어 폐기

---

## 이력 유지 규약

1. PR이 문서 본문을 수정하면 `[Unreleased]` 블록에 해당 변경을 추가합니다.
2. 릴리즈 시 `[Unreleased]` 블록을 새 버전 블록으로 이동합니다.
3. Major 변경에는 반드시 `BREAKING` 표시를 병기합니다.
4. 각 항목은 가급적 T## 태스크 번호를 링크로 남겨 추적성을 확보합니다.
