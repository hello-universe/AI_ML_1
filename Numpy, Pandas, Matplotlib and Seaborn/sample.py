def retrieveData(firstInfo, secondInfo):
    s = sorted(firstInfo)
    t = secondInfo
    if len(s) < len(t):
        return "-1"
    n = len(t)
    freq = [0] * 26
    for char in s:
        idx = ord(char) - ord('a')
        freq[idx] += 1

    for i in range(n+1):
        temp_freq = freq.copy()
        candidate = []
        valid = True
        for j in range(i):
            c = t[j]
            idx = ord(c) - ord('a')
            if temp_freq[idx] <= 0:
                valid = False
                break
            candidate.append(c)
            temp_freq[idx] -= 1
        if not valid:
            continue
        if i == n:
            rest = []
            for k in range(26):
                if temp_freq[k] > 0:
                    rest.append(chr(ord('a') + k) * temp_freq[k])
            rest = ''.join(rest)
            if rest:
                return ''.join(candidate) + rest
        else:
            for c_code in range(ord(t[i]) + 1, ord('z') + 1):
                c = chr(c_code)
                idx = ord(c) - ord('a')
                if temp_freq[idx] > 0:
                    new_candidate = candidate + [c]
                    new_freq = temp_freq.copy()
                    new_freq[idx] -= 1
                    rest = []
                    for k in range(26):
                        if new_freq[k] > 0:
                            rest.append(chr(ord('a') + k) * new_freq[k])
                    rest = ''.join(rest)
                    candidate_str = ''.join(new_candidate) + rest
                    if candidate_str > t:
                        return candidate_str
    return "-1"
