from solution import *
import subprocess,sys

assert join_digits(1,5,7)==157
assert join_digits(0,0,9)==9
assert digit_product(1324)==24
assert digit_product(1000)==0
assert digit_product(-9999)==6561
assert convert_meters(0)==(0,0,0,0)
assert convert_meters(1609.344)[3]==1
assert triangle_area(3,4)==6
assert reverse_four(4512)==2154
assert reverse_four(1000)==1
assert reverse_four(-1200)==-21
for f,args in [(join_digits,(10,0,0)),(digit_product,(123,)),(triangle_area,(0,3)),(convert_meters,(-1,))]:
    try: f(*args)
    except ValueError: pass
    else: raise AssertionError('Expected validation failure')

cases=[(1, '1\n5\n7\n', '157\n'), (2, '1324\n', '24\n'), (3, '0\n', 'cm: 0\ndm: 0\nmm: 0\nmiles: 0\n'), (4, '3\n4\n', '6\n'), (5, '4512\n', '2154\n')]
for task,stdin,expected in cases:
    result=subprocess.run([sys.executable,'solution.py',str(task)],input=stdin,text=True,capture_output=True,encoding='utf-8')
    assert result.returncode==0,(task,result.stderr)
    assert result.stdout==expected,(task,result.stdout,expected)
print('PASS: functional checks and all '+str(len(cases))+' CLI scenarios')
