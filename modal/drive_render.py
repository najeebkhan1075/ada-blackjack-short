import subprocess, concurrent.futures, time, os, sys
MODAL="/home/hatch/workspace/mississippi-short/modal/.venv/bin/modal"
CWD="/home/hatch/workspace/ada-blackjack-short"
TOTAL=1808
start=int(sys.argv[1]) if len(sys.argv)>1 else 0
chunks=[(a,min(a+49,TOTAL-1)) for a in range(start,TOTAL,50)]
log=open(os.path.join(CWD,"modal/render-driver.log"),"a",buffering=1)
def run(c):
    a,b=c
    for attempt in range(1,7):
        log.write(f"{time.strftime('%H:%M:%S')} START {a}-{b} attempt {attempt}\n")
        p=subprocess.run([MODAL,"run","modal/modal_app.py::render_range","--a",str(a),"--b",str(b)],cwd=CWD,capture_output=True,text=True)
        out=p.stdout+p.stderr
        ok="FRAMES done" in out and f"range={a}-{b}" in out
        tail=[l for l in out.splitlines() if "FRAMES done" in l]
        log.write(f"{time.strftime('%H:%M:%S')} {'DONE' if ok else 'FAIL'} {a}-{b} rc={p.returncode} {tail}\n")
        if ok: return (a,b,True)
        log.write(out[-3000:]+"\n")
        time.sleep(15)
    return (a,b,False)
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
    results=list(ex.map(run,chunks))
log.write(f"ALL {results}\n")
print(results)
