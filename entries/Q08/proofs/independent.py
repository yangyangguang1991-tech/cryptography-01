"""Exact local check for CRY-01-Q08.
MIT License. Copyright (c) 2026 Yang-Guang Yang.
"""
from fractions import Fraction as F
import json


def require(ok):
    if not ok:
        raise ArithmeticError("Exact check failed")


from pathlib import Path
from copy import deepcopy
from importlib.util import module_from_spec, spec_from_file_location

base=Path(__file__).resolve().parents[1]/'repro'/'spectral'
spec=spec_from_file_location('sectors',base/'sectors.py')
program=module_from_spec(spec)
spec.loader.exec_module(program)
centers=program.library('nov19-d8-centers.py').TAILS
meta=json.loads((base/'seeds.json').read_bytes())['meta']
ranks=json.loads((base/'dec01b-strong-point.json').read_bytes())['positive_definite_block_ranks']
program.check_metadata(meta,ranks,centers)
require(len(meta)==24 and ranks[10]==ranks[11])
require(meta[10]['tail']==meta[11]['tail']==[2,1] and meta[11]['parity']==-1)
rejected=[]
for test in ('equal-rank duplicate','missing shape','incorrect column',
             'invalid letter','label outside template','long word',
             'boolean parity','incorrect template','wrong dimension','missing center'):
    data=deepcopy(meta)
    tails=list(centers)
    if test=='equal-rank duplicate':data[11]=deepcopy(data[10])
    if test=='missing shape':data.pop()
    if test=='incorrect column':data[2]['columns'][0][-1]=3
    if test=='invalid letter':data[0]['seeds'][0]=[['d',0]]
    if test=='label outside template':data[0]['seeds'][0]=[['b',4]]
    if test=='long word':data[0]['seeds'][0]=[['b',0]]*5
    if test=='boolean parity':data[0]['parity']=True
    if test=='incorrect template':data[0]['sizes'][0]=100
    if test=='wrong dimension':data[0]['dimension']+=1
    if test=='missing center':tails.pop()
    try:
        program.check_metadata(data,ranks,tails)
    except ValueError:
        rejected.append(test)
    else:
        raise ArithmeticError(test)
result=dict(original="accepted",sectors=len(meta),centers=len(centers),rejected=rejected)
print(json.dumps(result,indent=2,sort_keys=True))
