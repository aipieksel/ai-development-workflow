"""Parse Markdown checklist items for both development and quick-task records."""

import hashlib
import re


def unfenced_lines(markdown):
    """Yield physical line numbers and prose; blank out code fences and their content."""
    fence = None
    for number, line in enumerate(markdown.splitlines(), 1):
        marker = re.match(r'^\s*(`{3,}|~{3,})(.*)$', line)
        if fence is not None:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                fence = None
            yield number, ''
        elif marker:
            fence = marker[1]
            yield number, ''
        else:
            yield number, line


def checklist_rows(markdown):
    """Keep line numbers for audits; publication removes them from tool payloads."""
    items, seen, current = [], set(), None
    for number, line in unfenced_lines(markdown):
        match = re.match(r'^(\s*)(?:[-*+]|\d+[.)])\s+\[([ xX~!])\]\s+(.+?)\s*$', line)
        if match:
            label = match[3]
            explicit = re.match(r'^(R\d+)\b[\s:.-]*(.*)$', label)
            item_id = explicit[1] if explicit else 'item-' + hashlib.sha256(label.encode()).hexdigest()[:16]
            if item_id in seen:
                raise ValueError(f'Duplicate item ID {item_id}; give each item a unique stable R ID.')
            seen.add(item_id)
            current = {'id': item_id, 'text': label,
                       'status': {' ': 'pending', 'x': 'completed', '~': 'in_progress', '!': 'blocked'}[match[2].lower()],
                       'line': number}
            items.append(current)
        elif current and line.strip() and line[:1].isspace() and not re.match(r'^\s*(?:[-*+]|\d+[.)])\s', line):
            current['text'] += ' ' + line.strip()
        else:
            current = None
    if not items:
        raise ValueError('No checklist items found; refusing to publish an empty replacement.')
    return items


def parse_checklist(markdown):
    return [{key: item[key] for key in ('id', 'text', 'status')}
            for item in checklist_rows(markdown)]
