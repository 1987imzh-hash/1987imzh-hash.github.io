# 1987imzh-hash.github.io

개발자·재택근무자를 위한 **가성비 데스크 셋업 비교 가이드** (정적 사이트, GitHub Pages).

- 주소: https://1987imzh-hash.github.io/
- 구성: `index.html` + `styles.css` + `app.js` + `links.json` (+ `robots.txt`, `sitemap.xml`)
- 카테고리 6개 · 제품 21종 (2026-12-18 온라인 최저가 시세 기준)

## 쿠팡 파트너스 링크 교체 방법

`links.json`의 각 제품 항목에서 `affiliate_url` 값만 발급받은 파트너스 링크로 바꾸면 됩니다.
값이 비어 있으면 `search_url`(쿠팡 검색)로 연결되고, 값이 있으면 페이지 로드 시
`app.js`가 버튼을 해당 파트너스 링크로 자동 교체합니다(새 탭 + `rel="sponsored nofollow noopener"`).

```json
"monitor-v27q100": {
  "name": "주연테크 V27Q100",
  "category": "27인치 모니터",
  "search_url": "https://www.coupang.com/np/search?q=...",
  "affiliate_url": "https://link.coupang.com/a/여기에_발급_링크"
}
```

링크를 바꾼 뒤 `main` 브랜치에 커밋·푸시하면 1~2분 안에 반영됩니다.

## 알리익스프레스 제휴 링크 (2026-12-22 추가)

- 제휴 포털: https://portals.aliexpress.com/affiportals/web/home.htm (`1987imzh@gmail.com`, Tracking ID `default`, Ship to `Korea`)
- 링크 생성: 포털 → Tools → Link Generator → 상품 URL 입력 → **Get Tracking Link** → 나온 `https://s.click.aliexpress.com/e/...` 링크를 사용
- 상품 8종 데이터: `tools/build.py`의 `ALI_PRODUCTS` (2026-12-22 한국 배송 KRW 기준 가격·평점)
- `links.json`의 `aliexpress.slots`에 상품별 `product_url`(상품 원본)과 `affiliate_url`(추적 링크)이 기록됨
- 페이지 버튼은 `data-ali-slot`으로 연결되며 `target="_blank" rel="noopener noreferrer sponsored"`가 적용됨
- 고지 문구: "이 페이지에는 알리익스프레스 어필리에이트 링크가 포함되어 있으며, 구매 시 일정액의 수수료를 제공받습니다." (상단 고지 바·알리 섹션·푸터)
- 쿠팡 파트너스 `slots`의 `affiliate_url`은 `build.py`를 다시 실행해도 기존 `links.json` 값이 보존됨

## 수정 후 재빌드

제품·문구·가격을 바꿀 때는 `tools/build.py`의 데이터를 고치고 저장소 루트에서 실행하세요.

```bash
python3 tools/build.py
```

`index.html`, `links.json`, `sitemap.xml`이 다시 생성됩니다. (`styles.css`, `app.js`,
`robots.txt`, `.nojekyll`은 손으로 관리합니다.)

## 배포 (저장소 생성 후)

```bash
bash tools/deploy.sh
```

`tools/deploy.sh`는 빌드 → `main` 푸시 → GitHub Pages 활성화까지 한 번에 처리합니다.
저장소 **Settings → Pages**에서 직접 설정할 경우 Source는 `Deploy from a branch`,
Branch는 `main` / `/ (root)`로 지정하세요.

- 주소: https://1987imzh-hash.github.io/
- `robots.txt`: `Sitemap: https://1987imzh-hash.github.io/sitemap.xml`
