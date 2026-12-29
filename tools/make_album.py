#!/usr/bin/env python3
"""
앨범 폴더 하나를 사진첩용 세 가지 크기로 만든다.

  python3 make_album.py <사진 폴더> <내보낼 폴더>

내보낼 폴더 안에 생기는 것
  thumb/   짧은 변 400px, WebP  (격자 보기 · 휴대폰 두 장 보기에서도 선명)
  web/     긴 변 2560px, WebP   (눌러서 크게 볼 때)
  orig/    원본 그대로     (내려받기)
  photos.json  사진 목록 (파일 이름, 가로·세로 크기)  → 사진첩 앨범 목록에 붙여 넣음

필요한 것: Python 3, Pillow  (pip3 install Pillow)
"""
import io, json, shutil, sys
from pathlib import Path
from PIL import Image, ImageOps, ImageCms

THUMB_SHORT = 400
WEB_LONG = 2560
EXTS = {'.jpg', '.jpeg', '.png', '.tif', '.tiff', '.webp', '.heic'}

SRGB = ImageCms.createProfile('sRGB')
SRGB_BYTES = ImageCms.ImageCmsProfile(SRGB).tobytes()


def to_srgb(im):
    """색 프로필이 있으면 sRGB로 바꿔서, 어느 화면에서나 같은 색으로 보이게."""
    icc = im.info.get('icc_profile')
    im = im.convert('RGB')
    if icc:
        try:
            src = ImageCms.ImageCmsProfile(io.BytesIO(icc))
            im = ImageCms.profileToProfile(im, src, SRGB, outputMode='RGB')
        except Exception:
            pass
    return im


def main(src, out):
    src, out = Path(src), Path(out)
    files = sorted(p for p in src.iterdir() if p.suffix.lower() in EXTS and not p.name.startswith('.'))
    if not files:
        sys.exit(f'사진이 없어요: {src}')
    for d in ('thumb', 'web', 'orig'):
        (out / d).mkdir(parents=True, exist_ok=True)

    listing, total = [], {'thumb': 0, 'web': 0, 'orig': 0}
    for i, p in enumerate(files, 1):
        name = p.stem + '.webp'
        im = Image.open(p)
        im = ImageOps.exif_transpose(im)          # 세로 사진 방향 바로잡기
        im = to_srgb(im)
        w, h = im.size

        # 보기용: 긴 변 2560
        web = im.copy()
        web.thumbnail((WEB_LONG, WEB_LONG), Image.LANCZOS)
        web.save(out / 'web' / name, 'WEBP', quality=78, method=6, icc_profile=SRGB_BYTES)

        # 썸네일: 짧은 변 680
        s = THUMB_SHORT / min(w, h)
        th = im.resize((max(1, round(w * s)), max(1, round(h * s))), Image.LANCZOS) if s < 1 else im.copy()
        th.save(out / 'thumb' / name, 'WEBP', quality=72, method=6, icc_profile=SRGB_BYTES)

        # 원본: 손대지 않고 복사 (jpg가 아니면 그대로의 확장자)
        orig_name = p.name
        shutil.copy2(p, out / 'orig' / orig_name)

        for d, f in (('thumb', name), ('web', name), ('orig', orig_name)):
            total[d] += (out / d / f).stat().st_size
        listing.append({'f': name, 'o': orig_name, 'w': w, 'h': h})
        print(f'{i:>4}/{len(files)}  {p.name}  {w}x{h}')

    (out / 'photos.json').write_text(json.dumps(listing, ensure_ascii=False, indent=1), encoding='utf-8')
    mb = lambda b: f'{b / 1e6:,.1f}MB'
    print(f"\n완료: {len(files)}장  ·  썸네일 {mb(total['thumb'])}  ·  보기용 {mb(total['web'])}  ·  원본 {mb(total['orig'])}")


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
