"""Structural stress tests. No model calls, real records or external packages."""
from collections import Counter
import re

# Synthetic documents, links and expected document IDs.
docs = {
    'A': 'capture twice compare payment reference',
    'B': 'provider timeout inspect request trace',
    'C': 'settlement discrepancy verify bank batch',
    'D': 'legacy capture twice settlement old refund instructions',
}
links = {'order7':'trace5', 'trace5':'B', 'order8':'batch4', 'batch4':'C'}
cases = [
    ('capture twice', 'A'), ('settlement discrepancy', 'C'),
    ('provider timeout', 'B'), ('card billed twice', 'A'),
    ('order7', 'B'), ('order8', 'C'), ('order0', None),
    ('old refund instructions', None), ('settlement timeout', None),
    ('unrelated message', None),
]
def tokens(s):
    return set(re.findall('[a-z0-9]+', s.lower()))

def retrieve(q, edges):
    if q in edges:
        target = edges.get(edges[q])
        return target if target in ('A','B','C') else None
    hits = {k:len(tokens(q) & tokens(v)) for k,v in docs.items() if k != 'D'}
    best = max(hits.values())
    return max(hits, key=hits.get) if best and list(hits.values()).count(best)==1 else None

def test_retrieval():
    for mode, edges in [('lexical', {}), ('links', links), ('stale', dict(links, trace5='A'))]:
        result = Counter()
        for q, expected in cases:
            answer = retrieve(q, edges)
            result['correct' if answer == expected else 'miss' if answer is None else 'wrong'] += 1
        print(mode, [result[k] for k in ('correct','miss','wrong')])
        assert sum(result.values()) == len(cases)

def test_lookup():
    # One tick per read. Second lookup is necessary only when order exists.
    # Parallel scheduling assumes spare capacity. Single snapshot, no timeouts.
    for mode in ('serial','parallel','conditional'):
        calls = ticks = 0
        outcomes = []
        for exists in [True]*6 + [False]*4:
            second = mode != 'conditional' or exists
            calls += 1 + int(second)
            ticks += 1 if mode == 'parallel' else 1 + int(second)
            outcomes.append('trace' if exists and second else 'review')
        assert outcomes == ['trace']*6 + ['review']*4
        print(mode, 'calls', calls, 'ticks', ticks)

if __name__ == '__main__':
    test_retrieval()
    test_lookup()
