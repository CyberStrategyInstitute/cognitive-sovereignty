import copy
import hashlib
import json
import unittest
from tools.csf import ROOT,read_json,score
from tools.event_monitor import aggregate,slow_signals
from tools.readiness import assess


def object_hash(value):
    return hashlib.sha256(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()


class DecemberIntakeTests(unittest.TestCase):
    def setUp(self):
        self.receipt=read_json(ROOT/'research/intake/december-2026-receipt.json')
        self.events=read_json(ROOT/'research/intake/events.json')
        self.new=[e for e in self.events if e['id'] in self.receipt['added_event_ids']]

    def test_earlier_evidence_and_core_files_are_preserved(self):
        for path,expected in self.receipt['preserved_object_hashes'].items():
            records=read_json(ROOT/path)
            if path.endswith('events.json'):records=[r for r in records if r['id'] in self.receipt['preserved_event_ids']]
            elif path.endswith('register.json'):records=[r for r in records if r['id'] in self.receipt['preserved_signal_ids']]
            else:records=[r for r in records if r['source_id'] in self.receipt['preserved_source_ids']]
            self.assertEqual(expected,object_hash(records),path)
        for path,expected in self.receipt['preserved_file_hashes_utf8_lf'].items():
            self.assertEqual(expected,hashlib.sha256((ROOT/path).read_text(encoding='utf-8').encode()).hexdigest(),path)

    def test_all_ranked_items_are_scored_and_originals_match_raw(self):
        self.assertEqual(12,len(self.new))
        raw=read_json(ROOT/self.receipt['raw_path'])['paragraphs']
        for event in self.new:
            self.assertEqual('2026-12-06',event['assessment_date'])
            self.assertEqual('provisional',event['score_status'])
            self.assertEqual('CTSS-existing-v1',event['score_method'])
            self.assertIsInstance(score(event['inputs']),int)
            occurrence=event['occurrences'][0]
            self.assertEqual(raw[occurrence['paragraph_start']:occurrence['paragraph_end']+1],event['original_analysis'][0]['paragraphs'])
            self.assertTrue(all(event['input_reasons'].values()))
            self.assertIsNone(event['original_numeric_score'])

    def test_families_dates_and_gaps_do_not_create_independent_replications(self):
        week=next(r for r in aggregate(self.events) if r['week_end']=='2026-12-04')
        self.assertEqual(12,week['items']);self.assertEqual(10,week['evidence_families'])
        related=[e for e in self.new if e['evidence_family']=='ofcom-artificial-intimacy-2026']
        self.assertEqual(3,len(related))
        self.assertEqual(3,len({e['story_id'] for e in related}))
        self.assertEqual('earlier/background',next(e for e in self.new if e['id'].endswith('-07'))['intake_timing'])
        self.assertFalse(any(r['week_end']=='2026-12-04' for r in slow_signals(self.events)))
        report=(ROOT/'research/intake/reports/2026-12-04.md').read_text(encoding='utf-8')
        self.assertIn('Assessed 2026-12-06',report)
        self.assertNotIn('Backfilled November 7',report)

    def test_new_signal_locators_and_routes_resolve(self):
        records=read_json(ROOT/'research/intake/signals/register.json')
        added=[r for r in records if r['id'] in self.receipt['added_signal_ids']]
        self.assertEqual(66,len(added))
        self.assertGreaterEqual(len(records),283)
        raw=read_json(ROOT/self.receipt['raw_path'])['paragraphs']
        for row in added:
            self.assertEqual(raw[row['source_paragraph']]['text'],row['source_text'])
            self.assertTrue(row['related_event_ids']);self.assertTrue(row['related_control_ids'])
            self.assertIsNone(row['assigned_to'])
            self.assertNotEqual('closed',row['status'])

    def test_guidance_history_and_new_control_are_distinct_from_new_results(self):
        controls=read_json(ROOT/'resources/controls.json')
        revised=[c for c in controls if c.get('updated_on')=='2026-12-06']
        self.assertEqual(9,len(revised))
        archived=read_json(ROOT/'resources/catalog-history/pre-december-2026.json')
        prior={c['id']:c for c in archived['controls']}
        for control in revised:
            self.assertEqual(prior[control['id']]['implementation'],control['guidance_history'][-1]['implementation'])
            self.assertEqual(prior[control['id']]['test'],control['guidance_history'][-1]['test'])
            self.assertIn('research/012_influence_exposure_and_exit.md',control['research_notes'])
        self.assertEqual([],read_json(ROOT/'monitoring/readiness-assessments.json'))
        self.assertEqual(58,len(controls))

    def test_catalog_pin_preserves_old_denominator_and_new_check_stays_unknown(self):
        record=read_json(ROOT/'examples/unit-readiness.json')
        historical=assess(record)
        self.assertEqual(2,historical['domains'][-1]['profiles']['research-extension-v1']['declared'])
        self.assertEqual(10,historical['domains'][-1]['profiles']['research-extension-v1']['score'])
        current=copy.deepcopy(record)
        current['catalog_revision']='sha256-utf8-lf:'+hashlib.sha256((ROOT/'resources/controls.json').read_text(encoding='utf-8').encode()).hexdigest()
        profile=assess(current)['domains'][-1]['profiles']['research-extension-v1']
        self.assertEqual(3,profile['declared']);self.assertIsNone(profile['score']);self.assertEqual(1,profile['unknown'])
        current['catalog_revision']='unknown'
        with self.assertRaises(ValueError):assess(current)

    def test_readme_keeps_published_release_counts_separate(self):
        text=(ROOT/'README.md').read_text(encoding='utf-8')
        self.assertIn('12 research-linked controls added',text)
        self.assertIn('NEW:',text)
        self.assertIn('nine existing controls',text)
        self.assertIn('M-SEQg',text)
