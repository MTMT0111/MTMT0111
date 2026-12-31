"""Build the three-experiment reader from sibling checkouts, using only Python 3.10+."""

import argparse
import csv
import json
from pathlib import Path
from statistics import median
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FLEET = 'multi-robot-task-allocation'
FILTER = 'robot-sensor-fusion'
MAP = 'ros2-turtlebot3-autonomous-robot'


def records(path, fields):
    with path.open(encoding='utf8', newline='') as stream:
        return [{k: row[k] for k in fields.split()} for row in csv.DictReader(stream)]


def snapshot(path, count):
    mode, size, scale, pixels = path.read_bytes().split(b'\n', 3)
    w, h = map(int, size.split())
    if (mode != b'P5' or scale != b'255' or len(pixels) != w*h or
            set(pixels) - {0, 205, 254} or w*h - pixels.count(205) != count):
        raise ValueError(f'Invalid map or inconsistent known area at {path}')
    return [w, h, pixels.translate(bytes.maketrans(bytes([0, 205, 254]), b'#. ')).decode('ascii')]


def load_data(root=ROOT):
    fleet = records(root/FLEET/'docs/coordination.csv',
                    'seed policy elapsed_s saved_s min_body_gap_m min_wall_gap_m max_tracking_m '
                    'later_jobs R1_home_s R2_home_s R3_home_s')
    filters = records(root/FILTER/'docs/faults.csv',
                      'profile method route drop_start_s post_position_rmse_m final_position_error_m recovery_s')
    maps = records(root/MAP/'docs/live-pairs.csv',
                   'seed strategy planned_m measured_m net_known_m2 m2_per_m known_start known_mid known_end duration_s')
    if (len(fleet), len(filters), len(maps)) != (9, 480, 6):
        raise ValueError('Unexpected experiment sizes')
    for table, keys in [(fleet, ('seed', 'policy')), (maps, ('seed', 'strategy')),
                        (filters, ('profile', 'method', 'route', 'drop_start_s'))]:
        if len({tuple(row[k] for k in keys) for row in table}) != len(table):
            raise ValueError('Duplicate experiment row')
    for row in maps:
        folder = root/MAP/'experiments/field_logs/pairs'/row['seed']/row['strategy']
        row['grids'] = [snapshot(folder/f'stop{i}.pgm', int(row[key]))
                        for i, key in enumerate(('known_start', 'known_mid', 'known_end'))]
    return dict(fleet=fleet, filters=filters, maps=maps)


def build(data):
    data = json.dumps(data,
                      allow_nan=False, separators=(',', ':')).replace('<', r'\u003c')
    template = (HERE/'panel.html').read_text(encoding='utf8')
    return template.replace('__DATA__', data).encode('utf8')


def cover(data):
    """Three comparisons drawn from the same rows used in the interactive views."""
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" role="img" width="1200" height="394" '
           'viewBox="0 0 1200 394" font-family="Arial, sans-serif">',
           '<title>Three questions about mobile robots</title>',
           '<desc>Map gains, fleet completion times and recovery counts for faulty compass observations.</desc>']
    ink, slate, green, blue = '#12343e', '#45616e', '#007365', '#496393'

    def box(x, y, w, h, color, radius=0):
        svg.append(f'<rect x="{x}" y="{y}" width="{w:.2f}" height="{h}" rx="{radius}" fill="{color}"/>')

    def text(x, y, line, size=18, color=ink, bold=False, side='start'):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{side}" '
                   f'font-weight="{700 if bold else 400}">{line}</text>')

    box(0, 0, 1200, 394, '#f1f5f2', 16)
    box(0, 0, 1200, 70, ink)
    text(28, 45, 'Robotics notebook', 29, '#ffffff', True)
    text(1170, 43, 'ROS 2 HUMBLE   /   GAZEBO   /   PYTHON', 16, '#a2edda', True, 'end')
    maps = {(r['seed'], r['strategy']): float(r['m2_per_m']) for r in data['maps']}
    gain = median(maps[s, 'gain']-maps[s, 'distance'] for s in ('42', '314', '2026'))
    fleet = {r['policy']: float(r['elapsed_s']) for r in data['fleet'] if r['seed'] == '63'}
    counts = [sum(bool(r['recovery_s']) for r in data['filters']
                  if r['profile'] == 'early_burst' and r['method'] == method)
              for method in ('compass', 'confirmed')]
    panels = [
        ('01    EXPLORATION', 'Map gain per metre', f'+{gain:.2f} m²/m',
         'Median paired gain over 3 seeds', [str(s) for s in ('42', '314', '2026')],
         [(maps[s, 'distance'], maps[s, 'gain']) for s in ('42', '314', '2026')], 1.8,
         'Heading', 'Frontier'),
        ('02    COORDINATION', 'Fleet finish · layout 63', f"{fleet['barrier']-fleet['local']:.2f} s saved",
         'Three robots on the same paths', ['All stop', 'Local'],
         [(fleet['barrier'],), (fleet['local'],)], 100, 'Every step', 'At conflicts'),
        ('03    SENSOR FUSION', 'Sustained recovery', f'{counts[0]} → {counts[1]} of 12',
         'First three compass readings faulty', ['Raw', 'Confirm'],
         [(counts[0],), (counts[1],)], 12, 'Raw', '4 readings')]
    for i, (tag, name, metric, desc, labels, values, limit, first, second) in enumerate(panels):
        x = 26+394*i
        if i:
            box(x-20, 94, 1, 274, '#c9d8d6')
        text(x, 111, tag, 16, green, True)
        text(x, 148, name, 24, ink, True)
        text(x, 195, metric, 36, ink, True)
        text(x, 223, desc, 17, slate)
        for j, (label, row) in enumerate(zip(labels, values)):
            y = (263+30*j) if not i else (273+38*j)
            text(x, y+5, label, 17, slate)
            if not i:
                for k, v in enumerate(row):
                    box(x+75, y-9+10*k, v/limit*266, 7, (blue, green)[k], 2)
            else:
                box(x+81, y-9, 171, 14, '#dfe7e5', 3)
                box(x+81, y-9, row[0]/limit*171, 14, (blue, green)[j], 3)
                text(x+344, y+5, f'{row[0]:.2f} s' if i==1 else f'{row[0]}/12', 17, ink, True, 'end')
        for k, label in enumerate((first, second)):
            box(x+169*k, 353, 13, 13, (blue, green)[k], 3)
            text(x+20+169*k, 366, label, 16, slate)
    return '\n'.join(svg+['</svg>', '']).encode('utf8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--html', type=Path)
    args = parser.parse_args()
    data = load_data(args.root)
    page = build(data)
    visual = cover(data)
    preview = HERE/'cover.svg'
    if args.html:
        with args.html.open('xb') as f:
            f.write(page)
    archive = HERE/'robotics.zip'
    if args.check:
        if preview.read_bytes() != visual:
            raise SystemExit('The profile figure differs from its sources')
        with ZipFile(archive) as z:
            if z.namelist() != ['robotics.html'] or z.read('robotics.html') != page:
                raise SystemExit('The downloadable demo differs from its sources')
        print('Verified all 495 rows and 18 snapshots in the offline demo')
    elif not args.html:
        preview.write_bytes(visual)
        with ZipFile(archive, 'w') as z:
            z.writestr(ZipInfo('robotics.html'), page, compress_type=ZIP_DEFLATED, compresslevel=9)
