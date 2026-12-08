#!/usr/bin/env python3
"""Проверка архива 3D-сканирования без агента. Только чтение, ничего не меняет.

Нужны: Python 3.9+, git, GitHub CLI (`gh auth login` под аккаунтом-владельцем).

    python tools/verify_archive.py                  # из папки клона 3d-scanning-archive
    python tools/verify_archive.py --private ПУТЬ   # плюс приватный архив (локальный клон)

Что проверяется:
  1. все ветки и теги из archive-index.json есть в форках и указывают на те же commit,
     включая защитные ветки (protective_branches), добавленные в архив;
  2. файлы Releases форков совпадают с docs/public-assets.json (имя, размер, SHA-256);
  3. файлы upstream-issues совпадают с index.json;
  4. с --private: реестр ссылок, Releases приватного архива и снимки страниц.
"""
import argparse
import csv
import hashlib
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

OWNER = 'ankelkoss'
PRIVATE_REPO = '3d-scanning-external-materials-private'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
problems = []


def bad(text):
    problems.append(text)
    print('  ОШИБКА:', text)


def load(*parts):
    with open(os.path.join(*parts), encoding='utf-8-sig') as f:
        return json.load(f)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def releases(repo):
    r = subprocess.run(['gh', 'api', '--paginate', f'repos/{OWNER}/{repo}/releases?per_page=100'],
                       capture_output=True)
    if r.returncode:
        raise RuntimeError(r.stderr.decode('utf-8', 'replace').strip())
    text, pos, out, dec = r.stdout.decode('utf-8').rstrip(), 0, [], json.JSONDecoder()
    while pos < len(text):
        page, pos = dec.raw_decode(text, pos)
        out += page
    return out


def check_refs(rec):
    name = rec['name']
    r = subprocess.run(['git', 'ls-remote', f'https://github.com/{OWNER}/{name}'], capture_output=True)
    if r.returncode:
        return [f'{name}: форк недоступен'], 0, 0
    remote = {}
    for line in r.stdout.decode('utf-8', 'replace').splitlines():
        sha, ref = line.split('\t', 1)
        remote[ref] = sha
    found, count = [], 0
    for kind, key in (('heads', 'upstream_branches'), ('tags', 'upstream_tags')):
        for item in rec.get(key) or []:
            count += 1
            ref = f"refs/{kind}/{item['name']}"
            want = (item.get('target') or {}).get('oid')
            if ref not in remote:
                found.append(f'{name}: нет ref {ref}')
            elif want and want not in (remote[ref], remote.get(ref + '^{}')):
                found.append(f'{name}: {ref} ожидался {want[:10]}, сейчас {remote[ref][:10]}')
    protective = rec.get('protective_branches') or []
    for item in protective:
        ref = f"refs/heads/{item['name']}"
        if remote.get(ref) != item['target']['oid']:
            found.append(f'{name}: защитная ветка {ref} пропала или изменилась')
    return found, count, len(protective)


def verify_public():
    index = load(ROOT, 'archive-index.json')
    repos = index['repositories'] + index.get('additional_repositories', [])
    print(f'1. Ветки и теги: {len(repos)} форков')
    total = guards = 0
    with ThreadPoolExecutor(8) as ex:
        for found, count, extra in ex.map(check_refs, repos):
            total += count
            guards += extra
            for text in found:
                bad(text)
    print(f'   проверено refs: {total}, защитных веток: {guards}')

    print('2. Файлы в Releases форков')
    expected = load(ROOT, 'docs', 'public-assets.json')
    count = size = 0
    for repo, assets in expected.items():
        actual = {(r['tag_name'], a['name']): a for r in releases(repo) for a in r['assets']}
        for item in assets:
            count += 1
            size += item['size']
            a = actual.get((item['tag'], item['name']))
            if not a:
                bad(f"{repo}: нет файла {item['tag']}/{item['name']}")
            elif a['size'] != item['size'] or a.get('digest') != item['digest']:
                bad(f"{repo}: изменился {item['tag']}/{item['name']}")
    print(f'   проверено файлов: {count}, байт: {size}')

    print('3. Снимок Issues и Pull Requests')
    folder = os.path.join(ROOT, 'upstream-issues')
    idx = load(folder, 'index.json')
    for rec in idx['repositories']:
        path_ = os.path.join(ROOT, rec['file'])
        if not os.path.exists(path_):
            bad(f"{rec['file']}: нет файла")
        elif os.path.getsize(path_) != rec['bytes'] or sha256_file(path_) != rec['sha256']:
            bad(f"{rec['file']}: размер или SHA-256 не совпадает с index.json")
    present = sum(f.endswith('.json.gz') for f in os.listdir(folder))
    if present != len(idx['repositories']):
        bad(f"upstream-issues: файлов {present}, в index.json {len(idx['repositories'])}")
    print(f"   проверено файлов: {len(idx['repositories'])}")


def verify_private(path):
    print('4. Приватный архив')
    links = load(path, 'source-links.json')
    items = links['items']
    transfers = load(path, 'transfers.json')['transfers']
    with open(os.path.join(path, 'source-links.csv'), encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    if len(rows) != len(items) or links['total_links'] != len(items):
        bad(f'реестр: CSV {len(rows)}, JSON {len(items)}, total_links {links["total_links"]}')
    by_key = {(r['project'], r['id']): r for r in rows}
    for item in items:
        row = by_key.get((item['project'], item['id']))
        if not row:
            bad(f"реестр: в CSV нет {item['project']} {item['id']}")
            continue
        for field in ('source_url', 'status', 'sha256', 'notes'):
            if (item.get(field) or '') != row[field]:
                bad(f"реестр: CSV и JSON расходятся, {item['id']} поле {field}")
        source = item.get('id_source_url') or item['source_url']
        if hashlib.sha256(source.encode('utf-8')).hexdigest()[:16] != item['id']:
            bad(f"реестр: id {item['id']} не соответствует ссылке")

    actual = {(r['tag_name'], a['name']): a for r in releases(PRIVATE_REPO) for a in r['assets']}
    parts = 0
    for t in transfers:
        if sum(p['size_bytes'] for p in t['parts']) != t['original_size_bytes']:
            bad(f"{t['original_path']}: сумма частей не равна размеру файла")
        for p in t['parts']:
            parts += 1
            a = actual.get((t['release_tag'], p['name']))
            if not a:
                bad(f"нет файла {t['release_tag']}/{p['name']}")
            elif a['size'] != p['size_bytes'] or a.get('digest') != 'sha256:' + p['sha256']:
                bad(f"изменился {t['release_tag']}/{p['name']}")
    manifests = sum(name.endswith('.manifest.json') for _, name in actual)
    print(f'   ссылок: {len(items)}, файлов: {len(transfers)}, частей: {parts}, '
          f'манифестов: {manifests}, всего assets: {len(actual)}')

    folder = os.path.join(path, 'metadata-snapshots')
    metas = [f for f in os.listdir(folder) if f.endswith('.metadata.json')]
    for name in metas:
        meta = load(folder, name)
        page = os.path.join(folder, meta['snapshot_filename'])
        if not os.path.exists(page):
            bad(f"снимок {meta['snapshot_filename']}: нет файла страницы")
        elif (os.path.getsize(page) != meta['snapshot_size_bytes']
              or sha256_file(page) != meta['snapshot_sha256']):
            bad(f"снимок {meta['snapshot_filename']}: не совпадает (клонируйте с -c core.autocrlf=false)")
    print(f'   снимков страниц: {len(metas)}')


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    ap = argparse.ArgumentParser(description='Проверка архива 3D-сканирования (только чтение)')
    ap.add_argument('--private', help='путь к клону приватного репозитория')
    ap.add_argument('--skip-public', action='store_true', help='проверить только приватный архив')
    args = ap.parse_args()
    if not args.skip_public:
        verify_public()
    if args.private:
        verify_private(args.private)
    print('\nИТОГ:', 'PASS' if not problems else f'FAIL, ошибок: {len(problems)}')
    sys.exit(1 if problems else 0)


if __name__ == '__main__':
    main()
