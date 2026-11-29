---
tags: [style-guide, quickstart, workflow]
aliases: ["퀵스타트", "워크플로우"]
roles: [all]
---

# 퀵스타트

> [[00 Index|← 목차로 돌아가기]]

> [!quote] 이 문서의 대상과 내용
> **대상:** 모든 작업자
> **내용:** 직무별 워크플로우 진입점 — 자신의 직무에 해당하는 섹션부터 읽기 시작하세요

---

> [!info] 관련 문서
> - [[12 Server Management]] — 서버 구성 및 에셋 흐름
> - [[13 Asset Library Management]] — 에셋 라이브러리 관리 프로젝트
> - [[Cinematic Structure]] — 시네마틱 프로젝트 구조
> - [[11 Unreal Common]] — 언리얼 공통 준수 사항
> - [[19 Glossary]] — 용어 정의

---

## 공통 필독 문서

모든 직무의 작업자는 아래 문서를 먼저 읽어야 합니다.

| 문서 | 내용 |
|------|------|
| [[02 Philosophy]] | 스타일 가이드 이념 — 왜 이 규칙들이 존재하는가 |
| [[03 StyleGuide Rules]] | 행동 규칙 |
| [[05 Naming Rules]] | PascalCase, 허용 문자, 금지사항 |
| [[StyleGuide/DirectoryRules/01 Common Rules]] | 디렉토리 명명 규칙 |
| [[StyleGuide/FileRules/01 Common Rules]] | 파일명 규칙 |
| [[08 Extension Rules]] | 확장자 규칙 |
| [[11 Unreal Common]] | Developers, Core 편집 금지, BP 상속 |
| [[19 Glossary]] | 핵심 용어 정의 |

---

## 직무별 퀵스타트 문서

각 직무에 맞춤화된 스타일 가이드와 파이프라인 워크플로우를 담은 독립 문서입니다. 외주사에 직접 공유할 수 있습니다.

| 직무 | 문서 |
|------|------|
| 모델링 & 텍스처링 | [[21 Quickstart Modeler]] |
| 리깅 | [[22 Quickstart Rigger]] |
| 애니메이팅 | [[23 Quickstart Animator]] |
| VFX | [[24 Quickstart VFX]] |
| 라이팅 & 렌더 | [[25 Quickstart Lighter]] |
| 합성 | [[26 Quickstart Compositor]] |

---

## 에셋 제작 표준 공정 (전체 흐름)

> [!info] 이 섹션의 범위
> 직무와 무관하게 에셋이 기획부터 최종 프로젝트 반영까지 거치는 전체 공정입니다.

### 1. 프리프로덕션 및 기획

1. **제작 회의:** 제작할 에셋의 범위와 제작 방식을 선정합니다.
2. **시트 등록:** 제작할 에셋을 관리 시트(==Weaver== 등)에 등록합니다.
3. **레퍼런스 및 컨셉 아트:**
   - 컨셉 아트가 필요한 경우 제작 후 디자인 시트(Design Sheet)를 작성합니다.
   - 확정된 디자인 시트를 바탕으로 어셋 제작 단계로 진입합니다.

---

### 2. 어셋 제작 (Asset Developing)

==작업자 서버(WorkerServer)==에서 진행됩니다.

1. **Modeling & Texture:** 디자인 시트를 바탕으로 모델링 및 텍스처 작업을 수행합니다.
2. **Export:** 완료된 데이터를 `/Export/Map` (Texture) 또는 `/Export/FBX` (Mesh) 경로에 저장합니다.
3. **LDS 임포트 (Asset Importer):**
   - 전용 툴을 사용하여 ==LDS==(LookDevSync) 환경으로 에셋을 임포트합니다.
   - **체크리스트:** 확장자(jpg/png), 서브픽스, 바리에이션 명명법, 공백 유무, 중복 언더바, 프로젝트 코드 일치 여부 등을 툴이 자동 검사합니다.

---

### 3. 검증 및 수정 (Validation)

==벨리데이션 서버(VDS)==와 연동하여 에셋의 유효성을 검사합니다.

**에셋 유효성 검사:**
- 소스 파일을 찾을 수 없는 텍스처가 있는지 확인합니다.
- 사용하지 않는 텍스처/머터리얼이 포함되어 있는지 확인합니다.
- 스타일 가이드 준수 여부를 확인합니다.
- 텍스처 설정 (GreyScale sRGB 언체크, Default Use 언체크)을 확인합니다.

**애니메이션 검사:**
- 리깅 및 애니메이션 작업 방식이 파이프라인 규격에 맞는지 확인합니다.
- 유효하지 않은 결과물에 대해서는 **Animation Retake**를 요청합니다.

---

### 4. 아카이브 및 라이브러리 등록 (Archive)

검증이 완료된 에셋은 ==라이브러리 서버(LibraryServer)==로 이동합니다.

1. **마이그레이션:** LDS의 에셋을 라이브러리 서버로 마이그레이트합니다.
2. **경로 갱신:** 라이브러리로 이동된 언리얼 에셋의 소스 경로를 LibraryServer Source 경로로 자동 수정합니다.
3. **SVN 커밋:** 최종 에셋을 라이브러리 SVN에 커밋하여 최신 상태를 공유합니다.

---

### 5. 프로젝트 반영 및 렌더링

1. **Asset Migration:** 라이브러리 서버의 에셋을 시네마틱 프로젝트로 이주합니다.
2. **Rendering & Compositing:** 언리얼 엔진에서 렌더링 후 합성 소스를 추출하여 최종 영상을 제작합니다.
3. **Final Output:** 완성된 영상과 소스들을 총괄 서버에 아카이빙합니다.
