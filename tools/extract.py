"""Turn the raw WikiDump output (raw/dump/*.jsonl) into clean per-category JSON in data/.

    python tools/extract.py

Cleaning rules:
  * enum values "ECrabRarity::Epic=2" -> "Epic"
  * floats rounded to 6 significant digits (the game stores float32)
  * cosmetic references (FX, sounds, meshes, materials, montages, widgets, icons) dropped
  * references to other data assets / classes shortened to their asset name (e.g. DA_Projectile_AutoRifle)
"""
import json, os, re, collections

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
RAW = os.path.join(ROOT, 'raw', 'dump')
OUT = os.path.join(ROOT, 'data')

COSMETIC_KEY = re.compile(r'(FX|Sound|Montage|Mesh|Material|Mat$|Icon|UI$|UIToSpawn|CameraShake|DMI$|NC$|AC$|Anim|Decal|Light(?!ning)|Texture|Skin|Tint|Color|Socket|Widget|Mat\b|Materials)', re.I)
COSMETIC_CLASS = re.compile(r'^(NiagaraSystem|SoundCue|SoundWave|StaticMesh|SkeletalMesh|Material|MaterialInstanceConstant|AnimMontage|AnimSequence|Texture2D|WidgetBlueprintGeneratedClass|BlendSpace|ParticleSystem|SoundAttenuation|MaterialInstanceDynamic|PhysicsAsset|CurveLinearColor) ')
# gameplay keys that happen to match the cosmetic pattern ("BesTINTeractable", crab skin list)
KEEP_KEYS = {'bHasAnimatedIcon', 'BestInteractable', 'CrabSkins'}
ENUM = re.compile(r'^E[A-Za-z]+::([A-Za-z0-9_]+)=(-?\d+)$')


def rnd(x):
    if isinstance(x, float):
        if x == 0:
            return 0
        r = float('%.6g' % x)
        return int(r) if r == int(r) and abs(r) < 1e15 else r
    return x


def short_ref(s):
    # "CrabWeaponDA /Game/Blueprint/Weapon/X/DA_Weapon_X.DA_Weapon_X" -> "DA_Weapon_X"
    m = re.match(r'^[A-Za-z]+ (/[^ ]+)$', s)
    if not m:
        return s
    p = m.group(1)
    name = p.rsplit('.', 1)[-1].rsplit(':', 1)[-1]
    if name.endswith('_C') and name.startswith(('BP_', 'UI_')):
        name = name[:-2]
    return name


def clean(v, key=''):
    if isinstance(v, dict):
        if '$obj' in v:
            return clean(v['$obj'], key)
        if '$map' in v:
            return [[clean(a), clean(b)] for a, b in v['$map']]
        out = {}
        for k, x in v.items():
            if k == '$class':
                continue
            if COSMETIC_KEY.search(k) and k not in KEEP_KEYS:
                continue
            c = clean(x, k)
            if c is _DROP:
                continue
            out[k] = c
        return out
    if isinstance(v, list):
        items = [clean(x, key) for x in v]
        return [x for x in items if x is not _DROP]
    if isinstance(v, str):
        m = ENUM.match(v)
        if m:
            return m.group(1)
        if COSMETIC_CLASS.match(v):
            return _DROP
        if re.match(r'^[A-Za-z]+ /(Game|Script)/', v):
            return short_ref(v)
        return v
    return rnd(v)


_DROP = object()


def load(name):
    with open(os.path.join(RAW, name), encoding='utf-8') as f:
        return [json.loads(l) for l in f]


def main():
    os.makedirs(OUT, exist_ok=True)
    assets = load('assets.jsonl')
    native = load('native.jsonl')
    enums = load('enums.jsonl')

    by_class = collections.defaultdict(list)
    bp_by_super = collections.defaultdict(list)
    bp_index = {}
    for a in assets:
        if 'error' in a:
            continue
        path = a['path'].replace('/Game/', '')
        aid = path.rsplit('/', 1)[-1]
        rec = {'id': aid, 'path': path}
        if a.get('kind') == 'bp':
            sup = short_ref(a['super']) if a['super'] else ''
            rec['parent'] = sup.replace('Class ', '').split('.')[-1] if sup else ''
            rec.update(clean(a['data']))
            comps = clean(a.get('components') or {})
            if comps:
                rec['components'] = {k: v for k, v in comps.items() if v}
            bp_index[aid] = rec
            bp_by_super[rec['parent']].append(rec)
        else:
            cls = a['data']['$class'].split('.')[-1]
            rec['class'] = cls
            rec.update(clean(a['data']))
            by_class[cls].append(rec)

    # resolve BP ancestry to native class
    def native_root(rec, depth=0):
        p = rec.get('parent', '')
        if p in bp_index and depth < 10:
            return native_root(bp_index[p], depth + 1)
        return p
    for rec in bp_index.values():
        rec['native_class'] = native_root(rec)

    def dump(name, items, key='id'):
        items = sorted(items, key=lambda r: r.get(key, ''))
        with open(os.path.join(OUT, name + '.json'), 'w', encoding='utf-8') as f:
            json.dump(items, f, indent=1, ensure_ascii=False)
        print(f'{name}: {len(items)}')

    simple = {
        'perks': 'CrabPerkDA', 'weapon_mods': 'CrabWeaponModDA', 'ability_mods': 'CrabAbilityModDA',
        'melee_mods': 'CrabMeleeModDA', 'relics': 'CrabRelicDA', 'consumables': 'CrabConsumableDA',
        'weapons': 'CrabWeaponDA', 'abilities': 'CrabAbilityDA', 'melee_weapons': 'CrabMeleeDA',
        'projectiles': 'CrabProjectileDA', 'aoe': 'CrabAOEDA', 'biomes': 'CrabBiomeDA',
        'cosmetics': 'CrabCosmeticsDA', 'spawnables': 'CrabSpawnablesDA', 'curves': 'CurveFloat',
    }
    for name, cls in simple.items():
        dump(name, by_class.get(cls, []))
    actions = [r for c, lst in by_class.items() if c.endswith('ActionDA') for r in lst]
    dump('enemy_actions', actions)

    groups = collections.defaultdict(list)
    for rec in bp_index.values():
        nc = rec['native_class']
        g = {
            'CrabEnemyC': 'enemies', 'CrabBossC': 'enemies', 'CrabTargetDummyC': 'enemies',
            'CrabDamageArea': 'damage_areas', 'CrabDestructible': 'destructibles', 'CrabStrike': 'strikes',
            'CrabTotem': 'totems', 'CrabChest': 'chests', 'CrabPortal': 'portals', 'CrabSpawnPoint': 'spawn_points',
            'CrabBeam': 'beams', 'CrabTurret': 'turrets', 'CrabHarvestArea': 'harvest_areas',
            'CrabGauntlet': 'gauntlet', 'CrabShopPedestal': 'shop', 'CrabHealthPickup': 'overlap_pickups',
            'CrabBananaPickup': 'overlap_pickups', 'CrabCrystalPickup': 'overlap_pickups',
            'CrabPlayerC': 'player', 'CrabGI': 'game', 'CrabGM': 'game', 'CrabLM': 'game', 'CrabPC': 'game',
        }.get(nc, 'other_actors')
        groups[g].append(rec)
    for g, lst in groups.items():
        dump(g, lst)

    nat = []
    for n in native:
        rec = {'class': n['class'].split('.')[-1], 'parent': n.get('super', '').split('.')[-1]}
        rec.update(clean(n.get('data', {})))
        nat.append(rec)
    dump('native_defaults', nat, key='class')

    en = []
    for e in enums:
        vals = [[re.sub(r'^E[A-Za-z]+::', '', a), b] for a, b in e['values']]
        en.append({'enum': e['enum'].split('.')[-1], 'values': vals})
    dump('enums', en, key='enum')


if __name__ == '__main__':
    main()
