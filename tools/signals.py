#!/usr/bin/env python3
"""
signals.py - what the journal knows about a system's signals, and where to
look for Power conflict zones.

Three modes:

  python tools/signals.py                  current system: signals logged
                                           since arrival, by kind
  python tools/signals.py --watch          same, then print new signals as
                                           they come in (Ctrl+C to stop)
  python tools/signals.py --system "Untup" the last visit to that system
  python tools/signals.py --find           acquisition systems near you where
                                           two or more Powers are past the
                                           conflict threshold (Spansh)

What reaches the journal (card 4.16 of Powerplay Missions.md):
  * Power conflict zones are Combat signals: they appear on their own,
    40-50 s after arrival, no FSS needed.
  * Only systems where Aisling Duval is present count: in Tricor (7 Dec,
    Aisling absent) the zones' kills and scans earned nothing.
  * Megaships reach the journal on their own, 5-10 s after arrival. They
    only move at the weekly Thursday tick (about 40 % of them each week).
  * Unidentified signal sources only get their type (Power emission,
    Power convoy, weapons fire...) once resolved in the FSS, one by one.
    A signal not resolved in the FSS is not in the journal.

--find keeps only systems where Aisling Duval is present. Options: --from SYSTEM (default: current), --radius LY (default 60),
--min 0.3 (conflict progress threshold, 30 %), --count 2 (Powers past it).
Spansh's figures lag the game: check its "updated" date.
"""

import argparse
import json
import os
import sys
import time
from datetime import datetime, timezone

from waypoint_route import (JOURNAL_DIR, dist, fetch_sphere, journal_files,
                            lookup, xyz)

POWER = "Aisling Duval"
# USS types worth a Nemesis stop for rival kills or bounties
HOT = {"PowerEmissions": "rival strays (card 4.4/4.13)",
       "PowerplayConvoyDistressSignal": "rival convoy (card 4.13)",
       "PowerConvoy": "rival convoy (card 4.13)",
       "PowerWeaponsFire": "rival ships fighting (card 4.13)",
       "WeaponsFire": "wanted pirates - bounties (card 4.5)"}


def ts(e):
    return datetime.strptime(e["timestamp"], "%Y-%m-%dT%H:%M:%SZ").replace(
        tzinfo=timezone.utc)


def events(folder, files=None):
    for path in files or journal_files(folder):
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                try:
                    yield json.loads(line)
                except ValueError:
                    continue


def kind_of(e):
    """(group, label) for an FSSSignalDiscovered event, or None."""
    name = e.get("SignalName", "")
    if "Warzone_Powerplay" in name:
        return "POWER CONFLICT ZONE", e.get("SignalName_Localised") or name
    if name.startswith("$Warzone") or e.get("SignalType") == "Combat":
        return "conflict zone (minor factions)", \
            e.get("SignalName_Localised") or name
    if e.get("SignalType") == "Megaship":
        return "megaships (scan the datalink)", name
    if e.get("SignalType") == "USS" or name.startswith("$USS"):
        raw = name.split(":")[0].strip("$; ").replace("USS_", "") or "MissionTarget"
        return "unidentified (resolved in FSS)", "%s|%s" % (
            raw, e.get("USSType_Localised") or raw)
    return None


class Visit:
    def __init__(self, jump):
        self.jump = jump
        self.system = jump["StarSystem"]
        self.signals = []          # (event, group, label)
        self.honk = None
        self.fss = False
        self.seen = set()          # signals are logged again on each FSS pass

    def add(self, e):
        ev = e["event"]
        if ev == "FSSDiscoveryScan":
            self.honk = e
        elif ev == "Music" and e.get("MusicTrack") == "SystemAndSurfaceScanner":
            self.fss = True
        elif ev == "FSSSignalDiscovered":
            key = tuple(sorted((k, str(v)) for k, v in e.items()
                               if k not in ("timestamp", "TimeRemaining")))
            if key in self.seen:
                return None
            self.seen.add(key)
            k = kind_of(e)
            if k:
                self.signals.append((e,) + k)
                return e, k
        return None


class Feed:
    """Journal events -> visits. The game sometimes writes the arrival
    system's signals in the same second as FSDJump but just before it, so
    signals are matched to systems by SystemAddress, not by line order."""

    def __init__(self):
        self.cur, self.early = None, []

    def push(self, e):
        """Returns ("visit", Visit) or ("signal", (event, kind)) or None."""
        ev = e.get("event")
        if ev in ("FSDJump", "Location", "CarrierJump"):
            self.cur = Visit(e)
            early, self.early = self.early, []
            for x in early:
                if x.get("SystemAddress") == e.get("SystemAddress"):
                    self.cur.add(x)
            return "visit", self.cur
        if ev == "FSSSignalDiscovered" and self.cur and                 e.get("SystemAddress") not in (None,
                                               self.cur.jump.get("SystemAddress")):
            self.early.append(e)        # belongs to the system being entered
            return None
        if self.cur:
            got = self.cur.add(e)
            if got:
                return "signal", got
        return None


def visits(folder, system=None):
    """Visits in journal order; with system, only that system's."""
    feed, out = Feed(), []
    for e in events(folder):
        got = feed.push(e)
        if got and got[0] == "visit":
            out.append(got[1])
    if system:
        out = [v for v in out if v.system.lower() == system.lower()]
    return out


def conflict_txt(jump):
    cp = sorted(jump.get("PowerplayConflictProgress") or [],
                key=lambda c: -c["ConflictProgress"])
    return ", ".join("%s %d %%" % (c["Power"], round(100 * c["ConflictProgress"]))
                     for c in cp)


def head(v):
    j = v.jump
    state = j.get("PowerplayState") or "-"
    state = "acquisition" if state == "Unoccupied" and \
        j.get("PowerplayConflictProgress") else state
    print("%s - %s, %s, security: %s, arrived %s UTC" % (
        v.system, state, j.get("ControllingPower") or "no controlling Power",
        (j.get("SystemSecurity_Localised") or "?"),
        j["timestamp"][5:16].replace("T", " ")))
    if j.get("PowerplayConflictProgress"):
        print("  Conflict progress: %s" % conflict_txt(j))
    print("  Honk: %s - FSS opened: %s" % ("yes" if v.honk else "no",
                                          "yes" if v.fss else "no"))


def show(v, now=None):
    head(v)
    groups = {}
    factions = {}
    for e, g, label in v.signals:
        groups.setdefault(g, {}).setdefault(label, 0)
        groups[g][label] += 1
        f = e.get("SpawningFaction_Localised") or e.get("SpawningFaction")
        if f and f != "$faction_none;":
            factions.setdefault(label, set()).add(f)
    if not groups:
        print("  No signal logged yet.")
    for g in ("POWER CONFLICT ZONE", "conflict zone (minor factions)",
              "megaships (scan the datalink)", "unidentified (resolved in FSS)"):
        if g not in groups:
            continue
        print("  %s:" % g)
        for label, n in sorted(groups[g].items(), key=lambda kv: -kv[1]):
            raw, _, loc = label.partition("|")
            note = HOT.get(raw, "")
            fac = ", ".join(sorted(factions.get(label, ())))
            print("    %2d x %s%s%s" % (n, loc or raw,
                                       "  <- " + note if note else "",
                                       "  [%s]" % fac if fac else ""))
    if "POWER CONFLICT ZONE" not in groups:
        age = ((now or datetime.now(timezone.utc)) - ts(v.jump)).total_seconds()
        if age < 60:
            print("  No Power conflict zone yet - they show 40-50 s after "
                  "arrival; %d s so far." % age)
        else:
            print("  No Power conflict zone in this system.")


def watch(folder):
    last_file, pos, cur = None, 0, None
    feed = Feed()
    hist = visits(folder)
    if hist:
        cur = hist[-1]
        feed.cur = cur
        show(cur)
    print("\nWatching the journal (Ctrl+C to stop)...")
    while True:
        files = journal_files(folder)
        if not files:
            time.sleep(3)
            continue
        if files[-1] != last_file:
            last_file = files[-1]
            pos = os.path.getsize(last_file) if cur and pos == 0 else 0
        with open(last_file, encoding="utf-8") as fh:
            fh.seek(pos)
            chunk = fh.read()
            pos = fh.tell()
        for line in chunk.splitlines():
            try:
                e = json.loads(line)
            except ValueError:
                continue
            got = feed.push(e)
            if not got:
                continue
            if got[0] == "visit":
                cur = got[1]
                print()
                head(cur)
                for ev, g, label in cur.signals:   # logged just before the jump
                    print("    %s  %s" % (ev["timestamp"][11:19], label.split("|")[-1]))
            else:
                ev, (g, label) = got[1]
                raw, _, loc = label.partition("|")
                mark = "*** " if g == "POWER CONFLICT ZONE" else \
                    "  M " if g.startswith("megaships") else \
                    "  > " if raw in HOT else "    "
                print("%s%s  %s%s" % (mark, e["timestamp"][11:19], loc or label,
                                     "  <- " + HOT[raw] if raw in HOT else ""))
        time.sleep(3)


def find(start, radius, minimum, count):
    centre = xyz(lookup(start))
    found = fetch_sphere(centre, radius,
                         {"power_state": {"value": ["Unoccupied"]}})
    now = datetime.now(timezone.utc)
    rows = []
    for s in found:
        cp = sorted(s.get("power_conflict_progress") or [],
                    key=lambda c: -c["progress"])
        over = [c for c in cp if c["progress"] >= minimum]
        if len(over) < count or not (s.get("population") or 0):
            continue
        # Aisling must be present, or nothing there counts for her
        # (Tricor, 7 Dec: zones full of Winters ships, not one merit)
        if POWER not in (s.get("power") or []) and                 POWER not in [c["power"] for c in cp]:
            continue
        rivals = [c for c in over if c["power"] != POWER]
        upd = s.get("updated_at") or ""
        try:
            age = (now - datetime.strptime(upd[:19], "%Y-%m-%dT%H:%M:%S")
                   .replace(tzinfo=timezone.utc)).days
        except ValueError:
            age = None
        rows.append((dist(centre, xyz(s)), s, cp, rivals, age))
    rows.sort(key=lambda r: r[0])
    print("Acquisition systems within %d ly of %s with %s present and %d+ "
          "Powers at %d %%+ (Spansh):" % (radius, start, POWER, count,
                                         round(minimum * 100)))
    if not rows:
        print("  none - try a larger --radius or a lower --min")
    for d, s, cp, rivals, age in rows:
        print("  %5.1f ly  %-30s %-8s %s%s" % (
            d, s["name"], s.get("security") or "?",
            ", ".join("%s %d %%" % (c["power"], round(100 * c["progress"]))
                      for c in cp if c["progress"] >= 0.05),
            "" if age is None else "  (updated %d d ago)" % age))
    print("\nOn arrival, wait about a minute and read the nav panel for "
          "\"Zone de conflit entre puissances\" (card 4.16).")


def main():
    if not sys.stdout.isatty() and hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)  # Git Bash
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--system", help="show the last visit to this system")
    ap.add_argument("--watch", action="store_true",
                    help="keep printing new signals as they are logged")
    ap.add_argument("--find", action="store_true",
                    help="list acquisition systems with 2+ Powers in conflict")
    ap.add_argument("--from", dest="start", help="--find centre system")
    ap.add_argument("--radius", type=float, default=60.0)
    ap.add_argument("--min", type=float, default=0.3)
    ap.add_argument("--count", type=int, default=2)
    ap.add_argument("--journal-dir", default=JOURNAL_DIR)
    args = ap.parse_args()

    if args.find:
        start = args.start
        if not start:
            hist = visits(args.journal_dir)
            if not hist:
                ap.error("no journal found: give --from")
            start = hist[-1].system
        find(start, args.radius, args.min, args.count)
        return
    if args.watch:
        try:
            watch(args.journal_dir)
        except KeyboardInterrupt:
            print()
        return
    hist = visits(args.journal_dir, args.system)
    if not hist:
        sys.exit("No visit found%s." % (" to " + args.system
                                        if args.system else ""))
    v = hist[-1]
    if args.system:
        # the visit with the most signals logged, if several on the last day
        same = [x for x in hist if x.jump["timestamp"][:10] ==
                v.jump["timestamp"][:10]]
        v = max(same, key=lambda x: len(x.signals))
        show(v, now=ts(v.jump).replace(year=9999))
    else:
        show(v)


if __name__ == "__main__":
    try:
        main()
    except OSError as exc:
        sys.exit(str(exc))
