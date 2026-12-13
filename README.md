# 이예림 FDE 포트폴리오

AXMOS 미국 지사 FDE(Forward Deployed Engineer) 지원용 포트폴리오입니다.
Claude 디자인 캔버스에서 만든 원본과, 페이지에 쓰인 이미지·폰트를 보관합니다.

- 사이트: https://maylee23.github.io/fde-portfolio/
- 디자인 원본: https://claude.ai/artifact/PLN89z1u6VCaRk3CrKzD5L

## 구성

| 경로 | 내용 |
|---|---|
| `index.html` | 배포용 정적 페이지 (GitHub Pages) |
| `vendor/preact-htm.module.js` | 페이지 렌더링용 Preact + htm (htm 3.1.1, MIT) |
| `tools/build_site.py` | 디자인 원본으로 `index.html`을 다시 만드는 스크립트 |
| `project/Main.dc.html` | 포트폴리오 페이지 원본 (Claude 디자인 캔버스 DC 컴포넌트) |
| `project/canvas.json` | 캔버스 설정 (아트보드 크기, 첫 화면 보기 방식) |
| `assets/images/` | 페이지에 쓰인 사진과 이미지 |
| `assets/fonts/` | 페이지에 쓰인 폰트 파일 |

`Main.dc.html`은 Claude 디자인 캔버스 전용 형식이라 일반 웹 서버에서 그대로 열리지 않습니다.
이미지와 폰트는 원본 안에서 `/_blob/<ID>` 주소로 불러오며, 아래 표가 파일과 ID의 대응입니다.

## 사이트 다시 만들기

디자인을 고친 뒤 `project/Main.dc.html`을 최신본으로 바꾸고 아래를 실행하면 `index.html`이 새로 만들어집니다.

```bash
python3 tools/build_site.py project/Main.dc.html index.html
```

## 섹션

1. Hero: 인사말, 사원증 목걸이, 스크롤 안내
2. About me: 사진 3장과 역량 메모 3장 (Engineering · Sales · Consulting)
3. Featured works: 대표 프로젝트 4개
4. Experience: 경력 4곳
5. Side projects: Forward Fellowship 최우수상(ReAX), AI 상담멘토링 등
6. Study
7. Good words: 함께 일한 분들의 추천사
8. Footer: 연락처

## 에셋 대응표

| 파일 | 원본 주소 | 쓰인 곳 |
|---|---|---|
| `images/profile.png` | `/_blob/b9ee0580fe3f029fc519e631c22a2d91` | 상단 바 프로필 사진 |
| `images/about-rooftop.jpg` | `/_blob/fde0a81a445b81ccac5f96a26c4ee58d` | About me · 왼쪽 위 (루프탑) |
| `images/about-vaiv-building.jpg` | `/_blob/7b58ebea456d9a7dcddd3e18aa3939fd` | About me · 오른쪽 위 (VAIV 사옥 앞) |
| `images/about-office.jpg` | `/_blob/29a72704e7de7214d52a0f31a10be69d` | About me · 아래 가운데 (사무실 노트북) |
| `images/work-ai-report.png` | `/_blob/d7837762acc28e0938211e669b45b13e` | Featured works · AI Report (바이브컴퍼니) |
| `images/work-kcd-report.jpg` | `/_blob/518b7ada864c943f30bd8b476d4c3d82` | Featured works · 업종 동향 보고서 (한국신용데이터) |
| `images/work-samsung-workbench.png` | `/_blob/e543a915eee2070c3f7642ef2168724b` | Featured works · 삼성전자 보고서 (바이브컴퍼니) |
| `images/work-selectstar-redteaming.jpg` | `/_blob/5806f470c2ed407ee04c30080bf6d479` | Featured works · 레드티밍 데이터 (셀렉트스타) |
| `images/side-forward-fellowship.jpg` | `/_blob/9069a08d81954f58240a925682dc8589` | Side projects · Forward Fellowship 최우수상 |
| `images/side-ai-mentoring.jpg` | `/_blob/1c428f335db0c353be56fea6ba852cef` | Side projects · AI 상담멘토링 강의 |
| `images/words-leeho.jpg` | `/_blob/57774cef9125d485b001397ebb220eee` | Good words · 이호 (바이브컴퍼니) |
| `images/words-kimsungjin.jpg` | `/_blob/33b35740e99d331b3ea0a7ca71848b2b` | Good words · 김성진 (바이브컴퍼니) |
| `images/words-kimnahyun.jpg` | `/_blob/2566242c1cdcdeccbf5ef7d5bc98ff0f` | Good words · 김나현 (한국신용데이터) |
| `images/words-limhanbin.jpg` | `/_blob/c16aadd8aabf53c951c8528128136b57` | Good words · 임한빈 (한국신용데이터) |
| `fonts/YKGreenForest-Bold.ttf` | `/_blob/cf2a6226b7b200149d72afabfbdecee9` | 유한킴벌리 푸른숲체 Bold |
| `fonts/YKGreenForest-Medium.ttf` | `/_blob/91fdec0a5805e14cd7eed5caf96ec070` | 유한킴벌리 푸른숲체 Medium |
| `fonts/YKGreenForest-Light.ttf` | `/_blob/686f5e67876e55dabb2962ba26b9d918` | 유한킴벌리 푸른숲체 Light |

## 폰트 라이선스

- 유한킴벌리 푸른숲체 (Bold · Medium · Light): 한글 제목과 본문에 사용. 웹 사용이 허용된 폰트입니다.
- 그리운 몽토리체는 개작·재배포가 금지되어 있고 현재 쓰지 않아 저장소에 넣지 않았습니다.
