"""GHCN-Daily, Seoul station KSM00047108, 1975. All days are calendar days."""
import calendar
from hashlib import sha256
from itertools import groupby
from urllib.request import urlopen

url = 'https://www.ncei.noaa.gov/pub/data/ghcn/daily/all/KSM00047108.dly'
with urlopen(url,timeout=45) as response:
    rows = [line for line in response.read().splitlines()
            if line[11:15]==b'1975' and line[17:21]==b'PRCP']
assert sha256(b'\n'.join(rows)).hexdigest()=='70cb57517dcfb2f3859c32d40883dd3a48b4428f5d5c608b0ad12cc9b7724dcf'
values = {}
for month,row in enumerate(rows,1):
    assert int(row[15:17])==month
    for j in range(calendar.monthrange(1975,month)[1]):
        values[month,j+1]=int(row[21+8*j:26+8*j])
assert list(values.values()).count(0)==238
assert list(values.values()).count(-9999)==121
assert sum(v>0 for v in values.values())==6


def bounds(replacement=None):
    series = list((values | (replacement or {})).values())
    return tuple(max(len(list(days)) for ok,days in groupby(series,condition) if ok)
                 for condition in (lambda x:x==0, lambda x:x<=0))


# The maximum run is monotone when any wet day is replaced by a dry day.
# All unknowns wet and all unknowns dry therefore attain the two endpoints.
assert bounds()==(15,164)
assert values[4,20]==values[12,4]==-9999
assert bounds({(4,20):1})==(15,96)
assert bounds({(12,4):0})==(20,164)
print('1975 PRCP rows',len(rows),'longest dry spell bounds',bounds())
