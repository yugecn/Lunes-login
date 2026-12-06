"""随机保活排期：每个账号独立，在上次成功后 6~11 天内随机挑一个工作日的北京时间 9:00-17:59。
用法：
  python3 schedule.py due        输出到点（或本小时内到点）的账号及需等待秒数，如 "1:0 2:1260"
  python3 schedule.py done N     账号 N 成功后重新排期
  python3 schedule.py show       显示排期
"""
import json, random, sys, os
from datetime import datetime, timedelta, timezone

BJ = timezone(timedelta(hours=8))
FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "schedule.json")


def load():
    try:
        with open(FILE) as f:
            return json.load(f)
    except Exception:
        return {}


def save(d):
    with open(FILE, "w") as f:
        json.dump(d, f, indent=2, ensure_ascii=False)
        f.write("\n")


def pick_next(base):
    for _ in range(100):
        day = (base + timedelta(days=random.randint(6, 11))).date()
        if day.weekday() < 5:  # 周一到周五
            break
    t = datetime(day.year, day.month, day.day, random.randint(9, 17), random.randint(0, 59), random.randint(0, 59), tzinfo=BJ)
    return t.isoformat()


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "show"
    d = load()
    now = datetime.now(BJ)
    if cmd == "due":
        out = []
        for n in ("1", "2"):
            if n not in d:
                d[n] = pick_next(now - timedelta(days=6))
                save(d)
            t = datetime.fromisoformat(d[n])
            wait = (t - now).total_seconds()
            if wait <= 3300:  # 本小时内到点
                out.append(f"{n}:{max(0, int(wait))}")
        print(" ".join(out))
    elif cmd == "done":
        d[sys.argv[2]] = pick_next(now)
        save(d)
        print(f"账号 {sys.argv[2]} 下次: {d[sys.argv[2]]}")
    else:
        for n, t in sorted(d.items()):
            print(f"账号 {n}: {t}")


if __name__ == "__main__":
    main()
