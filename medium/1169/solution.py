class Solution:
    def invalidTransactions(self, transactions: List[str]) -> List[str]:
        txs = defaultdict(list)
        for tx in transactions:
            tx = tx.split(',')
            name, time, amount, city = tx[0], tx[1], tx[2], tx[3]
            txs[name].append((name, int(time), amount, city, 0))

        invalids_txs = []
        for v in txs.values():
            v.sort(key=lambda x: x[1])
            for i, tx in enumerate(v):
                j = i + 1
                while j < len(v):

                    if abs(int(v[i][1]) - int(v[j][1])) > 60:
                        break
                    if v[i][3] == v[j][3]:
                        j += 1
                        continue
                    if v[i][4] == 0:
                        v[i] = (v[i][0], v[i][1], v[i][2], v[i][3], 1)
                        invalids_txs.append(v[i][0] + ',' + str(v[i][1]) + ',' + v[i][2] + ',' + v[i][3])
                    if v[j][4] == 0:
                        v[j] = (v[j][0], v[j][1], v[j][2], v[j][3], 1)
                        invalids_txs.append(v[j][0] + ',' + str(v[j][1]) + ',' + v[j][2] + ',' + v[j][3])
                    j += 1

                if v[i][4] == 0 and int(v[i][2]) > 1000:
                    v[i] = (v[i][0], v[i][1], v[i][2], v[i][3], 1)
                    invalids_txs.append(v[i][0] + ',' + str(v[i][1]) + ',' + v[i][2] + ',' + v[i][3])
        return invalids_txs
