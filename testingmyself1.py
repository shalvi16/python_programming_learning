scores = [2, 3, 6, 6, 5]

highest_sr = None
runner_up_sr = None

for s in scores:
    if highest_sr is None or s > highest_sr :
        highest_sr = s

for s in scores:
    if  runner_up_sr is None or (runner_up_sr < s and s < highest_sr):
        runner_up_sr = s

print(runner_up_sr)