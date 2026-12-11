# 생산 라인: 1초에 제품을 1개 만들고 그 결과를 공장(factory)에 보냅니다.
import json, os, random, signal, socket, sys, time
from urllib.request import Request, urlopen

VERSION = "v3"
INSPECT = True  # 검사 로봇 없음

LINE = os.environ.get("LINE_NAME", "line1")
FACTORY = os.environ.get("FACTORY_URL", "http://localhost:8000")

signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
print(f"{LINE} {VERSION} 설비 준비 중 (8초)", flush=True)
time.sleep(8)
print(f"{LINE} 가동 시작 → {FACTORY}", flush=True)

temp = 60.0
while True:
    temp = max(55, min(75, temp + random.uniform(-1.5, 1.5)))
    data = {
        "line": LINE,
        "pod": socket.gethostname(),
        "version": VERSION,
        "inspect": INSPECT,
        "bad": random.random() < 0.2,
        "temp": round(temp, 1),
    }
    try:
        urlopen(
            Request(
                FACTORY + "/api/report",
                json.dumps(data).encode(),
                {"Content-Type": "application/json"},
            ),
            timeout=2,
        ).close()
    except OSError as e:
        print("공장에 연결할 수 없음:", e, flush=True)
    time.sleep(1)
