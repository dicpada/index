/* 法振 작가 사진첩 앨범 목록
   ─ 앨범 하나 = 이벤트 하나 (장소 + 촬영 날짜)
   ─ path : 사진이 있는 폴더 (PHOTO_BASE 아래). thumb/ web/ orig/ 가 들어 있음
   ─ photos : make_album.py 가 만든 photos.json 내용을 그대로 붙여 넣음
   ─ path 가 없는 앨범은 시험용 (sample 폴더 사진을 돌려 씀) */

const ARTIST = { hanja:'法振', ko:'법진', en:'Beopjin' };

/* 사진 주소의 앞부분. 지금은 이 폴더 안의 photos/, R2에 올린 뒤에는 R2 주소로 */
const PHOTO_BASE = 'photos';
// const PHOTO_BASE = 'https://photos.soo-soo.net/beopjin';

/* 대분류 순서 */
const CATS = ['박물관','사찰','한국불교보물'];

const ALBUMS = [
  { cat:'사찰', place:'금산사', hanja:'金山寺', mountain:'母岳山', en:'Geumsansa', region:'전북 김제',
    date:'2020-04-12', path:'temple/geumsansa/2020-04-12',
    photos: [{"f":"DSC00443.webp","o":"DSC00443.JPG","w":2576,"h":1717},
      {"f":"DSC00451.webp","o":"DSC00451.JPG","w":1717,"h":2576},
      {"f":"DSC00453.webp","o":"DSC00453.JPG","w":1717,"h":2576},
      {"f":"DSC00456.webp","o":"DSC00456.JPG","w":2576,"h":1717},
      {"f":"DSC00460.webp","o":"DSC00460.JPG","w":2576,"h":1717},
      {"f":"DSC00462.webp","o":"DSC00462.JPG","w":2576,"h":1717},
      {"f":"DSC00468.webp","o":"DSC00468.JPG","w":1717,"h":2576},
      {"f":"DSC00519.webp","o":"DSC00519.JPG","w":2576,"h":1717}] },

  /* ── 아래는 시험용 (실제 앨범이 생기면 지우기) ── */
  { cat:'박물관', place:'(시험) 해인사성보박물관', date:'2025-08-08', n:46 },
  { cat:'박물관', place:'(시험) 리움삼성미술관',   date:'2025-03-02', n:27 },
  { cat:'사찰',   place:'(시험) 해인사',           date:'2025-08-08', n:34 },
  { cat:'사찰',   place:'(시험) 해인사',           date:'2024-10-19', n:21 },
  { cat:'한국불교보물', place:'(시험) 범종',       date:'2025-08-08', n:17 },
];
