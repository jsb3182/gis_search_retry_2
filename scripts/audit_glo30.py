"""공식 공개 GLO-30 원본을 보존하고 기존 Skadi 대조에서 제외한 저지대 표본을 확인한다."""
import gzip
import hashlib
from datetime import datetime, timezone
import json
from pathlib import Path
from urllib.request import urlopen

import numpy as np
from PIL import Image
from audit_skadi import DATA, read

DEST = DATA / 'geo-public-86'
SOURCE = 'https://copernicus-dem-30m.s3.amazonaws.com/'
LICENSE = 'https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM'
CREDIT = ('produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 '
          'provided under COPERNICUS by the European Union and ESA; all rights reserved.')


def collect(east):
    tile = f'Copernicus_DSM_COG_10_N37_00_E{east}_00_DEM'
    url = f'{SOURCE}{tile}/{tile}.tif'
    path = DEST / (tile + '.tif')
    inventory = path.with_suffix('.json')
    if inventory.exists():
        entry = json.loads(inventory.read_text(encoding='utf8'))
        if url != entry['url'] or hashlib.sha256(path.read_bytes()).hexdigest() != entry['sha256']:
            raise ValueError('저장본 원천 확인')
        return path
    with urlopen(url, timeout=100) as response:
        size = int(response.headers['Content-Length'])
        if response.url != url or response.status != 200 or size > 80_000_000:
            raise ValueError('공식 파일 경로 또는 크기 확인')
        data = response.read(size+1)
        if len(data) != size or not data.startswith(b'II*\x00'):
            raise ValueError('GeoTIFF 원본 확인')
        last = response.headers['Last-Modified']
    digest = hashlib.sha256(data).hexdigest()
    if east == 126:
        manifest = (Path(__file__).resolve().parents[1]/'geo-workbench-infra/scripts/korea_terrain.py').read_text(encoding='utf8')
        if digest not in manifest:
            raise ValueError('기존 송도 표고 해시와 다름')
    DEST.mkdir(exist_ok=True)
    if not path.exists():
        with path.open('xb') as f:
            f.write(data)
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError('저장 확인')
    entry = dict(url=url, updated=last, size=size, sha256=digest, collected=datetime.now(timezone.utc).isoformat(),
                 source='Copernicus GLO-30 Public', license=LICENSE, credit=CREDIT, area='N37', resolution='1 arc-second',
                 use='표면 고도 교차 검증 전용. 현장 측량이나 VWorld DEM90으로 취급하지 않는다.')
    with inventory.open('x', encoding='utf8') as f:
        json.dump(entry, f, ensure_ascii=False, indent=2)
    return path


def check(paths):
    meta = json.loads(read('index.json'))
    hashes = json.loads(read('terrain/index.json', meta['terrain']))['tiles']
    source = json.loads((DATA/'site-sources-70-80.json').read_text(encoding='utf-8'))['자료']
    signatures = {name:sha for item in source if item['경로']=='geo-public-70' for name, length, sha in item['파일']}
    for east, path in paths.items():
        hgt = DATA / 'geo-public-70' / f'N37E{east}.hgt.gz'
        if hashlib.sha256(hgt.read_bytes()).hexdigest() != signatures[hgt.name]:
            raise ValueError('Skadi 저장본 확인')
        raw = np.frombuffer(gzip.decompress(hgt.read_bytes()), '>i2').reshape(3601,3601)
        with Image.open(path) as img:
            print(east, img.size, img.mode, img.tag_v2.get(33922), img.tag_v2.get(33550))
            if img.size != (3600,3600) or img.mode != 'F' or 4326 not in img.tag_v2[34735]:
                raise ValueError('투영과 자료형 확인')
            if not np.allclose(img.tag_v2[33922][3:5], (east,38), atol=1e-9, rtol=0) or not np.allclose(
                    img.tag_v2[33550][:2], [1/3600]*2, atol=1e-10, rtol=0):
                raise ValueError('화소 위치 확인')
            dem = np.asarray(img)
        if not -4000 <= dem.min() <= dem.max() <= 4000:
            raise ValueError('표고 범위 확인')
        for y in (149,150):
            x = 507 if east==126 else 508
            key = f'{x}-{y}'
            published = np.frombuffer(gzip.decompress(read('terrain/'+key+'.bin',hashes[key])), '<i2').reshape(901,901)
            published = np.cumsum(published,axis=1,dtype=np.int16)[:900,:900]
            section = np.s_[(151-y)*900:(152-y)*900,(x-4*east)*900:(x-4*east+1)*900]
            left, ref = raw[section], dem[section]
            gap = (left<=0) & (left!=-32768)
            supplement = gap & (ref>0)
            target = np.where(supplement,np.maximum(1,np.rint(ref)),left)
            print(key, '저지대',gap.sum(),'양수 보충',supplement.sum(),'불일치',np.count_nonzero(target[gap]!=published[gap]))


if __name__ == '__main__':
    inputs = {x:collect(x) for x in (126,127)}
    check(inputs)
