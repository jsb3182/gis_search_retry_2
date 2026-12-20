"""국토교통부 AL_D010 서울 전체의 품질을 집계한다. 로컬 인덱스는 --index에서만 생성한다."""
from collections import Counter
from pathlib import Path
import argparse
import hashlib
import json
import math
import struct
import zipfile

ROOT = Path(r'E:\geo_ai_data\datasets\vworld\18-seoul-20261209')
ZIP = 'AL_D010_11_20261209'
SHA = 'be86e255505eccb5599eac82eb92adb21751a5b6491e1e2ebebf0c1b90c94f35'


def number(raw, limit):
    s = raw.strip()
    if not s:
        return '공백', None
    try:
        v = float(s)
    except ValueError:
        return '형식 오류', None
    if v == 0:
        return '0', None
    if not 0 < v <= limit or (limit == 200 and not v.is_integer()):
        return '범위 확인', None
    return '양수', v


def geometry(buf):
    if len(buf) < 44 or struct.unpack_from('<i', buf)[0] != 5:
        return None
    l, b, r, t, count, size = struct.unpack_from('<4d2i', buf, 4)
    if not (0 < count <= 5000 and 3 < size <= 100000 and
            len(buf) == 44 + 4*count + 16*size and l < r and b < t):
        return None
    starts = [*struct.unpack_from('<%di' % count, buf, 44), size]
    rings = []
    if starts[0] != 0:
        return None
    for i, j in zip(starts, starts[1:]):
        if not 0 <= i < j <= size or j-i < 4:
            return None
        xy = list(struct.iter_unpack('<dd', buf[44+count*4+i*16:44+count*4+j*16]))
        if xy[0] != xy[-1] or any(not(l-.001 <= x <= r+.001 and b-.001 <= y <= t+.001) for x, y in xy):
            return None
        rings.append([[round(x, 3), round(y, 3)] for x, y in xy[:-1]])
    return [l,b,r,t], rings


def run(index=False):
    with (ROOT / (ZIP+'.zip')).open('rb') as src:
        if hashlib.file_digest(src, 'sha256').hexdigest() != SHA:
            raise ValueError('공급본 변경. 먼저 스키마와 출처를 재검토하세요.')
    folder = ROOT/'grid-v1'
    if index:
        folder.mkdir(exist_ok=False)
    buildings, floors, counts, codes, dates = (Counter() for _ in range(5))
    ids, handles = set(), {}
    try:
        with zipfile.ZipFile(ROOT / (ZIP+'.zip')) as z:
            if b'Korea_Central_Belt_2010' not in z.read(ZIP+'.prj'):
                raise ValueError('좌표계 확인 필요')
            with z.open(ZIP+'.dbf') as db, z.open(ZIP+'.shp') as shp, z.open(ZIP+'.shx') as ix:
                count, hdr, length = struct.unpack_from('<IHH', db.read(32), 4)
                offsets, pos = [], 1
                for n in range(29):
                    field = db.read(32)
                    if field[:11].rstrip(b'\0') != ('A%d' % n).encode():
                        raise ValueError('필드 순서 확인 필요')
                    offsets.append(slice(pos, pos+field[16]))
                    pos += field[16]
                if hdr != 961 or pos != length or db.read(1) != b'\r':
                    raise ValueError('DBF 길이 오류')
                shp.read(100)
                ix.read(100)
                for i in range(1, count+1):
                    record = db.read(length)
                    off, words = struct.unpack('>ii', ix.read(8))
                    if off*2 != shp.tell() or struct.unpack('>ii', shp.read(8)) != (i,words) or len(record) != length:
                        raise ValueError('SHP·SHX·DBF 순서 불일치')
                    face = geometry(shp.read(2*words))
                    if record[:1] != b' ':
                        counts['삭제'] += 1
                        continue
                    def col(k):
                        return record[offsets[k]].strip()
                    hs,h = number(col(16),1000)
                    fs,f = number(col(26),200)
                    buildings[hs] += 1
                    floors[fs] += 1
                    counts[('높이 있음' if h else '높이 없음')+' / '+('층수 있음' if f else '층수 없음')] += 1
                    if h and f and not 1.8 <= h/f <= 8:
                        counts['층당 높이 별도 검토'] += 1
                    for k in (1,2,8,10,12,13,14,19,22,23,27,28):
                        if not col(k):
                            counts['A%d 공백' % k] += 1
                    if col(1):
                        ids.add(col(1))
                    codes[col(23)] += 1
                    dates[col(22)] += 1
                    if not face:
                        counts['도형 보류'] += 1
                        continue
                    counts['구조 확인 도형'] += 1
                    box, rings = face
                    if not index:
                        continue
                    l,b,r,t = box
                    if r-l>5000 or t-b>5000 or sum(map(len,rings))>4000:
                        counts['인덱스 보류'] += 1
                        continue
                    item = json.dumps([i,box,h,f,rings],separators=(',',':'),allow_nan=False)+'\n'
                    for x in range(math.floor(l/2000),math.floor(r/2000)+1):
                        for y in range(math.floor(b/2000),math.floor(t/2000)+1):
                            tile = '%d-%d' % (x,y)
                            if tile not in handles:
                                handles[tile] = (folder/(tile+'.jsonl')).open('x',encoding='ascii')
                            handles[tile].write(item)
                if ix.read(1) or shp.read(1):
                    raise ValueError('여분의 도형 발견')
    finally:
        for f in handles.values():
            f.close()
    if index:
        (folder/'index.jsonl').write_text(json.dumps({'sha256': SHA, 'records': count}), encoding='ascii')
    print('행',count,'식별번호 종류',len(ids),'지역코드 종류',len(codes),'기준일 분포',dates.most_common(3))
    print('높이',dict(buildings),'지상층',dict(floors),dict(counts),'타일',len(handles))


if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--index',action='store_true')
    run(p.parse_args().index)
