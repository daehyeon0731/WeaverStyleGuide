# Weaver StyleGuide

언리얼 엔진 기반 **리니어 콘텐츠(시네마틱) 제작 파이프라인 스타일가이드**입니다.

에셋 제작 → 라이브러리 → 시네마틱(레이아웃·애니메이션·카메라·VFX·라이팅) → 렌더·합성에 이르는
전 공정의 명명 규칙, 디렉토리 구조, 버전 모델, 의사결정 체계를 정의합니다.
개별 스튜디오는 이 가이드를 정본으로 삼아 자체 SOP로 커스터마이즈할 수 있습니다.

## 읽는 방법

- **시작점: [StyleGuide/00 Index](StyleGuide/00%20Index.md)** — 전체 목차
- 이 저장소는 [Obsidian](https://obsidian.md) 볼트입니다. Obsidian으로 열면 위키링크·콜아웃·그래프 뷰가 온전히 동작합니다 (GitHub 웹에서도 대부분 읽을 수 있습니다).

## 문서 구성

```
StyleGuide/
├── 00~05    기반 — 목차, 이념, 문서·명명 규칙
├── 08~14    에셋 — 확장자, 에셋·텍스처 명명, 서버, 라이브러리, 미디어
├── 15~17    프로덕션 — 시네마틱 구조, 시퀀서 컬러, 렌더 가이드
├── 21~26    직무별 퀵스타트 — 모델러/리거/애니메이터/VFX/라이터/컴포지터
├── 30~37    시네마틱 파이프라인 — 개요·도식, 레이아웃, 애니메이션, 카메라,
│            VFX, 라이팅, 렌더·합성, 사운드·컬러
├── 50~51    의사결정 — 이념, 컨펌 파이프라인
├── DirectoryRules/  FileRules/  AssetComposition/   ← 도메인별 상세 규칙
└── CHANGELOG.md  CONTRIBUTING.md
```

## Obsidian 플러그인

이 볼트는 필요한 커뮤니티 플러그인과 설정을 **동봉**하고 있습니다. Obsidian으로 열고
"커뮤니티 플러그인 신뢰"만 허용하면 관리자가 보는 화면과 동일하게 표시됩니다.

| 플러그인 | 용도 |
|----------|------|
| Dataview | 00 Index 자동 문서 목록 |
| Highlightr | `==핵심 용어==` 색상 강조 |
| Excalidraw / Kanban / Icon Folder | 도식·보드·아이콘 |

## 웹사이트

MkDocs Material 기반 정적 사이트를 제공합니다.

```bash
pip install mkdocs-material
python site/convert.py          # Obsidian → MkDocs 변환
mkdocs build -f site/mkdocs.yml # site/build/ 에 출력
```

`main` 브랜치에 푸시되면 GitHub Actions가 자동으로 GitHub Pages에 배포합니다.

## 기여

제안·오류 제보는 Issue와 PR로 받습니다. 규칙 변경 절차는
[CONTRIBUTING](StyleGuide/CONTRIBUTING.md)과 [CHANGELOG](StyleGuide/CHANGELOG.md) 규약을 따릅니다.

## 라이선스·문의

- [Apache License 2.0](LICENSE) — 출처를 표기하면 자유롭게 사용·수정·파생(비공개 사내 SOP 포함)할 수 있습니다.
- 문의: daeheyeon0731@gmail.com
