"""Validate a proposed P:Q update. No network, credentials or writes."""
import json
import sys
from datetime import datetime


def eligible(row):
    if len(row) < 21 or not str(row[0] or '').strip():
        return False
    try:
        datetime.strptime(str(row[19]), '%Y-%m-%d %H:%M')
    except ValueError:
        return False
    return (row[20] in ('Đã lên lịch', 'Chưa lên lịch')
            and (len(row) < 22 or not row[21])
            and row[17] != 'Từ chối')


def verdict(risk, complete):
    if risk == 'serious':
        return 'Chặn'
    if risk == 'material':
        return 'Cần sửa'
    if complete is True and risk in ('none', 'minor'):
        return 'Đạt'
    return 'Chờ kiểm'


def prepare(number, original, current, risk, complete, note):
    if type(number) is not int or number < 3 or original != current or not eligible(current):
        return None
    if not isinstance(note, str) or not note.strip() or len(note.splitlines()) != 1:
        return None
    status = verdict(risk, complete)
    before, comment = current[15:17]
    if before not in (None, '', 'Chờ kiểm', 'Đạt', 'Cần sửa', 'Chặn'):
        return None
    if before == 'Chặn' and status != 'Chặn':
        return None
    lines = [s for s in (comment or '').splitlines() if not s.startswith('[RN] ')]
    updated = '\n'.join(lines + ['[RN] ' + note.strip()])
    if len(updated) > 49000 or [before, comment] == [status, updated]:
        return None
    return {'range': f"'Lịch nội dung'!P{number}:Q{number}", 'values': [[status, updated]]}


if __name__ == '__main__':
    print(json.dumps(prepare(**json.load(sys.stdin)), ensure_ascii=False))
