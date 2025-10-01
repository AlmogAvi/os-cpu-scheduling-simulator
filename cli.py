# cli entry point
#!/usr/bin/env python3
from __future__ import annotations
import argparse, sys
from src.models import parse_processes_string, load_processes_from_json
from src.algorithms import schedule_fcfs, schedule_rr, schedule_sjf, schedule_srtf, schedule_priority
from src.io_utils import export_csv
from src.plot import maybe_plot_gantt

def main():
    parser = argparse.ArgumentParser(description="CPU Scheduling Simulator (modular)")
    parser.add_argument("--algo", choices=["fcfs","rr","sjf","srtf","priority"], default="fcfs",
                        help="Scheduling algorithm")
    parser.add_argument("--quantum", type=int, default=2, help="Quantum for RR")
    parser.add_argument("--input", type=str, help="JSON path for processes")
    parser.add_argument("--processes", type=str,
                        help='Inline processes string, e.g. "P1:burst=5,at=0;P2:burst=3,at=1"')
    parser.add_argument("--plot", action="store_true", help="Show matplotlib Gantt chart")
    parser.add_argument("--export", type=str, help="Export results to CSV path")
    args = parser.parse_args()

    procs = []
    if args.input:
        procs = load_processes_from_json(args.input)
    if args.processes:
        procs += parse_processes_string(args.processes)
    if not procs:
        print("No processes provided. Use --input JSON or --processes inline string.", file=sys.stderr)
        sys.exit(1)

    if args.algo == "fcfs":
        res = schedule_fcfs(procs)
    elif args.algo == "rr":
        res = schedule_rr(procs, args.quantum)
    elif args.algo == "sjf":
        res = schedule_sjf(procs)
    elif args.algo == "srtf":
        res = schedule_srtf(procs)
    else:
        res = schedule_priority(procs)

    print(f"\n=== Gantt Timeline ({args.algo.upper()}) ===")
    for pid, s, f in res.gantt:
        print(f"{pid:>6}: {s} → {f}")
    print("\n=== Per-Process Metrics ===")
    header = ["PID","Arrival","Burst","Priority","Start","Completion","Turnaround","Waiting","Response"]
    print("{:>6} {:>7} {:>5} {:>8} {:>7} {:>10} {:>10} {:>8} {:>8}".format(*header))
    for pid, d in sorted(res.per_process.items()):
        print("{:>6} {:>7} {:>5} {:>8} {:>7} {:>10} {:>10.2f} {:>8.2f} {:>8.2f}".format(
            pid, d["arrival"], d["burst"], d["priority"], d["start"], d["completion"],
            d["turnaround"], d["waiting"], d["response"]
        ))
    print("\n=== Averages ===")
    for k, v in res.averages.items():
        print(f"{k:>16}: {v:.2f}")

    if args.export:
        export_csv(res, args.export)
        print(f"\n[Saved CSV] {args.export}")

    if args.plot:
        maybe_plot_gantt(res, title=f"{args.algo.upper()} Scheduling")

if __name__ == "__main__":
    main()
