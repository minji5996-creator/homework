# FUNNY NOVA 팀 공유 에셋

2026-12-02 로컬 제작 폴더 기준으로 수집했습니다. 공통 작업 규칙은 [AGENTS.md](AGENTS.md)를 확인하세요.

## 포함 범위

- 6개 에피소드 폴더의 모든 이미지·음성·BGM·영상 파일과 자막, 남아 있는 렌더 스크립트.
- BLUE·MINT·PINK·YELLOW 공식 캐릭터 이미지와 확정 음성 4종.
- 공식 COSMIC DOT 흰색 로고와 NIGHT SHIFT 별도 최종 4K 영상.
- 총 322개: 미디어 296개, 자막·렌더 스크립트 26개. 원본 합계 1,785,427,661바이트(약 1.79GB).
- 원래 NOVA 폴더의 상대 경로를 유지했습니다. 파일별 크기·SHA-256은 [전체 목록](FUNNY_NOVA_ASSETS_MANIFEST.json)에 있습니다.

| 에피소드 폴더 (`outputs/` 아래) | 파일 수 |
|---|---:|
| `FUNNY_NOVA_CAKE_2026-11-26` | 6 |
| `FUNNY_NOVA_NIGHT_SHIFT_2026-11-30` | 74 |
| `FUNNY_NOVA_SNACK_HEIST_2026-11-08` | 45 |
| `FUNNY_NOVA_TEA_TIME_2026-11-08` | 31 |
| `FUNNY_NOVA_WRONG_ERA_2026-11-27` | 54 |
| `NOVA_HOLD_THE_GATE_2026-11-06` | 102 |

## 먼저 확인할 공통 기준

- 시리즈 기준 영상: `outputs/NOVA_HOLD_THE_GATE_2026-11-06/v15/FUNNY_NOVA_HOLD_THE_GATE_V15_SMALL_COSMIC_DOT_END.mp4`
- 승인 오프닝 로고: `outputs/NOVA_HOLD_THE_GATE_2026-11-06/logo/FUNNY_NOVA_EDITORIAL_BLACK.png`
- 엔딩 로고: `SVG/COSMIC_DOT_white.png`
- 캐릭터 원본: `노바 시네마틱/NOVA-BLUE.png` 등 4종.
- 확정 음성: `노바 목소리 최종/nova_blue.mp3` 등 4종.

## 내려받기

영상은 Git LFS로 관리합니다. Git과 Git LFS를 설치한 뒤 실행하세요.

```sh
git lfs install
git clone https://github.com/minji5996-creator/homework.git
cd homework
git lfs pull
```

이미 복제한 팀원은 해당 폴더에서 `git pull` 후 `git lfs pull`을 실행하세요. 웹의 ZIP 다운로드보다 위 방법을 권장합니다. 영상 파일이 작은 텍스트로 보이면 LFS 원본이 아직 내려받아지지 않은 상태입니다.

## 사용 시 주의

- 과거 수정본과 검수용 이미지도 포함했습니다. 파일명에 FINAL이나 버전 번호가 있다고 승인·게시 완료를 뜻하지 않습니다. 현재 제작 기준은 AGENTS.md를 따릅니다.
- 원본 미디어는 재인코딩하거나 변경하지 않았습니다. 중복 파일도 기존 경로의 참조를 유지하려고 보존했습니다.
- 이 목록은 확인한 로컬 6개 제작 폴더와 위 공통 원본의 범위입니다. 과거 정리로 삭제된 파일이나 외부 서비스에만 남은 파일의 존재·복구 여부는 확인하지 않았습니다.
- CapCut 전체 프로젝트·계정 메타데이터, 캐시·NumPy 중간 배열, 설치 폰트 파일은 포함하지 않았습니다. 자막 재렌더링 시 Arial Italic 등 필요한 폰트는 각 작업 환경에서 준비하세요.
- 렌더 스크립트는 제작 참고용입니다. 해당 PC의 도구 경로·폰트·추가 의존성이 필요할 수 있으며, 다른 환경에서의 실행 검증은 하지 않았습니다.
- 이 저장소는 공개 저장소입니다. 새 자료 추가 시 공유 권한을 확인하세요.
