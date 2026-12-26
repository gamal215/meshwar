import json, sys
shots=json.load(open(sys.argv[1]))
tot=0; prev=None; issues=[]
for i,s in enumerate(shots):
    d=float(s["dur"]); tot+=d
    is_last = (i==len(shots)-1)
    if prev is not None and abs(d-prev)<0.01:
        issues.append(f"shot {i+1}: same duration as previous ({d}s)")
    if s.get("move")=="still" and not is_last:
        issues.append(f"shot {i+1}: static shot outside the ending")
    if s["src"].endswith(".mp4") and d>3.5:
        issues.append(f"shot {i+1}: AI clip kept {d}s (keep 2-3s)")
    prev=d
print(f"total {tot:.1f}s, {len(shots)} shots")
print("durations:", " ".join(f'{float(s["dur"]):g}' for s in shots))
print("issues:" if issues else "no rhythm/static issues")
for x in issues: print(" -", x)
