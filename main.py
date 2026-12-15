import os
from bisect import bisect_left as lower_bound

name = os.listdir('/input')[0]
data = list(map(int, open('/input/' + name).read().split()))
pos = 1
answers = []
for _ in range(data[0]):
    n = data[pos]
    seq = data[pos + 1:pos + 1 + n]
    pos += n + 1
    tails = []
    for x in seq:
        j = lower_bound(tails, x)
        tails[j:j + 1] = [x]
    answers.append(str(len(tails)))
os.makedirs('/output', exist_ok=True)
open('/output/' + name[:-3] + '.out', 'w').write('\n'.join(answers) + '\n')
