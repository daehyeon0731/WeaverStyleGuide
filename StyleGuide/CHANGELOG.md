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

### Changed — 2026-07-19
- **캠페인 디렉토리·파일명 체계 최종 확정 (BREAKING)** — 경로 ==`PreDebut/Shorts/CT01/S01/C0010/`==(캠페인 코드네임 → 카테고리 풀네임 → `CT` 마커+2자리 → S → C), DCC ==`AS_PreDebut_SRT_CT01_S01_C0010_..._v###`==, WAV `PreDebut_SRT_CT01_S01_C0010.wav`, UE `MSEQ_WEVR_PreDebut_SRT_CT01_S01`. 시리즈(`EP07/S08/C0010`)는 불변. ① ==`CT` 마커 신설== — 콘텐츠 축의 고유 마커. 근거는 ==디렉토리 무상속 불변식==(정체성 트리의 모든 디렉토리는 자기 축 마커+번호이며 부모 맥락을 이름에 담지 않음 — `EP07`·`S08`·`C0010`·`v003` 전부 동형): 구안 `SRT01/`은 부모(`Shorts/`)의 축을 상속하는 볼트 유일 위반이라 기각 ② ==파일명 토큰 분리== — `SRT01` 융합 폐지 → `SRT`(단독 3자, `_CHR_` 관용구 동형) + `CT01`. 융합은 카테고리 축 값+콘텐츠 축 값의 이종 결합으로 `EP07`(자기 축 마커+번호)과 구조가 달랐음. 분리로 경로↔토큰 ==완전 1:1== 완성 ③ ==캠페인 토큰 전면 포함== — DCC·WAV 포함, 구 "경로 전담" 완화 폐지. 번호제에서 캠페인 간 파일명 충돌이 우발→==보장==으로 격상(쇼츠 1호끼리 파일명 완전 동일 → 납품 폴더 덮어쓰기)되므로 규칙은 "캠페인 토큰은 어디서도 생략하지 않는다". 카테고리 디렉토리는 07-19 오전 제거 결정 후 사용자 재검토로 ==유지 확정==("디렉토리의 역할은 분류" — 제거 검토 번복). 구 "토큰 수 동일" 원칙은 "콘텐츠 식별 구간만 다름: 시리즈 1토큰 / 캠페인 3토큰"으로 대체. [[StyleGuide/DirectoryRules/WeaverCinematic/01 Campaign]], [[05 Naming Rules]], [[15 Cinematic]], [[30 Cinematic Pipeline]], [[StyleGuide/DirectoryRules/01 Common Rules]]

### Added — 2026-07-19
- ==캠페인 축약 코드== 규칙 신설 (선택) — 대문자 4자(예 `PDBT`, 프로젝트 코드 동형). 캠페인 생성 시 1회 확정·변경 금지. ==전부 아니면 전무== — 채택 시 모든 파일명·에셋명에서 코드만 사용하며, 디렉토리는 항상 코드네임. 매핑은 Weaver DB·CineWeaver 설정이 관리하고 VDS가 혼용을 검증. 07-18 "축약 코드 도입 기각" 결정의 ==개정==. [[StyleGuide/DirectoryRules/WeaverCinematic/01 Campaign]]
- ==디렉토리 무상속 불변식== 도출 — "상위 디렉토리의 맥락을 하위 디렉토리가 받지 않는다": 정체성 트리의 모든 디렉토리(`EP07`·`S08`·`C0010`·`v003`)는 자기 축 마커+번호이며 부모 맥락을 이름에 담지 않음. 사용자가 §8(상위 이름 재사용 금지) 반박 문답에서 도출 — `CT` 마커 결정의 근거. §8 규칙 보강은 ==2026-07-19 사용자 승인== — §8 말미에 층위 불변식 note 반영 완료(금지 대상=직계 계층 동일 문자열 / 디렉토리=무상속 / 상속=파일명 전담·검증 가능한 이중화 / §9와 동일 원리). [[StyleGuide/DirectoryRules/01 Common Rules]]
- ==캠페인 구조 설계 원칙== 확립 — "시리즈를 기준으로 통일감 있는 구조를 만드는 게 아니라, ==캠페인에 가장 최적화된 구조==를 만든다." 캠페인 관련 결정의 판단 기준을 시리즈 대칭에서 캠페인 작업 최적화로 전환. 기존 캠페인 결정 전건을 자생 근거로 재감사하여 전부 통과 확인(번호 2자리=운영 교정 장치, 제목 미기재=곡명 불안정성, UE 캠페인 토큰=동명 충돌 방지 등). [[StyleGuide/DirectoryRules/WeaverCinematic/01 Campaign]]
- ==시네마틱 경로 문법== 신설 — EBNF 부록에 `SeriesPath`/`CampaignPath` 정의. 경로의 각 계층이 정체성 토큰 하나와 1:1 대응함을 형식화. 1레벨 판별: `EP\d{2}` → 시리즈, PascalCase 코드네임 → 캠페인. [[05 Naming Rules]]
- ==두 트리 원칙== 명문화 — 에셋 트리(==분류학==: Fullname 디렉토리, 사람의 탐색)와 시네마틱 트리(==정체성==: 토큰 디렉토리, 경로=주소)를 구분. 시네마틱 토큰형 디렉토리명이 Fullname 규칙(§6)의 위반이 아니라 의도된 별도 레짐임을 명시 — 기존부터 잠재하던 미문서 예외 해소. 경계는 `WeaverCinematic/`. [[StyleGuide/DirectoryRules/01 Common Rules]]

### Added — 2026-07-18
- ==번호 토큰 폭 교리== 신설 — 볼트 전 번호 토큰의 자릿수 결정 근거를 명문화. ① ==폭은 토큰 타입당 단일==(카테고리·상황별 분기 금지) ② 타입 폭은 ==스코프당 현실 최대치의 2배 이상== ③ 초과 블랙스완은 ==폭 확장이 아닌 컨테이너 분할==(시즌 분할·캠페인 분할)로 흡수 — 폭 확장은 전면 리네임이라 사후 비용이 가장 비싸고, 컨테이너 분할은 기존 산출물을 건드리지 않기 때문. 전 토큰 용량 감사 결과 표 포함(`EP##`·`S##`·`C####`·`{CAT}##`·`v###`). [[05 Naming Rules]]
- ==콘텐츠 번호 2자리 = 구조 강제 장치== 명문화 — 캠페인 콘텐츠 번호가 99에 근접하면 용량 부족이 아니라 ==구조 오용 신호==입니다. 쇼츠 하나하나를 `S01`/`C0010` ==한 컷짜리 껍데기==로 소비해 씬·컷 계층이 놀고 있다는 뜻이므로, 대응은 폭 확장이 아니라 ==운영 전략 변경==(한 콘텐츠 안에서 여러 씬·컷 구성) 또는 캠페인 분할입니다. [[05 Naming Rules]]
- ==이름-코드 이원화 원칙== 명문화 — ==정체성은 물리 데이터==(번호·코드), ==표시명은 Weaver DB==. 선례 `Weaver`↔`WEVR`, `EP07`(제목 없는 에피소드 번호), 날짜 디렉토리 전담을 잇는 마지막 적용이 캠페인 콘텐츠 번호제입니다. [[19 Glossary#시리즈 & 캠페인]], [[StyleGuide/DirectoryRules/WeaverCinematic/01 Campaign]]
- ==무음 콘텐츠 컷 길이 규약== 신설 — "오디오=타이밍 마스터" 원칙을 일반화. 음원이 필요한 콘텐츠는 시리즈·캠페인 ==양쪽 모두 컷별로 잘린 음원이 선행 납품==되며, 오디오가 없는 카테고리(`PST` 포스터·`STL` 스틸컷)만 ==고정 3초==를 적용합니다. 프레임레이트가 설정 가능 값이므로 ==초 단위로 규정==(24fps=72f, 30fps=90f). [[30 Cinematic Pipeline]], [[33 Camera Pipeline]]
- ==⚙️ 설정 가능 값 표기 규약== 신설 — CineWeaver에서 프로젝트별 조정이 가능한 값(프레임레이트·Export 핸들 15·무음 콘텐츠 3초·Alembic 사용 여부)에 `⚙️` 마커와 범례를 도입. 표기된 값은 기본값임을 명시. 볼드·`==하이라이트==`는 "핵심 강조"로 이미 점유되어 있어 ==의미 충돌을 피하기 위해 전용 마커 채택==. [[30 Cinematic Pipeline]], [[23 Quickstart Animator]], [[33 Camera Pipeline]]
- ==용어집에 `시리즈` & `캠페인` 등재== — 1차 카테고리 용어인데 정의가 없던 누락 보완. 두 형식의 조직 단위·콘텐츠 식별자 대조표 + "구조는 동일, 토큰만 다름" 원칙 + ==업계 용어 "리니어 콘텐츠"와의 층위 구분 경고==. 용어 변경 이력 3행 추가. [[19 Glossary#시리즈 & 캠페인]]
- 컬러 그레이딩 ==최종 편집 소관== 확정 + 합성 툴체인 방향 확정 — 합성은 렌더 드라이브 소스 기준(언리얼 무관)으로 Nuke 등에서 수행, 소스 해석·구성은 ==Nuke용 CineWeaver 플러그인==(개발 예정)이 담당. [[37 Sound Color Pipeline]], [[36 Render Composite Pipeline]], [[26 Quickstart Compositor]]
- 파이프라인 내 사운드 역할 ==확정== — 컷 WAV는 ==가이드 오디오==(타이밍 마스터 + 이펙트·렌더본 확인용)이며 파이널 사운드 아님. 사운드 믹싱은 ==최종 편집 소관==(시네마틱 파이프라인 범위 밖). [[37 Sound Color Pipeline]]
- 시네마틱 라이팅 배치 방식 ==확정== (T27 해소) — 혼합: 기본 배경 라이트=`SL_LGT` 서브레벨, 연출 라이트(캐릭터 키/림/필)=`SSEQ_LGT` ==Spawnable==, 레벨 기존 라이트·환경 요소의 컷별 조절===Possessable== 트랙. [[35 Lighting Pipeline]], [[15 Cinematic]], [[25 Quickstart Lighter]]
- ==34~37 골격 신설== — 30번대 대역 완성(구조 우선). 34 VFX(SSEQ·트랙 구성 의도적 비움, `FX`→`VFX` 정본 표기), 35 라이팅(배치 방식 검토 중 플래그), 36 렌더/합성(v/t 흐름 골격, 정본=17), 37 사운드/컬러(타이밍 마스터 원칙 + 믹싱·그레이딩 추후). [[34 VFX Pipeline]], [[35 Lighting Pipeline]], [[36 Render Composite Pipeline]], [[37 Sound Color Pipeline]]
- ==33 Camera Pipeline== 신설 — DCC 카메라 규칙(최상위 계층·Film Back·키 ±15) → Export 산출물 2종(CAM FBX·참조 MOV) → UE 임포트 흐름(임시 임포트→키 −5 이식→FocalLength 삭제→임시 정리→Spawnable CineCamera) → MOV 오버레이(MS/MP/MT 체인). 검토 중 2건 플래그: 시퀀서 핸들 −5↔Export ±15 정합, 오버레이 MPL 미생성 vs 14 4종 세트. [[33 Camera Pipeline]]
- ==31 Layout Pipeline== 신설 — 씬 준비 스테이지: 에셋 이주 → 레벨 구성(ML/SL) → 레이아웃/블로킹(==DCC 선행 전제== — 마야에서 카메라 애니까지 확정). 셋드레싱은 ==레벨 관리 영역==으로 31에서 제외(보류). 51 "산출물 MSEQ"와 23 "마야 블로킹"의 어긋남을 "작업=마야, 확인·컨펌=빌드된 MSEQ"로 정합. [[31 Layout Pipeline]]
- ==30 Cinematic Pipeline== 신설 — 시네마틱 파이프라인 개요·도식 (30번대 대역 첫 문서). 서버 소스 구조(사운드 SSOT + 컷/리테이크 폴더), CineWeaver 빌드 흐름, 시퀀서 계층, 소스→트랙 임포트 매핑, 프레임 타이밍 규약, 구버전↔정본 차이표. 실제 구현(CineWeaver 042스텝) 분석 기반. [[30 Cinematic Pipeline]]

### Changed — 2026-07-18
- **캠페인 콘텐츠 번호제 전환 (BREAKING)** — 캠페인 콘텐츠 식별자를 ==`{카테고리약자}{제목}`==(무제한 폭) → ==`{카테고리약자}{번호2자리}`==(`SRT01`·`MSV01`, ==5자 고정==)로 전환. 콘텐츠 디렉토리에서 ==제목을 제거==하고(`20260320_IceBucket/` → `SRT01/`), 제목·공개일은 ==Weaver DB==가 관리합니다. 근거: 자유 형식 제목이 파일명 토큰으로 새어 폭을 무제한으로 만들던 유일한 지점이었으며, 시리즈가 ==`EP07`에 에피소드 제목을 적지 않는== 선례를 그대로 적용. 효과: DCC 파일명 52~71자(가변) → ==46자 고정==, UE 시퀀서명 61~80자 → ==51자 고정==, UE 최악 경로 211자 → 약 180자. [[StyleGuide/DirectoryRules/WeaverCinematic/01 Campaign]], [[05 Naming Rules]], [[19 Glossary#시리즈 & 캠페인]], [[15 Cinematic]], [[30 Cinematic Pipeline]] (07-19 토큰 분리 `SRT_CT01`로 형식 개정 — 07-19 항목 참조)
- **캠페인 토큰은 UE 에셋명에 유지 — 축약 코드 도입 기각** — UE 시퀀서·레벨 이름에 캠페인 ==코드네임을 축약 없이 그대로== 사용합니다(`MSEQ_WEVR_PreDebut_SRT01_S01`). 검토 과정에서 ⓐ 캠페인 토큰 제거 ⓑ 대문자 4자 축약 코드(`PDBT`) 도입을 모두 검토했으나 기각. ==제거 기각 사유==: 콘텐츠 번호가 캠페인×카테고리 스코프로 리셋되므로 토큰이 없으면 캠페인 간 에셋명이 ==완전히 동일==해지며, 언리얼이 에셋을 이름으로 해석하는 경로가 남아 있어 동명 에셋 오참조가 보고되어 있음(Epic 확인 버그 ==`UE-28048`==). Epic·Allar 가이드 모두 ==이름만으로 식별되게 하라==는 방향. ==축약 기각 사유==: 코드네임↔코드 매핑 테이블·도구 설정·코드 간 충돌 관리가 새로 필요한 데 비해 이득이 4글자뿐. 대신 ==코드네임을 짧게 유지==하도록 권고(`PreDebut` 8자 수준). DCC 파일명에는 캠페인 토큰이 없습니다(경로 컨텍스트 식별). [[StyleGuide/DirectoryRules/WeaverCinematic/01 Campaign]], [[FileRules/UnrealEngine/04 Cinematic]] (07-19 개정: 축약 코드 선택적 허용·전면 포함 — 07-19 항목 참조)
- **`YYYYMMDD` 날짜 접두 은퇴 (BREAKING)** — 콘텐츠 번호가 ==충돌 회피·시계열 정렬==을 모두 흡수하므로 날짜 디렉토리를 폐지합니다. 이로써 =="숫자로 시작하는 디렉토리명 금지" 규칙의 볼트 유일 예외가 소멸==했고, 카테고리별 제목 형식 13행 표(`Title` vs `YYYYMMDD_Title`)가 단일 규칙 1줄로 대체되었습니다. 예외 일람에서 관련 2행 제거, 용어 변경 이력에 기록. [[19 Glossary]], [[StyleGuide/DirectoryRules/WeaverCinematic/01 Campaign]]
- **MSEQ 타임라인 시작 프레임 `1001` 확정** — CSEQ 로컬에 이어 MSEQ도 `1001`에서 시작합니다. 근거: 렌더 이미지 시퀀스 프레임 번호가 ==첫 프레임부터 4자리==가 되어 패딩 자릿수 경계 없이 정렬이 유지됩니다(`0` 시작 시 `0~999` 구간에서 경계 발생). 원칙 확립 — ==「모든 타임라인은 1001에서 시작한다 — 마야·CSEQ·MSEQ 예외 없음」==. [[30 Cinematic Pipeline#7. 프레임 타이밍 규약]]
- **콘텐츠 형식 용어 개명 (BREAKING)** — `리니어`→==`시리즈`==, `비리니어`→==`캠페인`==. 개명 사유: ⓐ 구 "비리니어" 카테고리 13종(`MSV`·`SRT`·`PRF`·`TSR`·`DOC`·`BCT` 등)이 ==전부 선형 콘텐츠==여서 사실과 불일치 ⓑ `PST`·`STL`은 영상조차 아니라 선형/비선형 축 자체가 부적용 ⓒ 업계의 non-linear(비선형 편집·인터랙티브 서사)와 의미가 달라 오픈소스 공개 시 오해 유발 ⓓ 실제 구분 축은 선형성이 아닌 ==편성 단위==(연속 시리즈물 vs 단발 캠페인 산출물) ⓔ Weaver 자체를 "리니어 콘텐츠 파이프라인"으로 정의하는 문장과 ==자기모순==. 문서 파일 `DirectoryRules/WeaverCinematic/01 NonLinear.md` → ==`01 Campaign.md`==, EBNF `LinearContext`→`SeriesContext`·`NonLinearContext`→`CampaignContext`. ==업계 용어로서의 "리니어 콘텐츠"는 유지==(시리즈·캠페인 양쪽을 포괄하는 상위 개념 — 층위가 다름). [[19 Glossary#시리즈 & 캠페인]], [[15 Cinematic]], [[StyleGuide/DirectoryRules/WeaverCinematic/01 Campaign]]
- **시작 프레임 1001 통일 (BREAKING)** — 마야 `101`→==`1001`==, 언리얼 시퀀서 컷 로컬 `0`→==`1001`==. 근거: ⓐ 두 환경이 ==같은 프레임 번호==를 쓰게 되어 오프셋 암산 소멸(구 101↔0은 컷마다 변환 필요) ⓑ 컷 로컬 0 + 음수 핸들 구간 문제 해소(핸들 포함 시작 `986`으로 전부 양수) ⓒ `1001`은 VFX 업계 관행(Nuke·Houdini)이며 컷 9000프레임까지 ==프레임 번호 4자리 유지==로 이미지 시퀀스 정렬 무파손. 파생: 시퀀서 섹션 핸들 `−5`→`15`, Alembic Frame Start `96`→`986`(= 1001 − 15), ==카메라 키 시프트 폐지==(`−5`→시프트 없음 — 번호가 일치하므로 이식 불필요). CineWeaver 도구 변경 필요. [[23 Quickstart Animator]], [[30 Cinematic Pipeline#7. 프레임 타이밍 규약]], [[33 Camera Pipeline]], [[18 Outsourcing Guide]]
- ==30 Cinematic Pipeline 전면 재구조== — 구 문서가 시리즈 전용이라 캠페인 형식이 통째로 누락돼 있던 문제 해소. ==콘텐츠 식별자 `{CID}`를 도입해 본문 전체를 일반화==하고 시리즈·캠페인 차이는 §2 대조표 한 곳으로 집약(균등 3분할 시 "토큰만 다르고 구조는 동일" 원칙상 복붙이 되어 가독성 악화). 가독성: ASCII 도식 → 표 전환(End-to-End·프레임 타임라인·`Publish/` 내용물), 빌드 흐름 26줄 단일 블록 → 씬/컷 2단 분할, 구버전 차이표 → ==접힌 부록==으로 강등(규칙이 아닌 마이그레이션 현황), 빌드 순서 ①~⑦ ↔ 임포트 매핑표 상호 참조. [[30 Cinematic Pipeline]]
- 시네마틱 빌드 임포트 소스 확정 — 구 `R##`(`_Fin`/`_Pin`) 리테이크 폴더 대신 ==`Publish/` 최신 `v###`==에서 임포트. ==파이널 = 최대 v==(상태 접미사 폐지, 이전 버전 재선택은 새 번호로 재퍼브 — append-only 롤백). [[30 Cinematic Pipeline#3. 서버 소스 구조 (빌드 입력)]], [[StyleGuide/DirectoryRules/DCCSource/01 Common Rules]]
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
- EBNF `Qualifier` 정의에 `Share` 추가 — [[05 Naming Rules#부록: 형식 문법 (EBNF)]]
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
