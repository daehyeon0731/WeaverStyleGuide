---
tags: [style-guide, cinematic, color, unreal]
aliases: ["Sequencer Naming and Color", "Sequencer Naming", "Sequencer Color", "시퀀서 명명", "시퀀서 컬러", "컬러 규칙", "색상 규칙"]
roles: [animator, lighter, vfx, compositor]
---

# 🎬 시퀀서 명명과 컬러 (Basic)

> [[Cinematic|← 시네마틱 챕터]]

> [!note] 이 노트는 Basic — 형식 무관 공유 규칙입니다
> 공통 명명 원칙, 시퀀서 3계층 패턴, 서브타입 토큰, 서브타입별 Folder Color / Track Color 지정은 시리즈·캠페인 공통입니다. 명명 패턴 안의 ==콘텐츠 식별 구간==이 형식마다 다른 토큰열로 바뀌며, 그 값은 [[Campaign Cinematic|캠페인 콘텐츠 식별 구간]]·[[Episode Cinematic|에피소드 콘텐츠 식별 구간]]에서 정의합니다. 색상 값은 서브타입에만 대응하며 형식에 따라 달라지지 않습니다.

> [!warning] 이 노트의 소관 범위
> 이 노트는 ==시퀀서 명명==과 그 명명을 공유하는 ==DCC 파일명==, 그리고 언리얼 시퀀서의 ==Folder Color / Track Color==만 다룹니다. 다음은 각 정본 소관입니다.
> - ==레벨 명명== → [[Level Composition|레벨 구성]]
> - ==파일 명명== → [[FileRules/UnrealEngine/04 Cinematic]]
> - ==렌더 에셋 명명== → [[Render Composite and Post]]

---

## 1. 공통 명명 원칙

시퀀서 이름과 DCC 파일명은 ==동일한 명명 원칙==을 공유합니다. 캐릭터 이름을 제외한 모든 이름은 ==줄여 쓰지 않습니다==.

### 1.1. 캐릭터 명명법

캐릭터를 지칭할 때에는 제작 인원들의 합의에 따라 ==이름을 그대로 사용==할지, ==이니셜을 사용==할지 결정합니다.

**이름을 그대로 사용하는 경우** — 기본 명명법에 따라 ==PascalCase==를 사용합니다.

> [!example]- 예시
> | 캐릭터 |
> |--------|
> | `Daehyeon` |
> | `SeoHyun` |
> | `Seunghyeon` |

**이니셜을 사용하는 경우** — 모든 캐릭터를 합의된 글자수에 맞추어 ==모두 대문자==로 작성합니다.

> [!example]- 예시
> | 이름 | 이니셜 |
> |------|--------|
> | Daehyeon | `JDH` |
> | SeoHyun | `JSH` |
> | Minseong | `KMS` |
> | Yunseo | `AYS` |
> | Seunghyeon | `HSH` |

### 1.2. 축약 규칙

> [!warning] 명명 주의
> - 캐릭터 이름을 제외한 모든 이름은 ==줄여서 사용하지 않습니다==.
> - 버전(`v###`)은 시퀀서 이름에 쓰지 않습니다. ==예외는 `TakeRecord/` 아래의 테이크 시퀀스(`TSEQ_`)뿐==이며, 이때 `_v###`는 테이크 번호입니다([[FileRules/UnrealEngine/04 Cinematic]] §1.1).

---

## 2. 시퀀서 3계층 패턴

시퀀서는 세 계층으로 구성합니다.

| 구분 | Prefix | 역할 |
|------|--------|------|
| 마스터 시퀀스 | `MSEQ_` | 씬 전체를 담는 상위 시퀀스 |
| 컷 시퀀스 | `CSEQ_` | 컷 단위 시퀀스 |
| 서브 시퀀스 | `SSEQ_` | 타입별 서브시퀀스 |

패턴의 ==콘텐츠 식별 구간==은 형식이 정하는 토큰열입니다 (그 값 → 각 형식 노트). 프로젝트코드는 항상 맨 앞에 옵니다.

```
마스터:  MSEQ_{프로젝트코드}_{콘텐츠 식별 구간}_{씬}
컷:      CSEQ_{프로젝트코드}_{콘텐츠 식별 구간}_{씬}_{컷}
서브:    SSEQ_{프로젝트코드}_{콘텐츠 식별 구간}_{씬}_{컷}_{서브타입}
씬 서브: SSEQ_{프로젝트코드}_{콘텐츠 식별 구간}_{씬}_{서브타입}
```

> [!example]- 콘텐츠 식별 구간 바인딩
> `{콘텐츠 식별 구간}` 자리에 형식이 정하는 토큰열을 넣습니다. 형식별 완성 예시와 토큰 정본은 각 형식 노트 → [[Campaign Cinematic|캠페인]]·[[Episode Cinematic|에피소드]].

---

## 3. 서브타입 토큰

서브 시퀀스는 아래 7종 서브타입 토큰 중 하나로 끝맺습니다.

| 서브타입 | 용도 |
|----------|------|
| `ANIM` | 캐릭터·오브젝트 애니메이션 |
| `CAM` | 카메라 |
| `LGT` | 라이팅 |
| `VFX` | 이펙트 |
| `Sound` | 사운드 |
| `LayoutAdjust` | 레이아웃 조정 |
| `Media` | 미디어 트랙 |

---

## 4. 서브타입별 폴더·트랙 컬러

언리얼 시퀀서에서 ==Folder Color==와 ==Track Color==를 아래 표에 따라 지정합니다. 각 서브타입마다 Folder용 밝은 색과 Track용 낮은 채도 색이 짝을 이룹니다.

| 색상 | Hex | Type | 용도 |
| ---- | --- | ---- | ---- |
| <span style="display:inline-block;width:60px;height:18px;background:#FF604F;border-radius:4px;vertical-align:middle;"></span> | `#FF604F` | **UE Anim SSEQ Folder Color** | 애니메이션 디렉토리 |
| <span style="display:inline-block;width:60px;height:18px;background:#77474B;border-radius:4px;vertical-align:middle;"></span> | `#77474B` | UE Anim SSEQ Track Color | 애니메이션 트랙 |
| <span style="display:inline-block;width:60px;height:18px;background:#4DA1FB;border-radius:4px;vertical-align:middle;"></span> | `#4DA1FB` | **UE CAM SSEQ Folder Color** | 카메라 디렉토리 |
| <span style="display:inline-block;width:60px;height:18px;background:#606E94;border-radius:4px;vertical-align:middle;"></span> | `#606E94` | UE CAM SSEQ Track Color | 카메라 트랙 |
| <span style="display:inline-block;width:60px;height:18px;background:#FF9E3B;border-radius:4px;vertical-align:middle;"></span> | `#FF9E3B` | **UE VFX SSEQ Folder Color** | VFX 디렉토리 |
| <span style="display:inline-block;width:60px;height:18px;background:#997E6D;border-radius:4px;vertical-align:middle;"></span> | `#997E6D` | UE VFX SSEQ Track Color | VFX 트랙 |
| <span style="display:inline-block;width:60px;height:18px;background:#FFED49;border-radius:4px;vertical-align:middle;"></span> | `#FFED49` | **UE LGT SSEQ Folder Color** | 라이팅 디렉토리 |
| <span style="display:inline-block;width:60px;height:18px;background:#9C946E;border-radius:4px;vertical-align:middle;"></span> | `#9C946E` | UE LGT SSEQ Track Color | 라이팅 트랙 |
| <span style="display:inline-block;width:60px;height:18px;background:#A14FFF;border-radius:4px;vertical-align:middle;"></span> | `#A14FFF` | **UE Sound SSEQ Folder Color** | 사운드 디렉토리 |
| <span style="display:inline-block;width:60px;height:18px;background:#745380;border-radius:4px;vertical-align:middle;"></span> | `#745380` | UE Sound SSEQ Track Color | 사운드 트랙 |
| <span style="display:inline-block;width:60px;height:18px;background:#009416;border-radius:4px;vertical-align:middle;"></span> | `#009416` | **UE Media SSEQ Folder Color** | 미디어 디렉토리 |
| <span style="display:inline-block;width:60px;height:18px;background:#6E7F5C;border-radius:4px;vertical-align:middle;"></span> | `#6E7F5C` | UE Media SSEQ Track Color | 미디어 트랙 |
| <span style="display:inline-block;width:60px;height:18px;background:#00BFBA;border-radius:4px;vertical-align:middle;"></span> | `#00BFBA` | **UE LayoutAdjust SSEQ Folder Color** | 레이아웃 조정 디렉토리 |
| <span style="display:inline-block;width:60px;height:18px;background:#498583;border-radius:4px;vertical-align:middle;"></span> | `#498583` | UE LayoutAdjust SSEQ Track Color | 레이아웃 조정 트랙 |

> [!quote] 매칭 원칙
> - ==Folder Color==는 채도가 높은 대표색, ==Track Color==는 같은 계열의 낮은 채도색으로 지정해 폴더/트랙을 한눈에 구분합니다.
> - 서브타입별 색상은 §3 서브타입 토큰(`ANIM`·`CAM`·`LGT`·`VFX`·`Sound`·`Media`·`LayoutAdjust`)과 1:1로 대응합니다.

---

> [!info] 관련 정본
> - [[FileRules/UnrealEngine/04 Cinematic]] — 파일 명명 규칙
> - [[14 Media Rules]] — 미디어 트랙에서 Media 컬러(`#009416`) 사용
> - [[Cinematic Structure|시네마틱 구조]] · [[Level Composition|레벨 구성]] · [[Frame Timing|프레임 타이밍]]
