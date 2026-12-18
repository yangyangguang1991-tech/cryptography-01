"""Verify the moment witnesses and small transfer certificates in a clean copy."""
from pathlib import Path
from tempfile import TemporaryDirectory
from fractions import Fraction
import shutil, subprocess, sys, json
root = Path(__file__).resolve().parent
with TemporaryDirectory() as scratch:
    stage = Path(scratch)
    for folder in (root.parent.parent/'repro'/'sector-transfer', root):
        for file in folder.iterdir():
            if file.is_file():
                shutil.copyfile(file,stage/file.name)
    def run(name,*args):
        test = subprocess.run([sys.executable,'-B','-X','utf8','nov19-'+name+'.py',*args],
                              cwd=stage,stdout=subprocess.PIPE)
        test.check_returncode()
        print('PASS',name,*args,flush=True)
    run('K100-independent-check')
    for k, bound in ((48,564561),(256,556793),(4096,555702)):
        run('young-independent-verify',f'nov19-largeK-K{k}-gram-residual-certificate.json')
        record = json.loads((stage/f'nov19-young-independent-K{k}.json').read_text(encoding='utf8'))
        exact = Fraction(record['exact_bounds']['asymptotic_transfer'])
        if exact >= Fraction(bound,10**6):
            raise ArithmeticError(k)
        print('Transfer',k,exact,flush=True)
    run('completeness-check','4096')
    run('face-independent-verify')
    run('anticenter-independent-verify')
    print('All additional transfer tests passed.')
