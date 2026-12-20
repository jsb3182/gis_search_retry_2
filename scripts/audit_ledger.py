"""서울시 OA-22424 원본 검증. 연결 후보를 진단하며 높이를 출력 자료에 이식하지 않는다."""
from audit_seoul import ROOT, ZIP, SHA, number
from pathlib import Path
from collections import Counter
import hashlib
import csv
import zipfile
import struct

SOURCE = ROOT.parents[1]/'seoul-OA-22424-20261220'/'서울시 건축물대장 표제부.csv'


def audit():
    with (ROOT/(ZIP+'.zip')).open('rb') as shp:
        if hashlib.file_digest(shp,'sha256').hexdigest()!=SHA:
            raise ValueError('GIS 건물 버전 확인 필요')
    with SOURCE.open('rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!='deef61029dde5f9635aa89717acbefa0ae5a6bf00c310e8d553a3228a2c33ccb':
            raise ValueError('표제부 원본 변경. 마지막 행과 스키마부터 재확인하세요.')
    ids, hg, levels, dates, errors, shapes = [Counter() for _ in range(6)]
    exact = set()
    valid = {}
    with SOURCE.open('rb') as f:
        header = next(csv.reader([next(f).decode('cp949')]))
        if len(header)!=63 or [header[i] for i in (14,34,36,62)]!=['건축물대장일련번호','지상층수','높이','데이터수집일']:
            raise ValueError('표제부 필드 변경')
        for count,line in enumerate(f,1):
            exact.add(hashlib.sha256(line.rstrip(b'\r\n')).digest())
            row = next(csv.reader([line.decode('cp949','surrogateescape')],strict=True))
            if len(row)!=63 or b'\0' in line:
                raise ValueError('필드 수 확인 필요')
            error=False
            if not line.isascii():
                try:
                    line.decode('cp949')
                except UnicodeDecodeError:
                    for k,text in enumerate(row):
                        if any(0xdc80 <= ord(ch) <= 0xdcff for ch in text):
                            errors[header[k]]+=1
                            error=True
            key=row[14].strip().encode('cp949','surrogateescape')
            ids[key]+=1
            h=number(row[36],1000)
            fl=number(row[34],200)
            hg[h[0]]+=1
            levels[fl[0]]+=1
            dates[row[62][:10]]+=1
            if key and not error:
                valid[key]=(h[1],fl[1])
    if count!=582958 or not line.rstrip().endswith(b'"'):
        raise ValueError('건수 또는 파일 끝 불일치')
    print('행 수',count,'동일 행 초과',count-len(exact),'문자 오류',dict(errors))
    print('일련번호 종류',len(ids),'공백',ids[b''],'중복키 수',sum(n>1 for k,n in ids.items() if k))
    print('높이 원시 숫자 분포',dict(hg),'지상층',dict(levels),'수집일',dates.most_common(4))
    with zipfile.ZipFile(ROOT/(ZIP+'.zip')) as z, z.open(ZIP+'.dbf') as db:
        n,hdr,width=struct.unpack_from('<IHH',db.read(32),4)
        fields=[]
        pos=1
        for i in range(29):
            size=db.read(32)[16]
            fields.append(slice(pos,pos+size))
            pos+=size
        if hdr!=961 or pos!=width or db.read(1)!=b'\r':
            raise ValueError('GIS 필드 변경')
        match=Counter()
        pairs=[]
        for _ in range(n):
            row=db.read(width)
            if row[:1]!=b' ':
                continue
            for k in (1,19,21):
                key=row[fields[k]].strip()
                if key:
                    shapes[(k,key)]+=1
                    if key in ids:
                        match[k]+=1
                        pairs.append((k,key,number(row[fields[16]],1000)[1],number(row[fields[26]],200)[1]))
        for k in (1,19,21):
            stats=Counter()
            for col,key,h,f in pairs:
                if col!=k or shapes[(k,key)]!=1 or ids[key]!=1 or key not in valid:
                    continue
                stats['일대일 후보']+=1
                ch,cf=valid[key]
                if h and ch:
                    stats['양쪽 양수']+=1
                    if abs(h-ch)<.01:
                        stats['수치 차 0.01 미만']+=1
                if f and cf and f!=cf:
                    stats['층수 불일치']+=1
                if not h and ch:
                    stats['보완 후보']+=1
            print('A'+str(k),'중복키',sum(n>1 and idx==k for (idx,_),n in shapes.items()),'문자 일치',match[k],dict(stats))


if __name__=='__main__':
    audit()
