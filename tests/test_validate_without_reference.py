import json


def test_scan_only_row_is_experimental_and_anonymous(tmp_path):
    from ecu_studio.core import support
    from ecu_studio.core.showcase import generate_showcase
    from ecu_studio.tools import support_matrix as sm
    from ecu_studio.tools.validate_pair import main
    path = generate_showcase(str(tmp_path))
    renamed = path.with_name('Kunde_Mustermann_WVWZZZ1KZ6W000001.bin')
    path.rename(renamed)
    results = tmp_path / 'ergebnisse.json'
    assert main([str(renamed), '--family', 'Bosch MG1CS002', '--results', str(results)]) == 0
    result = json.loads(results.read_text(encoding='utf-8'))
    row = result['rows'][0]
    assert row['no_reference'] and row['found_2d'] > 0
    assert 'Mustermann' not in row['name'] and 'WVWZZZ' not in json.dumps(row)   # file name never stored
    catalog, measurements = sm.read_sources()
    new = sm.import_suite(catalog, result, label='scan', date='2026-11-29', roles={},
                          version=support.document()['reviewed_for'], commit='abc1234')
    assert 'Mustermann' not in json.dumps(new) and 'WVWZZZ' not in json.dumps(new)
    data = sm.build(catalog, sm.merge_measurements(measurements, new))
    mg1 = next(e for e in data['entries'] if e['id'] == new[0]['family_id'])
    assert 'MG1CS002' in mg1['match']
    assert mg1['status'] == 'experimental'      # never more than experimental without a reference
    assert mg1['capabilities']['definition_import']['status'] == 'untested'
