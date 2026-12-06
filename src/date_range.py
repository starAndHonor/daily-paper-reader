"""Validate inclusive UTC publication-date windows shared by CLI and Actions."""
import re
from datetime import date


def resolve_date_range(start_date: str, end_date: str, *, today: date | None = None) -> tuple[date, date, int, str] | None:
    start_text = str(start_date or '').strip()
    end_text = str(end_date or '').strip()
    if not start_text and not end_text:
        return None
    if not start_text or not end_text:
        raise ValueError('开始日期和结束日期必须同时填写')
    if not all(re.fullmatch(r'\d{4}-\d{2}-\d{2}', text) for text in (start_text, end_text)):
        raise ValueError('日期格式必须为 YYYY-MM-DD')
    try:
        start, end = date.fromisoformat(start_text), date.fromisoformat(end_text)
    except ValueError as exc:
        raise ValueError('请输入有效的日历日期') from exc
    if end < start:
        raise ValueError('结束日期不能早于开始日期')
    if today is None:
        from datetime import datetime, timezone
        today = datetime.now(timezone.utc).date()
    if end > today:
        raise ValueError('结束日期不能晚于今天（UTC）')
    days = (end - start).days + 1
    if days > 365:
        raise ValueError('日期区间最多包含 365 天')
    return start, end, days, f'{start:%Y%m%d}-{end:%Y%m%d}'
