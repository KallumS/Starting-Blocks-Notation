#!/usr/bin/env python3
"""Keeps the files this repository shares with Starting Blocks the same as there.

    python3 tools/sync_shared.py               # copy them in, as they are on its main
    python3 tools/sync_shared.py --ref BRANCH  # from another branch or commit
    python3 tools/sync_shared.py --news        # is there anything newer? changes nothing
    python3 tools/sync_shared.py --check       # has a copy been edited here? no network

They are edited in Starting Blocks and nowhere else (docs/decisions/0022).
shared.json has the list, the commit they came from and a checksum for each;
this writes it, except the list, which is kept by hand. tools/test.sh runs
--check. Needs Python 3, and git and the network for all but --check.
"""

import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(ROOT, 'shared.json')


def checksum(data):
    # Git on Windows may check text out with its own line endings, which is
    # not an edit.
    return hashlib.sha256(data.replace(b'\r\n', b'\n')).hexdigest()


def here(path):
    try:
        with open(os.path.join(ROOT, path), 'rb') as f:
            return f.read()
    except FileNotFoundError:
        return None


def edited(shared):
    """The shared files that are not as they were when they were copied in."""
    out = []
    for path, was in shared['files'].items():
        data = here(path)
        if data is None:
            out.append((path, 'missing'))
        elif checksum(data) != was:
            out.append((path, 'changed here'))
    return out


def say_edited(shared, wrong):
    for path, what in wrong:
        print('  %s: %s' % (path, what))
    print('These files belong to %s: make the change there, then run\n'
          '  python3 tools/sync_shared.py' % shared['from'])


def git(folder, *args):
    done = subprocess.run(['git', '-C', folder] + list(args),
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if done.returncode:
        sys.exit('git %s: %s' % (args[0], done.stderr.decode(errors='replace').strip()))
    return done.stdout


def fetch(shared, ref):
    """The commit `ref` is now, and the shared files as they are in it."""
    with tempfile.TemporaryDirectory() as tmp:
        git(tmp, 'init', '-q')
        git(tmp, 'fetch', '-q', '--depth', '1', shared['from'], ref)
        commit = git(tmp, 'rev-parse', 'FETCH_HEAD').decode().strip()
        return commit, {p: git(tmp, 'show', 'FETCH_HEAD:' + p) for p in shared['files']}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    what = ap.add_mutually_exclusive_group()
    what.add_argument('--check', action='store_true')
    what.add_argument('--news', action='store_true')
    ap.add_argument('--ref', default='main')
    args = ap.parse_args()

    with open(MANIFEST, encoding='utf-8') as f:
        shared = json.load(f)

    wrong = edited(shared)
    if args.check:
        if wrong:
            print('EDITED HERE')
            say_edited(shared, wrong)
            return 1
        print('%d files as in Starting Blocks %s' % (len(shared['files']), shared['commit'][:7]))
        return 0

    commit, files = fetch(shared, args.ref)
    new = [p for p, data in files.items() if checksum(data) != shared['files'][p]]
    if args.news:
        for path in new:
            print('  %s' % path)
        print('%d of %d shared files differ in Starting Blocks %s (%s); these are from %s'
              % (len(new), len(files), args.ref, commit[:7], shared['commit'][:7]))
        return 0

    # An edit made here would be lost without a word. One that has since been
    # made there too is no loss: that is how a change is meant to travel.
    lost = [(p, w) for p, w in wrong
            if w != 'missing' and checksum(here(p)) != checksum(files[p])]
    if lost:
        print('Nothing copied: these were edited here, and the copy would undo it.')
        say_edited(shared, lost)
        return 1

    for path, data in files.items():
        # Only what differs is written, so an unchanged file keeps its date.
        if here(path) is None or checksum(here(path)) != checksum(data):
            with open(os.path.join(ROOT, path), 'wb') as f:
                f.write(data)
            print('  %s' % path)
        shared['files'][path] = checksum(data)
    shared['commit'] = commit
    with open(MANIFEST, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(shared, f, indent=2)
        f.write('\n')
    print('Starting Blocks %s. Now run tools/test.sh.' % commit[:7])
    return 0


if __name__ == '__main__':
    sys.exit(main())
