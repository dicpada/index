# 佛敎資料總目引得 메인 (index 저장소)

이 폴더 전체를 GitHub Desktop의 `index` 저장소 폴더에 그대로 덮어쓰면 됩니다.

## 들어 있는 것
- `index.html` — 메인화면 (책장)
- `title/`, `title-yeseo/`, `art/` — 제호 글자, 예서 제호 백업, 책등 탁본
- `photography/index.html` — 사진 메뉴 (작가 네 명)
- `photography/beopjin/` — 法振 사진첩
  - `index.html` 화면, `albums.js` 앨범 목록, `sample/` 시험용 사진
  - `photos/` 금산사 시험 앨범 (thumb · web · orig) — **R2에 올릴 사진**
- `tools/make_album.py` — 앨범 폴더를 세 가지 크기로 바꾸는 프로그램

## 사진은 GitHub에 올라가지 않아요
`.gitignore` 파일이 `photography/*/photos/` 폴더를 빼 줍니다.
그래서 이 폴더째 덮어써도 사진은 커밋되지 않고, 내 컴퓨터에서 미리 볼 때만 쓰입니다.
사진은 R2에 올린 뒤 `albums.js`의 `PHOTO_BASE`를 R2 주소로 바꿉니다.

## 새 앨범 만들기
    python3 tools/make_album.py <사진 폴더> photography/beopjin/photos/temple/<절이름>/<날짜>
만들어진 `photos.json` 내용을 `albums.js`에 앨범 하나로 붙여 넣습니다.
