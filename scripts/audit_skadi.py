"""직접 수집한 Skadi와 지오 워크벤치의 공개 지형 타일 네 장을 대조한다."""
import gzip
import hashlib
import json
from pathlib import Path
import struct
from urllib.request import urlopen

DATA = Path(r'E:\geo_ai_data\datasets')
BASE = 'http://127.0.0.1:5179/korea/'


def read(path, digest=None):
    with urlopen(BASE + path, timeout=40) as response:
        if response.url != BASE + path:
            raise ValueError('자료 경로 변경')
        content = response.read(2_100_001)
    if len(content) > 2_100_000 or digest and hashlib.sha256(content).hexdigest() != digest:
        raise ValueError('타일 버전이나 크기 불일치')
    return content


def check():
    files = json.loads((DATA/'site-sources-70-80.json').read_text(encoding='utf-8'))['자료']
    meta = json.loads(read('index.json'))
    hashes = json.loads(read('terrain/index.json', meta['terrain']))['tiles']
    raw = next(f for f in files if f['경로']=='geo-public-70')
    strips = []
    for name, length, sha in raw['파일']:
        data = (DATA/'geo-public-70'/name).read_bytes()
        if len(data) != length or hashlib.sha256(data).hexdigest() != sha:
            raise ValueError('수집본 확인 필요')
        hgt = gzip.decompress(data)
        if len(hgt) != 3601**2*2:
            raise ValueError('HGT 길이 확인')
        east = int(name[4:7])
        strips.append([hgt[i*7202+j:i*7202+j+2] for i in range(3601)
                       for j in [7200 if east == 126 else 0]])
        for row in (149,150):
            col = 507 if east==126 else 508
            key = f'{col}-{row}'
            tile = gzip.decompress(read('terrain/'+key+'.bin', hashes[key]))
            if len(tile) != 901**2*2:
                raise ValueError('타일 길이 확인')
            diffs = gaps = 0
            for y in range(901):
                offset = 2 * ((y+(151-row)*900)*3601 + (col-east*4)*900)
                left = struct.unpack_from('>901h', hgt, offset)
                # 웹 타일은 각 행의 첫 값과 직전 열 대비 차분을 16비트로 보관한다.
                right = []
                prev = 0
                for delta in struct.unpack_from('<901h', tile, y*1802):
                    prev = ((prev + delta + 32768) % 65536) - 32768
                    right.append(prev)
                for a, b in zip(left, right):
                    if min(a, b)<=0:
                        gaps += 1
                    elif a!=b:
                        diffs += 1
            print(meta['built'],key,'양수 쌍',901**2-gaps,'제외',gaps,'양수 중 값 차이',diffs)
    print('인접 경계 불일치',sum(a!=b for a,b in zip(*strips,strict=True)))


if __name__ == '__main__':
    check()
