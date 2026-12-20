from pack.src.job_file_packing_report import file_packing_report
from harness.kernel.testing import job_view

def test_normal_week():
    history = [
        {'entity': 'tue_1', 'kind': 'delivery', 'state': 'active', 'status': 'normal', 'rule_id': '1', 'policy_version': '1', 'at': '2026-01-06', 'actions': [], 'money': {}},
        {'entity': 'thu_2', 'kind': 'delivery', 'state': 'active', 'status': 'normal', 'rule_id': '2', 'policy_version': '1', 'at': '2026-01-08', 'actions': [], 'money': {}},
        {'entity': 'sat_3', 'kind': 'delivery', 'state': 'active', 'status': 'normal', 'rule_id': '3', 'policy_version': '1', 'at': '2026-01-10', 'actions': [], 'money': {}}
    ]
    v = job_view(history=history, params={'approval_limit': 30000}, templates={'packing_report_summary': 'Period: {period}, Summary: {summary}'}, period='2026-01-02')
    result = file_packing_report(v)
    assert 'Tue: 1 boxes' in result['summary']
    assert 'Thu: 1 boxes' in result['summary']
    assert 'Sat: 1 boxes' in result['summary']
    assert result['effects'][0]['effect'] == 'file_report'

def test_with_skips_pauses_cancels_swaps():
    history = [
        {'entity': 'tue_1', 'kind': 'delivery', 'state': 'active', 'status': 'normal', 'rule_id': '1', 'policy_version': '1', 'at': '2026-01-06', 'actions': [], 'money': {}},
        {'entity': 'tue_2', 'kind': 'delivery', 'state': 'active', 'status': 'skip', 'rule_id': '2', 'policy_version': '1', 'at': '2026-01-06', 'actions': ['skip_box'], 'money': {}},
        {'entity': 'thu_3', 'kind': 'delivery', 'state': 'active', 'status': 'pause', 'rule_id': '3', 'policy_version': '1', 'at': '2026-01-08', 'actions': ['pause_box'], 'money': {}},
        {'entity': 'thu_4', 'kind': 'delivery', 'state': 'active', 'status': 'cancel', 'rule_id': '4', 'policy_version': '1', 'at': '2026-01-08', 'actions': ['cancel_sub'], 'money': {}},
        {'entity': 'sat_5', 'kind': 'delivery', 'state': 'active', 'status': 'swap', 'rule_id': '5', 'policy_version': '1', 'at': '2026-01-10', 'actions': ['swap_meal'], 'money': {}}
    ]
    v = job_view(history=history, params={'approval_limit': 30000}, templates={'packing_report_summary': 'Period: {period}, Summary: {summary}'}, period='2026-01-02')
    result = file_packing_report(v)
    assert 'Tue: 1 boxes, 1 skips' in result['summary']
    assert 'Thu: 0 boxes, 0 skips, 1 pauses, 1 cancellations' in result['summary']
    assert 'Sat: 0 boxes, 0 skips, 0 pauses, 0 cancellations, 1 swaps' in result['summary']

def test_empty_history():
    v = job_view(history=[], params={'approval_limit': 30000}, templates={'packing_report_summary': 'Period: {period}, Summary: {summary}'}, period='2026-01-02')
    result = file_packing_report(v)
    assert 'Tue: 0 boxes' in result['summary']
    assert 'Thu: 0 boxes' in result['summary']
    assert 'Sat: 0 boxes' in result['summary']

def test_multiple_boxes_per_day():
    history = [
        {'entity': 'tue_1', 'kind': 'delivery', 'state': 'active', 'status': 'normal', 'rule_id': '1', 'policy_version': '1', 'at': '2026-01-06', 'actions': [], 'money': {}},
        {'entity': 'tue_2', 'kind': 'delivery', 'state': 'active', 'status': 'normal', 'rule_id': '2', 'policy_version': '1', 'at': '2026-01-06', 'actions': [], 'money': {}},
        {'entity': 'tue_3', 'kind': 'delivery', 'state': 'active', 'status': 'normal', 'rule_id': '3', 'policy_version': '1', 'at': '2026-01-06', 'actions': [], 'money': {}}
    ]
    v = job_view(history=history, params={'approval_limit': 30000}, templates={'packing_report_summary': 'Period: {period}, Summary: {summary}'}, period='2026-01-02')
    result = file_packing_report(v)
    assert 'Tue: 3 boxes' in result['summary']

def test_ignore_non_delivery_kinds():
    history = [
        {'entity': 'tue_1', 'kind': 'other', 'state': 'active', 'status': 'normal', 'rule_id': '1', 'policy_version': '1', 'at': '2026-01-06', 'actions': [], 'money': {}}
    ]
    v = job_view(history=history, params={'approval_limit': 30000}, templates={'packing_report_summary': 'Period: {period}, Summary: {summary}'}, period='2026-01-02')
    result = file_packing_report(v)
    assert 'Tue: 0 boxes' in result['summary']

def test_multiple_statuses_per_entity():
    history = [
        {'entity': 'tue_1', 'kind': 'delivery', 'state': 'active', 'status': 'normal', 'rule_id': '1', 'policy_version': '1', 'at': '2026-01-06', 'actions': [], 'money': {}},
        {'entity': 'tue_1', 'kind': 'delivery', 'state': 'active', 'status': 'skip', 'rule_id': '1', 'policy_version': '1', 'at': '2026-01-06', 'actions': ['skip_box'], 'money': {}}
    ]
    v = job_view(history=history, params={'approval_limit': 30000}, templates={'packing_report_summary': 'Period: {period}, Summary: {summary}'}, period='2026-01-02')
    result = file_packing_report(v)
    assert 'Tue: 1 boxes, 1 skips' in result['summary']

def test_period_in_summary():
    history = [
        {'entity': 'tue_1', 'kind': 'delivery', 'state': 'active', 'status': 'normal', 'rule_id': '1', 'policy_version': '1', 'at': '2026-01-06', 'actions': [], 'money': {}}
    ]
    v = job_view(history=history, params={'approval_limit': 30000}, templates={'packing_report_summary': 'Period: {period}, Summary: {summary}'}, period='2026-01-02')
    result = file_packing_report(v)
    assert 'Period: 2026-01-02' in result['effects'][0]['args']['body']

def test_no_money_movement():
    history = [
        {'entity': 'tue_1', 'kind': 'delivery', 'state': 'active', 'status': 'normal', 'rule_id': '1', 'policy_version': '1', 'at': '2026-01-06', 'actions': [], 'money': {}}
    ]
    v = job_view(history=history, params={'approval_limit': 30000}, templates={'packing_report_summary': 'Period: {period}, Summary: {summary}'}, period='2026-01-02')
    result = file_packing_report(v)
    for effect in result['effects']:
        assert effect['effect'] != 'refund'
        assert effect['effect'] != 'credit'