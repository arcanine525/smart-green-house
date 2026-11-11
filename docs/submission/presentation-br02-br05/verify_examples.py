"""Read-only reconciliation of presentation examples against raw and accepted exports.

Prints derived values/receipts; does not connect to a DB or modify the dataset.
"""
import argparse
import csv
from datetime import date, timedelta
from decimal import Decimal, localcontext
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SNAPSHOT_SHA = 'c19d385e7f4731a77e59ebfd763fd49e35e7ac4128d0aaf41b5717709cd75a68'
PUBLICATION = '4b08bd51c092465783304f887d766d47'


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def source_rows(raw, name, inventory, receipts):
    path = raw / name
    assert sha(path) == inventory[name]['sha256'], f'Raw checksum drift: {name}'
    receipts[name] = dict(sha256=sha(path), bytes=path.stat().st_size)
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return [{key.strip(): value.strip() for key, value in row.items() if key is not None}
                for row in csv.DictReader(stream)]


def source_day(value):
    serial = Decimal(value)
    assert serial == int(serial), 'Daily example must not silently truncate a fraction'
    return date(1899, 12, 30) + timedelta(days=int(serial))


def accepted_summary(path, receipts):
    raw = json.loads(path.read_text())
    result = raw.get('summary', raw)['data']
    assert result['context']['publication_id'] == PUBLICATION
    assert result['publication']['versions']['code_version'] == 'clickhouse-warehouse-v1'
    receipts[str(path.relative_to(ROOT))] = sha(path)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--raw', type=Path, required=True, help='Locked snapshot directory with manifest.json')
    args = parser.parse_args()
    manifest = json.loads((args.raw / 'manifest.json').read_text())
    assert manifest['archive']['sha256'] == SNAPSHOT_SHA
    inventory = {entry['path']: entry for entry in manifest['files']}
    sources, exports = {}, {}
    water = source_rows(args.raw, 'Automatoes/Resources.csv', inventory, sources)
    harvest = source_rows(args.raw, 'Digilog/Production.csv', inventory, sources)
    reference = source_rows(args.raw, 'Reference/Production.csv', inventory, sources)
    base = ROOT / 'project-submit/demo-videos/clickhouse'
    w = accepted_summary(base / 'br-02/downloads/water-Automatoes-2020-03-02_2020-03-03-summary.json', exports)
    h = accepted_summary(base / 'br-05/downloads/harvest-Digilog-2020-02-19_2020-02-19-summary.json', exports)
    with localcontext() as context:
        context.prec = 50
        days = [r for r in water if date(2020, 3, 2) <= source_day(r['%Time']) < date(2020, 3, 4)]
        assert len(water) == 166 and len(days) == 2
        irr = sum(Decimal(r['Irr']) for r in days)
        drain = sum(Decimal(r['Drain']) for r in days)
        ratio = drain * 100 / irr
        assert (irr, drain) == (Decimal(w['paired_irrigation_l_m2']), Decimal(w['paired_drain_l_m2']))
        assert ratio == Decimal(w['drain_fraction_pct'])
        outside = sum(Decimal(r['Drain']) * 100 / Decimal(r['Irr']) > Decimal(w['rule_profile']['max_drain_pct']) for r in days)
        assert outside == w['outside_rule_days'] == 1
        records = [r for r in harvest if source_day(r['%time']) == date(2020, 2, 19)]
        assert len(harvest) == 23 and len(records) == 1
        a, b = Decimal(records[0]['ProdA']), Decimal(records[0]['ProdB'])
        share_b = b * 100 / (a + b)
        assert (a, b, share_b) == (Decimal(h['paired_prod_a']), Decimal(h['paired_prod_b']), Decimal(h['class_b_share_pct']))
        assert h['accepted_records'] == 1 and h['completeness']['accepted_records'] == 23
        assert h['completeness']['snapshot_complete'] is True
        all_a = sum(Decimal(r['ProdA']) for r in harvest)
        all_b = sum(Decimal(r['ProdB']) for r in harvest)
        excluded = [r for r in reference if not date(2019, 12, 16) <= source_day(r['%time']) < date(2020, 5, 30)]
        assert len(reference) == 24 and len(excluded) == 1
        assert source_day(excluded[0]['%time']) == date(2019, 2, 14)
        assert Decimal(excluded[0]['ProdA']) == Decimal('0.32')
        fixture_water = Decimal(14) * 100 / Decimal(40)
        fixture_harvest = Decimal('0.2') * 100 / Decimal('3.2')
        assert fixture_water == 35 and fixture_harvest == Decimal('6.25')
        result = dict(status='passed',kind='raw_and_existing_export_reconciliation',
            snapshot_sha256=SNAPSHOT_SHA, publication=PUBLICATION,
            database_or_ui_rerun=False, source_receipts=sources, export_sha256=exports,
            br02=dict(compartment='Automatoes',start='2020-03-02',end_exclusive='2020-03-04',
                expected_days=2,paired_days=2,irrigation_l_m2=str(irr),drain_l_m2=str(drain),
                drain_fraction_pct=str(ratio),outside_rule_days=outside,
                rule_version=w['rule_version'],basis_status=w['basis_status']),
            br05=dict(compartment='Digilog',date='2020-02-19',a_kg_m2=str(a),b_kg_m2=str(b),
                share_b_pct=str(share_b),window_records=1,snapshot_records=23,
                snapshot_complete=True,rule_version=h['rule_version'],
                whole_cycle_a=str(all_a),whole_cycle_b=str(all_b),
                whole_cycle_share_b_pct=str(all_b*100/(all_a+all_b))),
            reference=dict(raw_records=24,in_cycle_records=23,outside_cycle_records=1,
                outside_date='2019-02-14',excluded_a_kg_m2='0.32',
                note='Raw date membership verified; frozen completeness behavior comes from code/accepted evidence'),
            synthetic_fixtures=dict(water_ratio_pct=str(fixture_water),harvest_share_b_pct=str(fixture_harvest)))
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__ == '__main__':
    main()
