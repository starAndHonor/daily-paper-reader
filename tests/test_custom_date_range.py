from datetime import date, datetime, timezone
import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from date_range import resolve_date_range


def test_inclusive_leap_day_range():
    start, end, days, token = resolve_date_range('2024-02-28', '2024-03-01', today=date(2026, 12, 5))
    assert start == date(2024, 2, 28)
    assert end == date(2024, 3, 1)
    assert days == 3
    assert token == '20240228-20240301'


def test_same_day_and_empty():
    assert resolve_date_range('', '') is None
    assert resolve_date_range('2024-01-01', '2024-01-01')[2] == 1


@pytest.mark.parametrize('start,end', [
    ('2024-01-01', ''), ('', '2024-01-01'), ('2024-02-30', '2024-03-01'),
    ('20240101', '2024-01-02'), ('2024-1-01', '2024-01-02'),
    ('2024-01-02', '2024-01-01'), ('2024-01-01', '2025-01-01'),
    ('2026-12-05', '2026-12-06'),
])
def test_invalid_ranges(start, end):
    with pytest.raises(ValueError):
        resolve_date_range(start, end, today=date(2026, 12, 5))


def test_daily_cli_uses_requested_window(tmp_path, monkeypatch):
    import main
    import os
    import sys
    import json
    token = '20240228-20240301'
    filtered = tmp_path / 'archive' / token / 'filtered'
    filtered.mkdir(parents=True)
    (filtered / f'arxiv_papers_{token}.json').write_text(json.dumps({'papers': [], 'queries': []}))
    calls = []
    monkeypatch.setattr(main, 'ROOT_DIR', str(tmp_path))
    monkeypatch.setattr(main, 'run_step', lambda label, args, env=None: calls.append((label, args)))
    monkeypatch.setattr(main, 'should_skip_fetch', lambda: False)
    monkeypatch.setattr(sys, 'argv', ['main.py', '--start-date', '2024-02-28', '--end-date', '2024-03-01', '--fetch-days', '90'])
    monkeypatch.setenv('DPR_RUN_DATE', '')
    monkeypatch.setenv('DPR_SIDEBAR_DATE_LABEL', '')
    main.main()
    assert os.environ['DPR_RUN_DATE'] == token
    fetch = next(args for label, args in calls if 'Fetch' in label or 'fetch arxiv' in label.lower())
    assert fetch[fetch.index('--days') + 1] == '3'
    assert '--ignore-seen' in fetch


def test_long_range_cli_anchors_research_to_end_date(monkeypatch):
    import main
    import sys
    from unittest.mock import Mock
    import topic_research
    import subscription_plan
    runner = Mock()
    monkeypatch.setattr(topic_research, 'run_research', runner)
    monkeypatch.setattr(main, '_load_full_config', lambda: {})
    monkeypatch.setattr(subscription_plan, 'build_pipeline_inputs', lambda config: {'profiles': [{'tag': 'ZO'}]})
    monkeypatch.setattr(sys, 'argv', ['main.py', '--start-date', '2024-01-01', '--end-date', '2024-03-01'])
    monkeypatch.setenv('DPR_RUN_DATE', '')
    main.main()
    assert runner.call_args.args[3] == '2024-03-02'
    assert runner.call_args.kwargs['arxiv_days'] == 61


def test_local_dispatch_forwards_dates():
    from local_debug_server import build_command
    command = build_command('daily-now', 'daily-paper-reader.yml', {'start_date': '2024-01-01', 'end_date': '2024-01-02'})
    assert command[command.index('--start-date') + 1] == '2024-01-01'
    assert command[command.index('--end-date') + 1] == '2024-01-02'


@pytest.mark.parametrize('start,end,rolling,expected', [
    ('2024-02-28', '2024-03-01', '999', 'days=3'),
    ('2024-01-01', '2024-03-01', '10', 'days=61'),
    ('', '', '30', 'days=30'),
    ('2024-01-02', '2024-01-01', '10', None),
])
def test_actions_window_validation(tmp_path, start, end, rolling, expected):
    import os
    import subprocess
    import sys
    from pathlib import Path
    import yaml
    root = Path(__file__).resolve().parents[1]
    workflow = yaml.safe_load((root / '.github/workflows/daily-paper-reader.yml').read_text())
    step = next(s for s in workflow['jobs']['run']['steps'] if s.get('id') == 'window')
    script = step['run'].replace("python - <<'PY'", f"{sys.executable} - <<'PY'")
    output = tmp_path / 'output'
    env = {**os.environ, 'REQUESTED_START': start, 'REQUESTED_END': end, 'REQUESTED_DAYS': rolling, 'GITHUB_OUTPUT': str(output)}
    result = subprocess.run(['bash', '-e', '-c', script], cwd=root, env=env, capture_output=True, text=True)
    if expected is None:
        assert result.returncode != 0
    else:
        assert result.returncode == 0, result.stderr
        assert expected in output.read_text().splitlines()


@pytest.fixture
def range_fetcher(monkeypatch):
    # Other maintenance tests add src/maintain to sys.path, shadowing PyPI arxiv.
    # Isolate this fetcher's network dependency, including eager Python 3.11 annotations.
    import importlib.util
    from types import SimpleNamespace
    monkeypatch.setitem(sys.modules, 'arxiv', SimpleNamespace(Client=object))
    path = Path(__file__).resolve().parents[1] / 'src/maintain/fetchers/fetch_arxiv.py'
    spec = importlib.util.spec_from_file_location('date_range_fetcher_test', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_historical_fetch_preserves_ingestion_state(tmp_path, monkeypatch, range_fetcher):
    fetch_arxiv = range_fetcher
    monkeypatch.setenv('DPR_EXPLICIT_DATE_RANGE', '1')
    crawl = tmp_path / 'crawl.json'
    seen = tmp_path / 'seen.json'
    crawl.write_text('original crawl')
    seen.write_text('original seen')
    monkeypatch.setattr(fetch_arxiv, 'CRAWL_STATE_FILE', str(crawl))
    monkeypatch.setattr(fetch_arxiv, 'SEEN_IDS_FILE', str(seen))
    fetch_arxiv.save_last_crawl_at(datetime(2024, 1, 1, tzinfo=timezone.utc))
    fetch_arxiv.save_seen_state({'historical-paper'}, None)
    assert crawl.read_text() == 'original crawl'
    assert seen.read_text() == 'original seen'


@pytest.mark.parametrize('explicit', [False, True])
def test_direct_fallback_only_overrides_cursor_for_explicit_dates(tmp_path, monkeypatch, explicit, range_fetcher):
    fetcher = range_fetcher
    captured = []
    monkeypatch.setenv('DPR_RUN_DATE', '20240101-20240102')
    monkeypatch.setenv('DPR_EXPLICIT_DATE_RANGE', '1' if explicit else '')
    monkeypatch.setattr(fetcher, 'load_config', lambda: {})
    monkeypatch.setattr(fetcher, 'get_supabase_read_config', lambda config: {'enabled': False})
    cursor = datetime.now(timezone.utc)
    monkeypatch.setattr(fetcher, 'load_seen_state', lambda: ({'already-seen'}, cursor))
    monkeypatch.setattr(fetcher, 'CATEGORIES_TO_FETCH', ['cs'])
    from types import SimpleNamespace
    monkeypatch.setattr(fetcher, 'arxiv', SimpleNamespace(Client=lambda **kwargs: object()))
    monkeypatch.setattr(fetcher, 'fetch_category_in_windows', lambda **kwargs: captured.append(kwargs))
    monkeypatch.setattr(fetcher, 'save_last_crawl_at', lambda value: None)
    monkeypatch.setattr(fetcher, 'save_seen_state', lambda *args: None)
    fetcher.fetch_all_domains_metadata_robust(days=10, output_file=str(tmp_path / 'papers.json'))
    if explicit:
        assert captured[0]['seen_ids'] == set()
        assert captured[0]['windows'][0][0] == datetime(2024, 1, 1, tzinfo=timezone.utc)
    else:
        assert captured[0]['seen_ids'] == {'already-seen'}
        assert captured[0]['windows'][0][0] == cursor
