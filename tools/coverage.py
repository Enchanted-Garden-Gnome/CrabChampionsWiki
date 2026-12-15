"""Is everything in the game data covered by the wiki?   python tools/coverage.py
Checks every gameplay enum value and every gameplay asset against the text of docs/."""
import glob, json, os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
load = lambda n: json.load(open(os.path.join(R, 'data', n + '.json'), encoding='utf-8'))
pages = {os.path.basename(p)[:-3]: open(p, encoding='utf-8').read() for p in glob.glob(os.path.join(R, 'docs', '*.md'))}
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
alltext = norm(' '.join(pages.values())); P = {k: norm(v) for k, v in pages.items()}
ENUMS = {'ECrabBlessing': 'Blessings', 'ECrabChallengeModifier': 'Challenge_Modifiers', 'ECrabDifficultyModifier': 'Difficulty_Modifiers',
 'ECrabIslandType': 'Islands', 'ECrabTotemType': 'Totems', 'ECrabContractType': 'Totems', 'ECrabEnhancementType': 'Enhancements', 'ECrabEnhanceableType': 'Enhancements',
 'ECrabLootPool': 'Loot', 'ECrabRarity': 'Rarity', 'ECrabRank': 'Ranks', 'ECrabEnemyBuff': 'Enemy_Buffs', 'ECrabEnemyCategory': 'Enemies', 'ECrabGauntletReward': 'Gauntlet',
 'ECrabGauntletType': 'Gauntlet', 'ECrabDamageType': 'Damage', 'ECrabDamageTagType': 'Damage', 'ECrabDamageHitType': 'Damage', 'ECrabDebuffType': 'Status_Effects',
 'ECrabFormationType': 'Shooting', 'ECrabFireMode': 'Shooting', 'ECrabShotDirType': 'Shooting', 'ECrabShotSpawnType': 'Shooting', 'ECrabLesserProjectileType': 'Projectiles',
 'ECrabChestType': 'Chests', 'ECrabCurrencyType': 'Shop', 'ECrabCrystalDropType': 'Crystals', 'ECrabTurretType': 'Turrets', 'ECrabBossPhase': 'Bosses', 'ECrabBiome': 'Biomes',
 'ECrabPickupTag': 'Loot', 'ECrabMatchState': 'Islands', 'ECrabHarvestAreaType': None, 'ECrabEnemyMovementType': None, 'ECrabConsumableType': 'Consumables', 'ECrabCosmeticType': 'Cosmetics'}
en = {e['enum']: [v[0] for v in e['values']] for e in load('enums')}
tot = miss = 0
print('ENUM VALUES (missing = not on its own page; * = nowhere in the wiki)')
for e, page in ENUMS.items():
    vals = [v for v in en[e] if v not in ('None', 'MAX', 'Last') and not v.endswith('_MAX')]
    m = []
    for v in vals:
        tot += 1; k = norm(v)
        if page and k in P[page]: continue
        if not page and k in alltext: continue
        miss += 1; m.append(v if k in alltext else v + '*')
    if m: print(f'  {e} -> {page}: {len(m)}/{len(vals)}: {", ".join(m)}')
print('ITEM TYPES without an item (cut content) not mentioned:')
for e, f, t in (('ECrabPerkType', 'perks', 'PerkType'), ('ECrabRelicType', 'relics', 'RelicType'), ('ECrabWeaponModType', 'weapon_mods', 'WeaponModType'), ('ECrabAbilityModType', 'ability_mods', 'AbilityModType'), ('ECrabMeleeModType', 'melee_mods', 'MeleeModType')):
    have = {x[t] for x in load(f)}; cut = [v for v in en[e] if v not in have and v != 'None' and not v.endswith('MAX')]
    print(f'  {e}: {len(have)} items, {len(cut)} cut: {", ".join(v if norm(v) in alltext else v + "*" for v in cut)}')
print('ASSETS not named anywhere:')
for f in ('damage_areas', 'strikes', 'beams', 'turrets', 'totems', 'chests', 'portals', 'destructibles', 'harvest_areas', 'gauntlet', 'shop', 'overlap_pickups', 'other_actors', 'aoe', 'enemy_actions', 'projectiles', 'biomes'):
    a = load(f); m = []
    for x in a:
        i = x['id']; s = re.sub(r'^(BP|DA)_([A-Za-z]+_)?', '', i)
        if norm(i) not in alltext and norm(s) not in alltext and norm(str(x.get('Name') or x.get('EnemyName') or '~')) not in alltext: m.append(i)
    tot += len(a); miss += len(m); print(f'  {f}: {len(a) - len(m)}/{len(a)} covered' + (': missing ' + ', '.join(m) if m else ''))
print(f'TOTAL {tot - miss}/{tot}')
