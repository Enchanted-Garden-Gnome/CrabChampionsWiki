"""Shared helpers for building the wiki: page names (slugs) and item categories."""
import json, os, re

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
DATA = os.path.join(ROOT, 'data')
DOCS = os.path.join(ROOT, 'docs')
RESEARCH = os.path.join(ROOT, 'research')

# category key -> (data file, name field, type field, list page slug, singular label)
ITEM_CATEGORIES = {
    'perks': ('perks', 'Name', 'PerkType', 'Perks', 'Perk'),
    'weapon_mods': ('weapon_mods', 'Name', 'WeaponModType', 'Weapon_Mods', 'Weapon Mod'),
    'ability_mods': ('ability_mods', 'Name', 'AbilityModType', 'Ability_Mods', 'Ability Mod'),
    'melee_mods': ('melee_mods', 'Name', 'MeleeModType', 'Melee_Mods', 'Melee Mod'),
    'relics': ('relics', 'Name', 'RelicType', 'Relics', 'Relic'),
    'consumables': ('consumables', 'Name', 'ConsumableType', 'Consumables', 'Consumable'),
    'weapons': ('weapons', 'Name', None, 'Weapons', 'Weapon'),
    'abilities': ('abilities', 'Name', None, 'Abilities', 'Ability'),
    'melee_weapons': ('melee_weapons', 'Name', None, 'Melee_Weapons', 'Melee Weapon'),
}


def slug(name):
    """'Ring Of Favoritism' -> 'Ring_Of_Favoritism' (page file is <slug>.md)."""
    s = re.sub(r"[’']", '', name)
    s = re.sub(r'[^A-Za-z0-9]+', '_', s).strip('_')
    return s


def load(name):
    with open(os.path.join(DATA, name + '.json'), encoding='utf-8') as f:
        return json.load(f)


def player_weapons():
    """Weapons the player can use (enemy guns and cosmetic weapons have no real name)."""
    return [w for w in load('weapons') if w.get('Name') and w['Name'] != 'Default Name']


def system_pages():
    """Hand-written page names (research/system_pages.json); generated pages must not reuse them."""
    with open(os.path.join(RESEARCH, 'system_pages.json'), encoding='utf-8') as f:
        return {p for lst in json.load(f).values() for p in lst}


def item_pages():
    """Every per-item page: list of dicts {cat, id, name, slug}. Name clashes get a category suffix."""
    rows = []
    for cat, (f, nf, tf, lp, label) in ITEM_CATEGORIES.items():
        items = player_weapons() if cat == 'weapons' else load(f)
        for it in items:
            rows.append({'cat': cat, 'id': it['id'], 'name': it.get(nf) or it['id'], 'label': label})
    counts = {}
    for r in rows:
        counts[slug(r['name'])] = counts.get(slug(r['name']), 0) + 1
    for r in rows:
        s = slug(r['name'])
        r['slug'] = s + '_' + slug(r['label']) if counts[s] > 1 or s in system_pages() else s
    return rows


def enemy_pages():
    rows = []
    seen = {}
    for e in load('enemies'):
        name = e.get('EnemyName') or e['id'].replace('BP_Enemy_', '').replace('_', ' ')
        s = slug(name)
        if s in system_pages():
            s = s + '_Enemy'
        if s in seen:
            s = slug(e['id'].replace('BP_', ''))
        seen[s] = True
        rows.append({'cat': 'enemies', 'id': e['id'], 'name': name, 'slug': s, 'label': 'Enemy'})
    return rows
