# gui.shared.gui_items.dossier.stats runtime API

- Module: gui.shared.gui_items.dossier.stats
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:24Z
- Symbols: 719
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.dossier.stats

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 130, 
  "attribute_names": [
    "ACHIEVEMENT_MODE", 
    "ACHIEVEMENT_SECTION", 
    "ACHIEVEMENT_SECTIONS_INDICES", 
    "ACHIEVEMENT_SECTIONS_ORDER", 
    "ARENA_BONUS_TYPE", 
    "AccountClanStatsBlock", 
    "AccountCompanyStatsBlock", 
    "AccountDossierStats", 
    "AccountEpicBattleStatsBlock", 
    "AccountEpicRandomStatsBlock", 
    "AccountFalloutStatsBlock", 
    "AccountFortBattlesStatsBlock", 
    "AccountFortSortiesStatsBlock", 
    "AccountHistoricalStatsBlock", 
    "AccountPrestigeStatsBlock", 
    "AccountRandomStatsBlock", 
    "AccountRankedStatsBlock", 
    "AccountRated7x7StatsBlock", 
    "AccountSTVehStatsBlock", 
    "AccountSeasonRated7x7StatsBlock", 
    "AccountTeam7x7StatsBlock", 
    "AccountTotalStatsBlock", 
    "BattleRoyaleAccountStatsBase", 
    "BattleRoyaleSoloBlock", 
    "BattleRoyaleSquadBlock", 
    "BattleRoyaleVehicleStats", 
    "ClanStatsBlock", 
    "ClubDossierStats", 
    "ClubGlobalStatsBlock", 
    "ClubMemberDossierStats", 
    "ClubTotalStats", 
    "CompanyStatsBlock", 
    "EpicBattleStatsBlock", 
    "EpicRandomStatsBlock", 
    "FalloutStatsBlock", 
    "FortBattlesInClanStatsBlock", 
    "FortBattlesStatsBlock", 
    "FortDossierStats", 
    "FortGlobalStatsBlock", 
    "FortRegionBattlesStats", 
    "FortRegionSortiesStats", 
    "FortSortiesInClanStatsBlock", 
    "FortSortiesStatsBlock", 
    "GlobalMapAbsoluteBlock", 
    "GlobalMapChampionBlock", 
    "GlobalMapCommon", 
    "GlobalMapMiddleBlock", 
    "GlobalMapTotalStatsBlock", 
    "GlobalStatsBlock", 
    "HistoricalStatsBlock", 
    "IItemsCache", 
    "IRankedBattlesController", 
    "OrderedDict", 
    "PrestigeVehiclesDossiersCut", 
    "RandomStatsBlock", 
    "RankedStatsBlock", 
    "Rated7x7Stats", 
    "SeasonRankedStatsBlock", 
    "SoftException", 
    "TankmanDossierStats", 
    "TankmanTotalStatsBlock", 
    "Team7x7StatsBlock", 
    "TotalAccountRanked10x10StatsBlock", 
    "TotalAccountRankedStatsBlock", 
    "TotalStatsBlock", 
    "UNAVAILABLE_MARKS_OF_MASTERY", 
    "VEHICLE_STATS", 
    "VehRanked10x10StatsBlock", 
    "VehRankedStatsBlock", 
    "VehicleDossierStats", 
    "_7X7_AVAILABLE_RANGE", 
    "_ACTION_SECTION", 
    "_AchievementsBlock", 
    "_BATTLE_SECTION", 
    "_Battle2StatsBlock", 
    "_BattleStatsBlock", 
    "_CommonBattleStatsBlock", 
    "_CommonStatsBlock", 
    "_DossierStats", 
    "_EPIC_SECTION", 
    "_FALLOUT_AVAILABLE_RANGE", 
    "_FalloutStatsBlock", 
    "_GlobalMapAccountStatsBlock", 
    "_GlobalMapStatsBlock", 
    "_MapStatsBlock", 
    "_MaxAvatarFalloutStatsBlock", 
    "_MaxFalloutStatsBlock", 
    "_MaxRandomStatsBlock", 
    "_MaxRandomVehicleStatsBlock", 
    "_MaxStatsBlock", 
    "_MaxVehicleStatsBlock", 
    "_NEAREST_ACHIEVEMENTS_COUNT", 
    "_RankedSeasonsStatsBlock", 
    "_SequenceAchieveFactory", 
    "_StatsBlock", 
    "_StatsBlockAbstract", 
    "_StatsMaxBlock", 
    "_StoredRankedSeasonsStatsBlock", 
    "_StoredVehRankedSeasonsStatsBlock", 
    "_TOP_ACHIEVEMENTS", 
    "_VehiclesStatsBlock", 
    "_logger", 
    "_nearestSortKey", 
    "absolute_import", 
    "collections", 
    "constants", 
    "decimal_round", 
    "defaultdict", 
    "dependency", 
    "division", 
    "getAchieveSection", 
    "getAchievementFactory", 
    "getAvailableNationsNames", 
    "getAvailableVehicleTypes", 
    "iteritems", 
    "itertools", 
    "itervalues", 
    "layouts", 
    "lmap", 
    "logging", 
    "makeAchievesStorageName", 
    "mark_of_mastery", 
    "namedtuple", 
    "nations", 
    "range", 
    "round_py2_style", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.shared.gui_items.dossier.stats.ACHIEVEMENT_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "EPIC_BATTLE", 
    "HISTORICAL", 
    "RANDOM", 
    "RANKED", 
    "RATED_7X7", 
    "TEAM_7X7"
  ], 
  "bases": []
}

### gui.shared.gui_items.dossier.stats.ACHIEVEMENT_SECTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTION", 
    "ALL", 
    "BATTLE", 
    "CLASS", 
    "EPIC", 
    "GROUP", 
    "MEMORIAL", 
    "SPECIAL"
  ], 
  "bases": []
}

### gui.shared.gui_items.dossier.stats.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.shared.gui_items.dossier.stats.AccountClanStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.ClanStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.AccountCompanyStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.CompanyStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_AccountDossierStats__itemsCache", 
    "getBattleRoyaleSoloStats", 
    "getBattleRoyaleSquadStats", 
    "getClanStats", 
    "getCompanyStats", 
    "getEpicBattleStats", 
    "getEpicRandomStats", 
    "getFalloutStats", 
    "getFortBattlesInClanStats", 
    "getFortBattlesStats", 
    "getFortSortiesInClanStats", 
    "getFortSortiesStats", 
    "getGlobalMapAbsoluteStats", 
    "getGlobalMapChampionStats", 
    "getGlobalMapMiddleStats", 
    "getGlobalMapStats", 
    "getGlobalStats", 
    "getHistoricalStats", 
    "getPrestigeStats", 
    "getRandomStats", 
    "getRanked10x10Stats", 
    "getRankedStats", 
    "getRated7x7Stats", 
    "getSeasonRanked15x15Stats", 
    "getSeasonRankedStats", 
    "getSeasonRated7x7Stats", 
    "getStatTrackersVehicleStatsBlock", 
    "getTeam7x7Stats", 
    "getTotalStats"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._DossierStats"
  ]
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getBattleRoyaleSoloStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getBattleRoyaleSquadStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1904, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getClanStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getCompanyStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getEpicBattleStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getEpicRandomStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getFalloutStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortBattlesInClanStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortBattlesStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortSortiesInClanStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortSortiesStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1851, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapAbsoluteStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapChampionStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapMiddleStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1814, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getHistoricalStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1839, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getPrestigeStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getRandomStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1827, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getRanked10x10Stats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1884, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getRankedStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getRated7x7Stats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getSeasonRanked15x15Stats

- Kind: method
- Signature: (self, seasonKey, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seasonKey", 
      "seasonID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getSeasonRankedStats

- Kind: method
- Signature: (self, seasonKey, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seasonKey", 
      "seasonID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getSeasonRated7x7Stats

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getStatTrackersVehicleStatsBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1912, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getTeam7x7Stats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1836, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountDossierStats.getTotalStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountEpicBattleStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getVehDossiersCut", 
    "_packVehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.AccountEpicBattleStatsBlock._getVehDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountEpicBattleStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 921, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountEpicBattleStatsBlock._packVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountEpicBattleStatsBlock", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "wins", 
      "markOfMastery", 
      "xp"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "0", 
      "", 
      "0"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 924, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountEpicRandomStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getVehDossiersCut", 
    "_packVehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock", 
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.AccountEpicRandomStatsBlock._getVehDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountEpicRandomStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountEpicRandomStatsBlock._packVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountEpicRandomStatsBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "wins", 
      "xp"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "FalloutVehiclesDossiersCut", 
    "_FalloutVehiclesDossiersCut", 
    "_getVehDossiersCut", 
    "_packVehicle", 
    "getAvgDamage", 
    "getAvgFrags", 
    "getBattlesStats", 
    "getConsumablesDamageDealt", 
    "getConsumablesFragsCount", 
    "getDamageEfficiency", 
    "getFragsEfficiency", 
    "getMarksOfMastery", 
    "getMaxDamage", 
    "getMaxFrags", 
    "getTotalDamageDelt", 
    "getTotalFragsCount", 
    "getTotalVehicles"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.FalloutStatsBlock", 
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxAvatarFalloutStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock._getVehDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock._packVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "wins", 
      "xp", 
      "winPoints"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "0", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getAvgDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getAvgFrags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getBattlesStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getConsumablesDamageDealt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getConsumablesFragsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2097, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getDamageEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getFragsEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getMarksOfMastery

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getMaxDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getMaxFrags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getTotalDamageDelt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getTotalFragsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getTotalVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getVehDossiersCut", 
    "_packVehicle", 
    "getMarksOfMastery"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock", 
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock._getVehDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock._packVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "wins", 
      "xp"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock.getMarksOfMastery

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getVehDossiersCut", 
    "_packVehicle", 
    "getMarksOfMastery"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock", 
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock._getVehDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock._packVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "wins", 
      "xp"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock.getMarksOfMastery

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getVehDossiersCut", 
    "_packVehicle", 
    "getMarksOfMastery"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.HistoricalStatsBlock", 
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock._getVehDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock._packVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "wins", 
      "xp"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock.getMarksOfMastery

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountPrestigeStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getVehDossiersCut", 
    "_packVehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.AccountPrestigeStatsBlock._getVehDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountPrestigeStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountPrestigeStatsBlock._packVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountPrestigeStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentLevel", 
      "remainingPoints"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountRandomStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getVehDossiersCut", 
    "_packVehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.RandomStatsBlock", 
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxRandomVehicleStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.AccountRandomStatsBlock._getVehDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountRandomStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountRandomStatsBlock._packVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountRandomStatsBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "wins", 
      "xp"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 820, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getSeasonsBlock", 
    "_packVehicle", 
    "getStepsCount", 
    "getStepsEfficiency", 
    "hasAchievedRank"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.RankedStatsBlock", 
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock._getSeasonsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock._packVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "wins", 
      "xp"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock.getStepsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock.getStepsEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock.hasAchievedRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getVehDossiersCut", 
    "_packVehicle", 
    "getBattlesStats", 
    "getMarksOfMastery"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.Rated7x7Stats", 
    "gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock._getVehDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock._packVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "wins", 
      "xp", 
      "originalXP", 
      "damage", 
      "damageAssistedRadio", 
      "damageAssistedTrack"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "0", 
      "0", 
      "0", 
      "0", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock.getBattlesStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2029, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock.getMarksOfMastery

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountSTVehStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_STVehStatsDossierCut", 
    "_getVehDossiersCut", 
    "_packVehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.AccountSTVehStatsBlock._getVehDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountSTVehStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountSTVehStatsBlock._packVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountSTVehStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "frags"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountSeasonRated7x7StatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getVehDossiersCut"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.AccountSeasonRated7x7StatsBlock._getVehDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountSeasonRated7x7StatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getVehDossiersCut", 
    "_packVehicle", 
    "getBattlesStats", 
    "getMarksOfMastery"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.Team7x7StatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock._getVehDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock._packVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "wins", 
      "xp", 
      "originalXP", 
      "damage", 
      "damageAssistedRadio", 
      "damageAssistedTrack"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "0", 
      "0", 
      "0", 
      "0", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock.getBattlesStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock.getMarksOfMastery

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getVehDossiersCut", 
    "_packVehicle", 
    "getVehicles"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.TotalStatsBlock", 
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock._getVehDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock._packVehicle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1194, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "_BattleRoyaleAccountStatsBase__getAvgValue", 
    "_BattleRoyaleAccountStatsBase__getSumByVehicles", 
    "_BattleRoyaleAccountStatsBase__initVehicles", 
    "_IS_SOLO", 
    "_PLACES_COUNT", 
    "_RANK_RANGES", 
    "getAchivedLevelSum", 
    "getAverageLevel", 
    "getAveragePosition", 
    "getAvgDamage", 
    "getAvgDamageReceived", 
    "getAvgFrags", 
    "getAvgXP", 
    "getBattlesCount", 
    "getBattlesStats", 
    "getDamageDealt", 
    "getDamageEfficiency", 
    "getDamageReceived", 
    "getDeathsCount", 
    "getDrawsCount", 
    "getFragsCount", 
    "getFragsEfficiency", 
    "getHitsCount", 
    "getHitsEfficiency", 
    "getLossesCount", 
    "getLossesEfficiency", 
    "getMaxDamage", 
    "getMaxDamageVehicle", 
    "getMaxFrags", 
    "getMaxFragsVehicle", 
    "getMaxXp", 
    "getMaxXpVehicle", 
    "getPlaceData", 
    "getPositionSum", 
    "getShotsCount", 
    "getSurvivalEfficiency", 
    "getSurvivedBattlesCount", 
    "getVehicle", 
    "getVehicles", 
    "getWinsCount", 
    "getWinsEfficiency", 
    "getXP", 
    "isSolo", 
    "placesCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase._BattleRoyaleAccountStatsBase__getAvgValue

- Kind: method
- Signature: (self, allOccurs, effectiveOccurs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "allOccurs", 
      "effectiveOccurs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase._BattleRoyaleAccountStatsBase__getSumByVehicles

- Kind: method
- Signature: (self, vehicleDataGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDataGetter"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase._BattleRoyaleAccountStatsBase__initVehicles

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 939, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getAchivedLevelSum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getAverageLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getAveragePosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getAvgDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1001, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getAvgDamageReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getAvgFrags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1004, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getAvgXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getBattlesStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1062, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getDamageDealt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 965, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getDamageEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getDamageReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 962, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getDeathsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getDrawsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1016, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getFragsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getFragsEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 995, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getHitsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 959, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getHitsEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 989, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getLossesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 968, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getLossesEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getMaxDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1029, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getMaxDamageVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getMaxFrags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getMaxFragsVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1050, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getMaxXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1019, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getMaxXpVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getPlaceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getPositionSum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 947, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getShotsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 956, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getSurvivalEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 992, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getSurvivedBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 942, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getWinsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getWinsEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 971, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.isSolo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1086, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.placesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase"
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleSoloBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_IS_SOLO", 
    "_PLACES_COUNT", 
    "_RANK_RANGES"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase"
  ]
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleSquadBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_IS_SOLO", 
    "_PLACES_COUNT", 
    "_RANK_RANGES"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase"
  ]
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "_BattleRoyaleVehicleStats__DAMAGE_DEALT", 
    "_BattleRoyaleVehicleStats__DAMAGE_RECEIVED", 
    "_BattleRoyaleVehicleStats__DIRECT_HITS", 
    "_BattleRoyaleVehicleStats__END_INDEX", 
    "_BattleRoyaleVehicleStats__FRAGS", 
    "_BattleRoyaleVehicleStats__MAX_DAMAGE_DEALT", 
    "_BattleRoyaleVehicleStats__MAX_FRAGS", 
    "_BattleRoyaleVehicleStats__MAX_XP", 
    "_BattleRoyaleVehicleStats__SHOTS", 
    "_BattleRoyaleVehicleStats__SURVIVED_BATTLES", 
    "_BattleRoyaleVehicleStats__XP", 
    "_BattleRoyaleVehicleStats__checkAndInitData", 
    "_getAvgValue", 
    "addDamageDealt", 
    "addDamageReceived", 
    "addDirectHits", 
    "addFrags", 
    "addShots", 
    "addSurvivedBattles", 
    "addXP", 
    "getAchivedLevelSum", 
    "getAverageLevel", 
    "getAveragePosition", 
    "getAvgDamage", 
    "getAvgDamageReceived", 
    "getAvgFrags", 
    "getAvgXP", 
    "getBattlesCount", 
    "getDamageDealt", 
    "getDamageEfficiency", 
    "getDamageReceived", 
    "getDeathsCount", 
    "getFragsCount", 
    "getFragsEfficiency", 
    "getHitsCount", 
    "getHitsEfficiency", 
    "getLossesCount", 
    "getMaxDamage", 
    "getMaxFrags", 
    "getMaxXp", 
    "getPositionSum", 
    "getShotsCount", 
    "getSurvivedBattlesCount", 
    "getWinsCount", 
    "getXP", 
    "incrementLevel", 
    "incrementPlace", 
    "levels", 
    "places", 
    "rawData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats._BattleRoyaleVehicleStats__checkAndInitData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats._getAvgValue

- Kind: method
- Signature: (self, allOccurs, effectiveOccurs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "allOccurs", 
      "effectiveOccurs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addDamageDealt

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addDamageReceived

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addDirectHits

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addFrags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addShots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addSurvivedBattles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addXP

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAchivedLevelSum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAverageLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAveragePosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAvgDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAvgDamageReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAvgFrags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAvgXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getDamageDealt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getDamageEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getDamageReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getDeathsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getFragsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getFragsEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getHitsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getHitsEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getLossesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getMaxDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getMaxFrags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getMaxXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getPositionSum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getShotsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getSurvivedBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getWinsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.incrementLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.incrementPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "place"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.levels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.places

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

### gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.rawData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats"
}

### gui.shared.gui_items.dossier.stats.ClanStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getStats2Block", 
    "_getStatsBlock", 
    "getBattlesCountBefore8_9", 
    "getBattlesCountBefore9_0", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3", 
    "getXpBefore8_9"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.ClanStatsBlock._getStats2Block

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClanStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClanStatsBlock._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClanStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClanStatsBlock.getBattlesCountBefore8_9

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClanStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClanStatsBlock.getBattlesCountBefore9_0

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClanStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClanStatsBlock.getBattlesCountVer2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClanStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClanStatsBlock.getBattlesCountVer3

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClanStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClanStatsBlock.getXpBefore8_9

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClanStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubDossierStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getGlobalStats", 
    "getTotalStats"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._DossierStats"
  ]
}

### gui.shared.gui_items.dossier.stats.ClubDossierStats.getGlobalStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubDossierStats.getTotalStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubGlobalStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getStatsBlock", 
    "getCreationTime", 
    "getLastBattleTime"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.ClubGlobalStatsBlock._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubGlobalStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubGlobalStatsBlock.getCreationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubGlobalStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubGlobalStatsBlock.getLastBattleTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubGlobalStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 767, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubMemberDossierStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRated7x7Stats"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._DossierStats"
  ]
}

### gui.shared.gui_items.dossier.stats.ClubMemberDossierStats.getRated7x7Stats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubMemberDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubTotalStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_getAcceptableAchieves", 
    "_getMapDossiersCut", 
    "_getStatsBlock", 
    "_getVehDossiersCut", 
    "_packMap", 
    "_packVehicle", 
    "getAttackDamageEfficiency", 
    "getBattlesCountInAttack", 
    "getBattlesCountInDefence", 
    "getCapturePoints", 
    "getDamageDealt", 
    "getDamageDealtInAttack", 
    "getDamageDealtInDefence", 
    "getDamageEfficiency", 
    "getDamageReceived", 
    "getDefenceDamageEfficiency", 
    "getDroppedCapturePoints", 
    "getKilledLostVehiclesRatio", 
    "getKilledVehiclesCount", 
    "getLostVehiclesCount"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._MapStatsBlock", 
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock", 
    "gui.shared.gui_items.dossier.stats._AchievementsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.ClubTotalStats._getAcceptableAchieves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubTotalStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1797, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubTotalStats._getMapDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubTotalStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubTotalStats._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubTotalStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubTotalStats._getVehDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubTotalStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubTotalStats._packMap

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubTotalStats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "wins"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubTotalStats._packVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubTotalStats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "xp"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubTotalStats.getAttackDamageEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubTotalStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubTotalStats.getBattlesCountInAttack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubTotalStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubTotalStats.getBattlesCountInDefence

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubTotalStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1767, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubTotalStats.getCapturePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubTotalStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubTotalStats.getDamageDealt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubTotalStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubTotalStats.getDamageDealtInAttack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubTotalStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubTotalStats.getDamageDealtInDefence

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubTotalStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubTotalStats.getDamageEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubTotalStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubTotalStats.getDamageReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubTotalStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubTotalStats.getDefenceDamageEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubTotalStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubTotalStats.getDroppedCapturePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubTotalStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1752, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubTotalStats.getKilledLostVehiclesRatio

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubTotalStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubTotalStats.getKilledVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubTotalStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.ClubTotalStats.getLostVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.ClubTotalStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.CompanyStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getStats2Block", 
    "_getStatsBlock", 
    "getBattlesCountBefore8_9", 
    "getBattlesCountBefore9_0", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3", 
    "getXpBefore8_9"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.CompanyStatsBlock._getStats2Block

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.CompanyStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.CompanyStatsBlock._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.CompanyStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.CompanyStatsBlock.getBattlesCountBefore8_9

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.CompanyStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.CompanyStatsBlock.getBattlesCountBefore9_0

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.CompanyStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.CompanyStatsBlock.getBattlesCountVer2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.CompanyStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.CompanyStatsBlock.getBattlesCountVer3

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.CompanyStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.CompanyStatsBlock.getXpBefore8_9

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.CompanyStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getAcceptableAchieves", 
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock", 
    "getBattlesCountBefore8_8", 
    "getBattlesCountBefore9_0", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3", 
    "getXpBefore8_8"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxStatsBlock", 
    "gui.shared.gui_items.dossier.stats._AchievementsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock._getAcceptableAchieves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 910, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock._getStats2Block

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 904, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 901, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock._getStatsMaxBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 907, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock.getBattlesCountBefore8_8

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock.getBattlesCountBefore9_0

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 898, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock.getBattlesCountVer2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 886, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock.getBattlesCountVer3

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 889, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock.getXpBefore8_8

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 892, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getAcceptableAchieves", 
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock", 
    "getBattlesCountBefore8_8", 
    "getBattlesCountBefore9_0", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3", 
    "getXpBefore8_8"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxStatsBlock", 
    "gui.shared.gui_items.dossier.stats._AchievementsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock._getAcceptableAchieves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 858, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock._getStats2Block

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 852, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock._getStatsMaxBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock.getBattlesCountBefore8_8

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock.getBattlesCountBefore9_0

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock.getBattlesCountVer2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock.getBattlesCountVer3

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock.getXpBefore8_8

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FalloutStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._FalloutStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxFalloutStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.FalloutStatsBlock._getStats2Block

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FalloutStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FalloutStatsBlock._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FalloutStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2062, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FalloutStatsBlock._getStatsMaxBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FalloutStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2068, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FalloutStatsBlock.getBattlesCountVer2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2056, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FalloutStatsBlock.getBattlesCountVer3

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortBattlesInClanStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.FortBattlesInClanStatsBlock._getStats2Block

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortBattlesInClanStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortBattlesInClanStatsBlock._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortBattlesInClanStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortBattlesInClanStatsBlock._getStatsMaxBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortBattlesInClanStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock._getStats2Block

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock._getStatsMaxBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock.getBattlesCountVer2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock.getBattlesCountVer3

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortDossierStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBattlesStats", 
    "getGlobalStats", 
    "getSortiesStats"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._DossierStats"
  ]
}

### gui.shared.gui_items.dossier.stats.FortDossierStats.getBattlesStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortDossierStats.getGlobalStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1995, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortDossierStats.getSortiesStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2001, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortGlobalStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getStatsBlock", 
    "getCreationTime", 
    "getProduction"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.FortGlobalStatsBlock._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortGlobalStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 756, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortGlobalStatsBlock.getCreationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortGlobalStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortGlobalStatsBlock.getProduction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortGlobalStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_getStatsBlock", 
    "getAttackCount", 
    "getCaptureEnemyBuildingTotalCount", 
    "getCombatCount", 
    "getCombatLosses", 
    "getCombatWins", 
    "getCombatWinsEfficiency", 
    "getDefenceCount", 
    "getEnemyBaseCaptureCount", 
    "getEnemyBaseCaptureCountInAttack", 
    "getLossOwnBuildingTotalCount", 
    "getLossesCount", 
    "getOwnBaseLossCount", 
    "getOwnBaseLossCountInDefence", 
    "getProfitFactor", 
    "getResourceCaptureCount", 
    "getResourceLossCount", 
    "getSuccessAttackCount", 
    "getSuccessDefenceCount", 
    "getWinsCount", 
    "getWinsEfficiency"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._CommonStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getAttackCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getCaptureEnemyBuildingTotalCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getCombatCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getCombatLosses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getCombatWins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getCombatWinsEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getDefenceCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getEnemyBaseCaptureCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getEnemyBaseCaptureCountInAttack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getLossOwnBuildingTotalCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getLossesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getOwnBaseLossCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getOwnBaseLossCountInDefence

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getProfitFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getResourceCaptureCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getResourceLossCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getSuccessAttackCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getSuccessDefenceCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getWinsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getWinsEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionBattlesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionSortiesStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getStatsBlock", 
    "getAbsoluteBattlesCount", 
    "getAvgLoot", 
    "getChampionBattlesCount", 
    "getLoot", 
    "getLootInAbsolute", 
    "getLootInChampion", 
    "getLootInMiddle", 
    "getMiddleBattlesCount"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.FortRegionSortiesStats._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionSortiesStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1700, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getAbsoluteBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionSortiesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1682, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getAvgLoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionSortiesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getChampionBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionSortiesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getLoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionSortiesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getLootInAbsolute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionSortiesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getLootInChampion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionSortiesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getLootInMiddle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionSortiesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1685, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getMiddleBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortRegionSortiesStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortSortiesInClanStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.FortSortiesInClanStatsBlock._getStats2Block

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortSortiesInClanStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortSortiesInClanStatsBlock._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortSortiesInClanStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortSortiesInClanStatsBlock._getStatsMaxBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortSortiesInClanStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock._getStats2Block

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock._getStatsMaxBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock.getBattlesCountVer2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock.getBattlesCountVer3

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._GlobalMapAccountStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock._getStats2Block

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock._getStatsMaxBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._GlobalMapAccountStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock._getStats2Block

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock._getStatsMaxBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.GlobalMapCommon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getAcceptableAchieves", 
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.GlobalMapCommon._getAcceptableAchieves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.GlobalMapCommon._getStats2Block

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapCommon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.GlobalMapCommon._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapCommon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.GlobalMapCommon._getStatsMaxBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapCommon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._GlobalMapAccountStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock._getStats2Block

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock._getStatsMaxBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.GlobalMapTotalStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getVehDossiersCut", 
    "_packVehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.TotalStatsBlock", 
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.GlobalMapTotalStatsBlock._getVehDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapTotalStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.GlobalMapTotalStatsBlock._packVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalMapTotalStatsBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "wins", 
      "xp"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "0", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.GlobalStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getStatsBlock", 
    "getBattleLifeTime", 
    "getCreationTime", 
    "getLastBattleTime", 
    "getMileage", 
    "getTreesCut"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.GlobalStatsBlock._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.GlobalStatsBlock.getBattleLifeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.GlobalStatsBlock.getCreationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.GlobalStatsBlock.getLastBattleTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.GlobalStatsBlock.getMileage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.GlobalStatsBlock.getTreesCut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.GlobalStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.HistoricalStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getAcceptableAchieves", 
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxStatsBlock", 
    "gui.shared.gui_items.dossier.stats._AchievementsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.HistoricalStatsBlock._getAcceptableAchieves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.HistoricalStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.HistoricalStatsBlock._getStats2Block

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.HistoricalStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.HistoricalStatsBlock._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.HistoricalStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.HistoricalStatsBlock._getStatsMaxBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.HistoricalStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.HistoricalStatsBlock.getBattlesCountVer2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.HistoricalStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.HistoricalStatsBlock.getBattlesCountVer3

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.HistoricalStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.gui_items.dossier.stats.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.stats.IItemsCache"
}

### gui.shared.gui_items.dossier.stats.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.stats.IItemsCache"
}

### gui.shared.gui_items.dossier.stats.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.stats.IItemsCache"
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankChangeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "changeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftRequiredBorder", 
      "rightRequiredBorder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "currentProgress", 
      "lastProgress", 
      "maxProgress", 
      "shields", 
      "lastShields", 
      "isBonusBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLoser"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isLoser", 
      "stepDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rankedInfo", 
      "questsProgress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.shared.gui_items.dossier.stats.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.dossier.stats.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PrestigeVehiclesDossiersCut(currentLevel, remainingPoints)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "currentLevel", 
    "remainingPoints"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PrestigeVehiclesDossiersCut object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PrestigeVehiclesDossiersCut object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut.currentLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut"
}

### gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut.remainingPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut"
}

### gui.shared.gui_items.dossier.stats.RandomStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getAcceptableAchieves", 
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock", 
    "getBattlesCountBefore8_8", 
    "getBattlesCountBefore9_0", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3", 
    "getXpBefore8_8"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxRandomStatsBlock", 
    "gui.shared.gui_items.dossier.stats._AchievementsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.RandomStatsBlock._getAcceptableAchieves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.RandomStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.RandomStatsBlock._getStats2Block

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.RandomStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.RandomStatsBlock._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.RandomStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 797, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.RandomStatsBlock._getStatsMaxBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.RandomStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.RandomStatsBlock.getBattlesCountBefore8_8

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.RandomStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.RandomStatsBlock.getBattlesCountBefore9_0

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.RandomStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.RandomStatsBlock.getBattlesCountVer2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.RandomStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.RandomStatsBlock.getBattlesCountVer3

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.RandomStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.RandomStatsBlock.getXpBefore8_8

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.RandomStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.RankedStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getAcceptableAchieves", 
    "_getSeasonsBlock", 
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxStatsBlock", 
    "gui.shared.gui_items.dossier.stats._AchievementsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.RankedStatsBlock._getAcceptableAchieves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.RankedStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.RankedStatsBlock._getSeasonsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.RankedStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.RankedStatsBlock._getStats2Block

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.RankedStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.RankedStatsBlock._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.RankedStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.RankedStatsBlock._getStatsMaxBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.RankedStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.RankedStatsBlock.getBattlesCountVer2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.RankedStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.RankedStatsBlock.getBattlesCountVer3

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.RankedStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.Rated7x7Stats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getAcceptableAchieves", 
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxStatsBlock", 
    "gui.shared.gui_items.dossier.stats._AchievementsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.Rated7x7Stats._getAcceptableAchieves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.Rated7x7Stats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1728, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.Rated7x7Stats._getStats2Block

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.Rated7x7Stats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.Rated7x7Stats._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.Rated7x7Stats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.Rated7x7Stats._getStatsMaxBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.Rated7x7Stats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.Rated7x7Stats.getBattlesCountVer2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.Rated7x7Stats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.Rated7x7Stats.getBattlesCountVer3

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.Rated7x7Stats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getVehDossiersCut", 
    "getAchievedRank", 
    "getStepsCount", 
    "hasAchievedRank"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock._getVehDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock.getAchievedRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock.getStepsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock.hasAchievedRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.shared.gui_items.dossier.stats.TankmanDossierStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getTotalStats"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._DossierStats"
  ]
}

### gui.shared.gui_items.dossier.stats.TankmanDossierStats.getTotalStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TankmanDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1989, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TankmanTotalStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getAcceptableAchieves", 
    "_getStatsBlock"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._CommonStatsBlock", 
    "gui.shared.gui_items.dossier.stats._AchievementsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.TankmanTotalStatsBlock._getAcceptableAchieves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TankmanTotalStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TankmanTotalStatsBlock._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TankmanTotalStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.Team7x7StatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getAcceptableAchieves", 
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock", 
    "getBattlesCountBefore9_0", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxStatsBlock", 
    "gui.shared.gui_items.dossier.stats._AchievementsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.Team7x7StatsBlock._getAcceptableAchieves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.Team7x7StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.Team7x7StatsBlock._getStats2Block

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.Team7x7StatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.Team7x7StatsBlock._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.Team7x7StatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.Team7x7StatsBlock._getStatsMaxBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.Team7x7StatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.Team7x7StatsBlock.getBattlesCountBefore9_0

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.Team7x7StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.Team7x7StatsBlock.getBattlesCountVer2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.Team7x7StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.Team7x7StatsBlock.getBattlesCountVer3

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.Team7x7StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_TotalAccountRanked10x10StatsBlock__getSeasonID", 
    "_TotalAccountRanked10x10StatsBlock__rankedController", 
    "_getBlockName", 
    "_getMaxBlockName", 
    "_getVehDossiersCut", 
    "getAchievedRank", 
    "getStepsCount"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock._TotalAccountRanked10x10StatsBlock__getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock._getBlockName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock._getMaxBlockName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock._getVehDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock.getAchievedRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock.getStepsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBlockName", 
    "_getMaxBlockName", 
    "_getVehDossiersCut", 
    "getStepsCount", 
    "hasAchievedRank"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock", 
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock._getBlockName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock._getMaxBlockName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock._getVehDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock.getStepsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock.hasAchievedRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_TotalStatsBlock__accumulateByStatName", 
    "_TotalStatsBlock__getMaxByStatName", 
    "_getAcceptableAchieves", 
    "_getStat", 
    "_getStat2", 
    "_getStatMax", 
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock", 
    "getBattlesCountBefore8_8", 
    "getBattlesCountBefore9_0", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3", 
    "getXpBefore8_8"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxStatsBlock", 
    "gui.shared.gui_items.dossier.stats._AchievementsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.TotalStatsBlock._TotalStatsBlock__accumulateByStatName

- Kind: method
- Signature: (self, statName, statsBlockType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "statName", 
      "statsBlockType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalStatsBlock._TotalStatsBlock__getMaxByStatName

- Kind: method
- Signature: (self, statName, statsBlockType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "statName", 
      "statsBlockType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalStatsBlock._getAcceptableAchieves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalStatsBlock._getStat

- Kind: method
- Signature: (self, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "statName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalStatsBlock._getStat2

- Kind: method
- Signature: (self, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "statName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalStatsBlock._getStatMax

- Kind: method
- Signature: (self, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "statName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalStatsBlock._getStats2Block

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalStatsBlock._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalStatsBlock._getStatsMaxBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalStatsBlock.getBattlesCountBefore8_8

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalStatsBlock.getBattlesCountBefore9_0

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalStatsBlock.getBattlesCountVer2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalStatsBlock.getBattlesCountVer3

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.TotalStatsBlock.getXpBefore8_8

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.TotalStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VEHICLE_STATS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "A15x15_CUT", 
    "A30x30_CUT", 
    "A7x7_CUT", 
    "ALL", 
    "COMP7_CUT_ARCHIVE_DRAGON", 
    "COMP7_CUT_ARCHIVE_GRIFFIN", 
    "COMP7_CUT_ARCHIVE_MANTICORE", 
    "COMP7_CUT_ARCHIVE_PEGASUS", 
    "COMP7_CUT_SEASON_1", 
    "COMP7_CUT_SEASON_2", 
    "COMP7_CUT_SEASON_3", 
    "CUSTOMIZATION_ACHIEVEMENTS", 
    "EPIC_BATTLE_CUT", 
    "FALLOUT_CUT", 
    "FORT_BATTLES_CUT", 
    "FORT_SORTIES_CUT", 
    "FRAGS", 
    "GLOBAL_MAP_COMMON_CUT", 
    "HISTORICAL_CUT", 
    "MARK_OF_MASTERY_CUT", 
    "PRESTIGE_SYSTEM", 
    "RANKED_CUT", 
    "RANKED_CUT_10X10", 
    "RANKED_CUT_ARCHIVE", 
    "RANKED_CUT_SEASON_1", 
    "RANKED_CUT_SEASON_2", 
    "RANKED_CUT_SEASON_3", 
    "RATED_7x7_CUT", 
    "STAT_TRACKERS_VEH_STATS_CUT", 
    "VEHICLE_ACHIEVEMENTS"
  ], 
  "bases": []
}

### gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getBlockName", 
    "_getMaxBlockName", 
    "_getVehDossiersCut"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.VehRankedStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock._getBlockName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock._getMaxBlockName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock._getVehDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehRankedStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getBlockName", 
    "_getMaxBlockName", 
    "_getSeasonsBlock", 
    "_getVehDossiersCut", 
    "_packVehicle", 
    "getTotalRanksCount"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats.RankedStatsBlock", 
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats.VehRankedStatsBlock._getBlockName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehRankedStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehRankedStatsBlock._getMaxBlockName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehRankedStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehRankedStatsBlock._getSeasonsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehRankedStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehRankedStatsBlock._getVehDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehRankedStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehRankedStatsBlock._packVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehRankedStatsBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "wins", 
      "xp"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehRankedStatsBlock.getTotalRanksCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehRankedStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 2293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehicleDossierStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_VehicleDossierStats__itemsCache", 
    "getBattleRoyaleSoloStats", 
    "getBattleRoyaleSquadStats", 
    "getClanStats", 
    "getCompanyStats", 
    "getEpicBattleStats", 
    "getEpicRandomStats", 
    "getFalloutStats", 
    "getFortBattlesStats", 
    "getFortSortiesStats", 
    "getGlobalMapStats", 
    "getGlobalStats", 
    "getHistoricalStats", 
    "getRandomStats", 
    "getRanked10x10Stats", 
    "getRankedStats", 
    "getRated7x7Stats", 
    "getTeam7x7Stats", 
    "getTotalStats"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._DossierStats"
  ]
}

### gui.shared.gui_items.dossier.stats.VehicleDossierStats.getBattleRoyaleSoloStats

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehicleDossierStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehicleDossierStats.getBattleRoyaleSquadStats

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehicleDossierStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehicleDossierStats.getClanStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehicleDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1934, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehicleDossierStats.getCompanyStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehicleDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehicleDossierStats.getEpicBattleStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehicleDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehicleDossierStats.getEpicRandomStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehicleDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehicleDossierStats.getFalloutStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehicleDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1958, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehicleDossierStats.getFortBattlesStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehicleDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1949, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehicleDossierStats.getFortSortiesStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehicleDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1952, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehicleDossierStats.getGlobalMapStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehicleDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1955, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehicleDossierStats.getGlobalStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehicleDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehicleDossierStats.getHistoricalStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehicleDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1946, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRandomStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehicleDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRanked10x10Stats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehicleDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRankedStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehicleDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRated7x7Stats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehicleDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1943, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehicleDossierStats.getTeam7x7Stats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehicleDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1940, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.VehicleDossierStats.getTotalStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.VehicleDossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._ACTION_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.dossier.stats._AchievementsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_AchievementsBlock__isAchieveValid", 
    "_getAcceptableAchieves", 
    "getAchievement", 
    "getAchievements", 
    "getNearestAchievements", 
    "getSignificantAchievements", 
    "getTopAchievements", 
    "isAchievementInLayout"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsBlockAbstract"
  ]
}

### gui.shared.gui_items.dossier.stats._AchievementsBlock._AchievementsBlock__isAchieveValid

- Kind: method
- Signature: (self, block, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._AchievementsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "block", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._AchievementsBlock._getAcceptableAchieves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._AchievementsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._AchievementsBlock.getAchievement

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._AchievementsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._AchievementsBlock.getAchievements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._AchievementsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isInDossier", 
      "showHidden"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._AchievementsBlock.getNearestAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._AchievementsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._AchievementsBlock.getSignificantAchievements

- Kind: method
- Signature: (self, mainRules, extraRules, layoutLength)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._AchievementsBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "mainRules", 
      "extraRules", 
      "layoutLength"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._AchievementsBlock.getTopAchievements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._AchievementsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievesCount"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "9"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._AchievementsBlock.isAchievementInLayout

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._AchievementsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._BATTLE_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_getStat2", 
    "_getStats2Block", 
    "getArmorUsingEfficiency", 
    "getAvgDamageAssistedStun", 
    "getAvgDamageBlocked", 
    "getAvgStunNumber", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3", 
    "getBattlesCountWithStun", 
    "getDamageAssistedEfficiency", 
    "getDamageAssistedEfficiencyWithStan", 
    "getDamageAssistedRadio", 
    "getDamageAssistedStun", 
    "getDamageAssistedTrack", 
    "getDamageBlockedByArmor", 
    "getHeHits", 
    "getHeHitsReceived", 
    "getNoDamageShotsReceived", 
    "getOriginalXP", 
    "getPierced", 
    "getPiercedReceived", 
    "getPotentialDamageReceived", 
    "getRecord", 
    "getShotsReceived", 
    "getStunNumber"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsBlockAbstract"
  ]
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock._getStat2

- Kind: method
- Signature: (self, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "statName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock._getStats2Block

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getArmorUsingEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getAvgDamageAssistedStun

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getAvgDamageBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getAvgStunNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getBattlesCountVer2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getBattlesCountVer3

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getBattlesCountWithStun

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedEfficiencyWithStan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedRadio

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedStun

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedTrack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageBlockedByArmor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getHeHits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getHeHitsReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getNoDamageShotsReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getOriginalXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getPierced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getPiercedReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getPotentialDamageReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getRecord

- Kind: method
- Signature: (self, recordName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "recordName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getShotsReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getStunNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._BattleStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "getAvgDamage", 
    "getAvgDamageReceived", 
    "getAvgEnemiesSpotted", 
    "getAvgFrags", 
    "getAvgXP", 
    "getCapturePoints", 
    "getDamageDealt", 
    "getDamageEfficiency", 
    "getDamageReceived", 
    "getDeathsCount", 
    "getDroppedCapturePoints", 
    "getFrags8p", 
    "getFragsCount", 
    "getFragsEfficiency", 
    "getHitsCount", 
    "getHitsEfficiency", 
    "getShotsCount", 
    "getSpottedEnemiesCount", 
    "getSurvivalEfficiency", 
    "getSurvivedBattlesCount", 
    "getWinAndSurvived", 
    "getXP"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgDamageReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgEnemiesSpotted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgFrags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._BattleStatsBlock.getCapturePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDamageDealt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDamageEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDamageReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDeathsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDroppedCapturePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._BattleStatsBlock.getFrags8p

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._BattleStatsBlock.getFragsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._BattleStatsBlock.getFragsEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._BattleStatsBlock.getHitsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._BattleStatsBlock.getHitsEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._BattleStatsBlock.getShotsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._BattleStatsBlock.getSpottedEnemiesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._BattleStatsBlock.getSurvivalEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._BattleStatsBlock.getSurvivedBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._BattleStatsBlock.getWinAndSurvived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._BattleStatsBlock.getXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getDrawsCount", 
    "getLossesCount", 
    "getLossesEfficiency", 
    "getWinsCount", 
    "getWinsEfficiency"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._CommonStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock.getDrawsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock.getLossesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock.getLossesEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock.getWinsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock.getWinsEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._CommonStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getBattlesCount"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats._CommonStatsBlock.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._CommonStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._DossierStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getDossierDescr", 
    "_getDossierItem"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.stats._DossierStats._getDossierDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._DossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._DossierStats._getDossierItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._DossierStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._EPIC_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.dossier.stats._FalloutStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getAvgVictoryPoints", 
    "getDeathsCount", 
    "getFlagsAbsorbed", 
    "getFlagsDelivered", 
    "getVictoryPoints"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats._FalloutStatsBlock.getAvgVictoryPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._FalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._FalloutStatsBlock.getDeathsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._FalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._FalloutStatsBlock.getFlagsAbsorbed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._FalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._FalloutStatsBlock.getFlagsDelivered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._FalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._FalloutStatsBlock.getVictoryPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._FalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._GlobalMapAccountStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getBattlesCountVer2", 
    "getBattlesCountVer3"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock.getBattlesCountVer2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock.getBattlesCountVer3

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 1307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._MapStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "MapDossiersCut", 
    "_getMapDossiersCut", 
    "_packMap", 
    "getMaps"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsBlockAbstract"
  ]
}

### gui.shared.gui_items.dossier.stats._MapStatsBlock._getMapDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._MapStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._MapStatsBlock._packMap

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._MapStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.dossier.stats._MapStatsBlock.getMaps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._MapStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._MaxAvatarFalloutStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getMaxDamageWithAvatar", 
    "getMaxFragsWithAvatar"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._MaxStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats._MaxAvatarFalloutStatsBlock.getMaxDamageWithAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._MaxAvatarFalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._MaxAvatarFalloutStatsBlock.getMaxFragsWithAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._MaxAvatarFalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._MaxFalloutStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getMaxVictoryPoints"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._MaxStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats._MaxFalloutStatsBlock.getMaxVictoryPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._MaxFalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._MaxRandomStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getMaxAssisted", 
    "getMaxDamageBlockedByArmor"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._MaxStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats._MaxRandomStatsBlock.getMaxAssisted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._MaxRandomStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._MaxRandomStatsBlock.getMaxDamageBlockedByArmor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._MaxRandomStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._MaxRandomVehicleStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getMaxAssistedVehicle", 
    "getMaxDamageBlockedByArmorVehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats._MaxRandomVehicleStatsBlock.getMaxAssistedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._MaxRandomVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._MaxRandomVehicleStatsBlock.getMaxDamageBlockedByArmorVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._MaxRandomVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._MaxStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getMaxDamage", 
    "getMaxFrags", 
    "getMaxXp"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsMaxBlock"
  ]
}

### gui.shared.gui_items.dossier.stats._MaxStatsBlock.getMaxDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._MaxStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._MaxStatsBlock.getMaxFrags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._MaxStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._MaxStatsBlock.getMaxXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._MaxStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getMaxDamageVehicle", 
    "getMaxFragsVehicle", 
    "getMaxXpVehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsMaxBlock"
  ]
}

### gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock.getMaxDamageVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock.getMaxFragsVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock.getMaxXpVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._NEAREST_ACHIEVEMENTS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.dossier.stats._RankedSeasonsStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getStatsBlock"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats._RankedSeasonsStatsBlock._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._RankedSeasonsStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._SequenceAchieveFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "create", 
    "get", 
    "isInDossier"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.factories._AchieveFactory"
  ]
}

### gui.shared.gui_items.dossier.stats._SequenceAchieveFactory.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._SequenceAchieveFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._SequenceAchieveFactory.get

- Kind: method
- Signature: (cls, achieveClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._SequenceAchieveFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "achieveClass"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._SequenceAchieveFactory.isInDossier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._SequenceAchieveFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._StatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getStat", 
    "_getStatsBlock", 
    "getRecord"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsBlockAbstract"
  ]
}

### gui.shared.gui_items.dossier.stats._StatsBlock._getStat

- Kind: method
- Signature: (self, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._StatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "statName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._StatsBlock._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._StatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._StatsBlock.getRecord

- Kind: method
- Signature: (self, recordName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._StatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "recordName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._StatsBlockAbstract

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getAvgValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.stats._StatsBlockAbstract._getAvgValue

- Kind: method
- Signature: (cls, allOccursGetter, effectiveOccursGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._StatsBlockAbstract", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "allOccursGetter", 
      "effectiveOccursGetter"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._StatsMaxBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getStatMax", 
    "_getStatsMaxBlock", 
    "getRecord"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsBlockAbstract"
  ]
}

### gui.shared.gui_items.dossier.stats._StatsMaxBlock._getStatMax

- Kind: method
- Signature: (self, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._StatsMaxBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "statName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._StatsMaxBlock._getStatsMaxBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._StatsMaxBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._StatsMaxBlock.getRecord

- Kind: method
- Signature: (self, recordName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._StatsMaxBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "recordName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_RANK_IDX", 
    "_STEPS_COUNT_IDX", 
    "_StoredRankedSeasonsStatsBlock__getSeasonData", 
    "_StoredRankedSeasonsStatsBlock__getTotalStatistics", 
    "getAchievedRank", 
    "getSeasonStepsCount", 
    "getSeasonsStepsCount", 
    "hadAchievedRank"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._RankedSeasonsStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock._StoredRankedSeasonsStatsBlock__getSeasonData

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock._StoredRankedSeasonsStatsBlock__getTotalStatistics

- Kind: method
- Signature: (self, statsIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "statsIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock.getAchievedRank

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock.getSeasonStepsCount

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock.getSeasonsStepsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock.hadAchievedRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._StoredVehRankedSeasonsStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getTotalRanksCount"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._RankedSeasonsStatsBlock"
  ]
}

### gui.shared.gui_items.dossier.stats._StoredVehRankedSeasonsStatsBlock.getTotalRanksCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._StoredVehRankedSeasonsStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._TOP_ACHIEVEMENTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.dossier.stats._VehiclesStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "VehiclesDossiersCut", 
    "_VehiclesDossiersCut", 
    "_getBattlesStats", 
    "_getVehDossiersCut", 
    "_packVehicle", 
    "getBattlesStats", 
    "getMarkOfMasteryForVehicle", 
    "getMarksOfMastery", 
    "getVehicles"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsBlockAbstract"
  ]
}

### gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._getBattlesStats

- Kind: method
- Signature: (self, availableRange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "availableRange"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._getVehDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._packVehicle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getBattlesStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getMarkOfMasteryForVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getMarksOfMastery

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.shared.gui_items.dossier.stats._nearestSortKey

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "number", 
      "precision", 
      "rounding"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "ROUND_HALF_UP"
    ], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.shared.gui_items.dossier.stats.getAchieveSection

- Kind: function
- Signature: (record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/ui/achievements.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.getAchievementFactory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "record", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.getAvailableNationsNames

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.dossier.stats.getAvailableVehicleTypes

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/battle_royale/br_helpers.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.gui_items.dossier.stats.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.gui_items.dossier.stats.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

### gui.shared.gui_items.dossier.stats.makeAchievesStorageName

- Kind: function
- Signature: (block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "block"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/ui/achievements.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.dossier.stats.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### gui.shared.gui_items.dossier.stats.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.stats.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.stats.range"
}

### gui.shared.gui_items.dossier.stats.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.stats.range"
}

### gui.shared.gui_items.dossier.stats.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.stats.range"
}

### gui.shared.gui_items.dossier.stats.round_py2_style

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.stats.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.gui_items.dossier.stats.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.gui_items.dossier.stats.AccountClanStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats.ClanStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountCompanyStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats.CompanyStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getBattleRoyaleSoloStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getBattleRoyaleSquadStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getClanStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getCompanyStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getEpicBattleStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getEpicRandomStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getFalloutStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortBattlesInClanStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortBattlesStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortSortiesInClanStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortSortiesStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapAbsoluteStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapChampionStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapMiddleStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getHistoricalStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getPrestigeStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getRandomStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getRanked10x10Stats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getRankedStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getRated7x7Stats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getSeasonRanked15x15Stats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getSeasonRankedStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getSeasonRated7x7Stats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getStatTrackersVehicleStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getTeam7x7Stats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountDossierStats.getTotalStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountDossierStats — INHERITS → gui.shared.gui_items.dossier.stats._DossierStats (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountEpicBattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountEpicBattleStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountEpicBattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountEpicBattleStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountEpicBattleStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountEpicBattleStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountEpicBattleStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountEpicRandomStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountEpicRandomStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountEpicRandomStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountEpicRandomStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountEpicRandomStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountEpicRandomStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountEpicRandomStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getAvgDamage (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getAvgFrags (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getBattlesStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getConsumablesDamageDealt (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getConsumablesFragsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getDamageEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getFragsEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getMarksOfMastery (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getMaxDamage (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getMaxFrags (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getTotalDamageDelt (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getTotalFragsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock.getTotalVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats.FalloutStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxAvatarFalloutStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountFalloutStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock.getMarksOfMastery (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountFortBattlesStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock.getMarksOfMastery (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountFortSortiesStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock.getMarksOfMastery (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats.HistoricalStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountHistoricalStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountPrestigeStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountPrestigeStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountPrestigeStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountPrestigeStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountPrestigeStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountRandomStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountRandomStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountRandomStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountRandomStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountRandomStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats.RandomStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountRandomStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxRandomVehicleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountRandomStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock._getSeasonsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock.getStepsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock.getStepsEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock.hasAchievedRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats.RankedStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock.getBattlesStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock.getMarksOfMastery (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock — INHERITS → gui.shared.gui_items.dossier.stats.Rated7x7Stats (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountSTVehStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountSTVehStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountSTVehStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountSTVehStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountSTVehStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountSeasonRated7x7StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountSeasonRated7x7StatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountSeasonRated7x7StatsBlock — INHERITS → gui.shared.gui_items.dossier.stats.AccountRated7x7StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock.getBattlesStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock.getMarksOfMastery (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock — INHERITS → gui.shared.gui_items.dossier.stats.Team7x7StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountTeam7x7StatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock.getVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats.TotalStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.AccountTotalStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase._BattleRoyaleAccountStatsBase__getAvgValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase._BattleRoyaleAccountStatsBase__getSumByVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase._BattleRoyaleAccountStatsBase__initVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getAchivedLevelSum (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getAverageLevel (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getAveragePosition (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getAvgDamage (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getAvgDamageReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getAvgFrags (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getAvgXP (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getBattlesStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getDamageDealt (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getDamageEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getDamageReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getDeathsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getDrawsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getFragsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getFragsEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getHitsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getHitsEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getLossesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getLossesEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getMaxDamage (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getMaxDamageVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getMaxFrags (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getMaxFragsVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getMaxXp (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getMaxXpVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getPlaceData (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getPositionSum (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getShotsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getSurvivalEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getSurvivedBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getWinsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getWinsEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.getXP (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.isSolo (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — DECLARES_PROPERTY → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase.placesCount (Runtime property descriptor)
- gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.BattleRoyaleSoloBlock — INHERITS → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.BattleRoyaleSquadBlock — INHERITS → gui.shared.gui_items.dossier.stats.BattleRoyaleAccountStatsBase (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats._BattleRoyaleVehicleStats__checkAndInitData (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats._getAvgValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addDamageDealt (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addDamageReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addDirectHits (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addFrags (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addShots (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addSurvivedBattles (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.addXP (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAchivedLevelSum (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAverageLevel (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAveragePosition (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAvgDamage (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAvgDamageReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAvgFrags (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getAvgXP (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getDamageDealt (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getDamageEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getDamageReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getDeathsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getFragsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getFragsEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getHitsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getHitsEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getLossesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getMaxDamage (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getMaxFrags (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getMaxXp (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getPositionSum (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getShotsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getSurvivedBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getWinsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.getXP (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.incrementLevel (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.incrementPlace (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_PROPERTY → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.levels (Runtime property descriptor)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_PROPERTY → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.places (Runtime property descriptor)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — DECLARES_PROPERTY → gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats.rawData (Runtime property descriptor)
- gui.shared.gui_items.dossier.stats.BattleRoyaleVehicleStats — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.ClanStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClanStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClanStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClanStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClanStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClanStatsBlock.getBattlesCountBefore8_9 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClanStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClanStatsBlock.getBattlesCountBefore9_0 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClanStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClanStatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClanStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClanStatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClanStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClanStatsBlock.getXpBefore8_9 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClanStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.ClanStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.ClubDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubDossierStats.getGlobalStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubDossierStats.getTotalStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubDossierStats — INHERITS → gui.shared.gui_items.dossier.stats._DossierStats (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.ClubGlobalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubGlobalStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubGlobalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubGlobalStatsBlock.getCreationTime (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubGlobalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubGlobalStatsBlock.getLastBattleTime (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubGlobalStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.ClubMemberDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubMemberDossierStats.getRated7x7Stats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubMemberDossierStats — INHERITS → gui.shared.gui_items.dossier.stats._DossierStats (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.ClubTotalStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubTotalStats._getAcceptableAchieves (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubTotalStats._getMapDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubTotalStats._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubTotalStats._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubTotalStats._packMap (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubTotalStats._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubTotalStats.getAttackDamageEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubTotalStats.getBattlesCountInAttack (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubTotalStats.getBattlesCountInDefence (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubTotalStats.getCapturePoints (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubTotalStats.getDamageDealt (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubTotalStats.getDamageDealtInAttack (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubTotalStats.getDamageDealtInDefence (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubTotalStats.getDamageEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubTotalStats.getDamageReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubTotalStats.getDefenceDamageEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubTotalStats.getDroppedCapturePoints (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubTotalStats.getKilledLostVehiclesRatio (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubTotalStats.getKilledVehiclesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.ClubTotalStats.getLostVehiclesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.ClubTotalStats — INHERITS → gui.shared.gui_items.dossier.stats._AchievementsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.ClubTotalStats — INHERITS → gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.ClubTotalStats — INHERITS → gui.shared.gui_items.dossier.stats._MapStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.ClubTotalStats — INHERITS → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.CompanyStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.CompanyStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.CompanyStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.CompanyStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.CompanyStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.CompanyStatsBlock.getBattlesCountBefore8_9 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.CompanyStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.CompanyStatsBlock.getBattlesCountBefore9_0 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.CompanyStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.CompanyStatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.CompanyStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.CompanyStatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.CompanyStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.CompanyStatsBlock.getXpBefore8_9 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.CompanyStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.CompanyStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock._getAcceptableAchieves (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock.getBattlesCountBefore8_8 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock.getBattlesCountBefore9_0 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock.getXpBefore8_8 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._AchievementsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.EpicBattleStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock._getAcceptableAchieves (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock.getBattlesCountBefore8_8 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock.getBattlesCountBefore9_0 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock.getXpBefore8_8 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._AchievementsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.EpicRandomStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FalloutStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FalloutStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FalloutStatsBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FalloutStatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FalloutStatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FalloutStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FalloutStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._FalloutStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FalloutStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxFalloutStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FortBattlesInClanStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortBattlesInClanStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortBattlesInClanStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortBattlesInClanStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortBattlesInClanStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortBattlesInClanStatsBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortBattlesInClanStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FortBattlesStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FortDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortDossierStats.getBattlesStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortDossierStats.getGlobalStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortDossierStats.getSortiesStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortDossierStats — INHERITS → gui.shared.gui_items.dossier.stats._DossierStats (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FortGlobalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortGlobalStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortGlobalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortGlobalStatsBlock.getCreationTime (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortGlobalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortGlobalStatsBlock.getProduction (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortGlobalStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionBattlesStats._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getAttackCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getCaptureEnemyBuildingTotalCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getCombatCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getCombatLosses (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getCombatWins (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getCombatWinsEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getDefenceCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getEnemyBaseCaptureCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getEnemyBaseCaptureCountInAttack (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getLossOwnBuildingTotalCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getLossesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getOwnBaseLossCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getOwnBaseLossCountInDefence (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getProfitFactor (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getResourceCaptureCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getResourceLossCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getSuccessAttackCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getSuccessDefenceCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getWinsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionBattlesStats.getWinsEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionBattlesStats — INHERITS → gui.shared.gui_items.dossier.stats._CommonStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FortRegionSortiesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionSortiesStats._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionSortiesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getAbsoluteBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionSortiesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getAvgLoot (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionSortiesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getChampionBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionSortiesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getLoot (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionSortiesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getLootInAbsolute (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionSortiesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getLootInChampion (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionSortiesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getLootInMiddle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionSortiesStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortRegionSortiesStats.getMiddleBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortRegionSortiesStats — INHERITS → gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FortSortiesInClanStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortSortiesInClanStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortSortiesInClanStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortSortiesInClanStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortSortiesInClanStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortSortiesInClanStatsBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortSortiesInClanStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.FortSortiesStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapAbsoluteBlock — INHERITS → gui.shared.gui_items.dossier.stats._GlobalMapAccountStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapChampionBlock — INHERITS → gui.shared.gui_items.dossier.stats._GlobalMapAccountStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.GlobalMapCommon — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.GlobalMapCommon._getAcceptableAchieves (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapCommon — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.GlobalMapCommon._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapCommon — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.GlobalMapCommon._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapCommon — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.GlobalMapCommon._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapCommon — INHERITS → gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapMiddleBlock — INHERITS → gui.shared.gui_items.dossier.stats._GlobalMapAccountStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.GlobalMapTotalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.GlobalMapTotalStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapTotalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.GlobalMapTotalStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalMapTotalStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats.TotalStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.GlobalMapTotalStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.GlobalMapTotalStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.GlobalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.GlobalStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.GlobalStatsBlock.getBattleLifeTime (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.GlobalStatsBlock.getCreationTime (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.GlobalStatsBlock.getLastBattleTime (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.GlobalStatsBlock.getMileage (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.GlobalStatsBlock.getTreesCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.GlobalStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.HistoricalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.HistoricalStatsBlock._getAcceptableAchieves (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.HistoricalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.HistoricalStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.HistoricalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.HistoricalStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.HistoricalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.HistoricalStatsBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.HistoricalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.HistoricalStatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.HistoricalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.HistoricalStatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.HistoricalStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._AchievementsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.HistoricalStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.HistoricalStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.HistoricalStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.dossier.stats.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.dossier.stats.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.dossier.stats.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.dossier.stats.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.dossier.stats.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.dossier.stats.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.OrderedDict.clear (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.OrderedDict.copy (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.OrderedDict.fromkeys (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.OrderedDict.items (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.OrderedDict.iteritems (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.OrderedDict.iterkeys (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.OrderedDict.itervalues (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.OrderedDict.keys (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.OrderedDict.move_to_end (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.OrderedDict.pop (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.OrderedDict.popitem (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.OrderedDict.setdefault (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.OrderedDict.update (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.OrderedDict.values (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut._asdict (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut._make (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut._replace (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut — DECLARES_PROPERTY → gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut.currentLevel (Runtime property descriptor)
- gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut — DECLARES_PROPERTY → gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut.remainingPoints (Runtime property descriptor)
- gui.shared.gui_items.dossier.stats.PrestigeVehiclesDossiersCut — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.RandomStatsBlock._getAcceptableAchieves (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.RandomStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.RandomStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.RandomStatsBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.RandomStatsBlock.getBattlesCountBefore8_8 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.RandomStatsBlock.getBattlesCountBefore9_0 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.RandomStatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.RandomStatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.RandomStatsBlock.getXpBefore8_8 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._AchievementsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.RandomStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxRandomStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.RankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.RankedStatsBlock._getAcceptableAchieves (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.RankedStatsBlock._getSeasonsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.RankedStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.RankedStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.RankedStatsBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.RankedStatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.RankedStatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.RankedStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._AchievementsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.RankedStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.RankedStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.RankedStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.Rated7x7Stats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.Rated7x7Stats._getAcceptableAchieves (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Rated7x7Stats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.Rated7x7Stats._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Rated7x7Stats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.Rated7x7Stats._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Rated7x7Stats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.Rated7x7Stats._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Rated7x7Stats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.Rated7x7Stats.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Rated7x7Stats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.Rated7x7Stats.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Rated7x7Stats — INHERITS → gui.shared.gui_items.dossier.stats._AchievementsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.Rated7x7Stats — INHERITS → gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.Rated7x7Stats — INHERITS → gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.Rated7x7Stats — INHERITS → gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock.getAchievedRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock.getStepsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock.hasAchievedRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.SeasonRankedStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.TankmanDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TankmanDossierStats.getTotalStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TankmanDossierStats — INHERITS → gui.shared.gui_items.dossier.stats._DossierStats (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.TankmanTotalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TankmanTotalStatsBlock._getAcceptableAchieves (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TankmanTotalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TankmanTotalStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TankmanTotalStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._AchievementsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.TankmanTotalStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._CommonStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.Team7x7StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.Team7x7StatsBlock._getAcceptableAchieves (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Team7x7StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.Team7x7StatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Team7x7StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.Team7x7StatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Team7x7StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.Team7x7StatsBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Team7x7StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.Team7x7StatsBlock.getBattlesCountBefore9_0 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Team7x7StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.Team7x7StatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Team7x7StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.Team7x7StatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.Team7x7StatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._AchievementsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.Team7x7StatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.Team7x7StatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.Team7x7StatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock._TotalAccountRanked10x10StatsBlock__getSeasonID (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock._getBlockName (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock._getMaxBlockName (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock.getAchievedRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock.getStepsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalAccountRanked10x10StatsBlock — INHERITS → gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock._getBlockName (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock._getMaxBlockName (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock.getStepsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock.hasAchievedRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats.AccountRankedStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.TotalAccountRankedStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalStatsBlock._TotalStatsBlock__accumulateByStatName (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalStatsBlock._TotalStatsBlock__getMaxByStatName (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalStatsBlock._getAcceptableAchieves (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalStatsBlock._getStat (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalStatsBlock._getStat2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalStatsBlock._getStatMax (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalStatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalStatsBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalStatsBlock.getBattlesCountBefore8_8 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalStatsBlock.getBattlesCountBefore9_0 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalStatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalStatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.TotalStatsBlock.getXpBefore8_8 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._AchievementsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.TotalStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock._getBlockName (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock._getMaxBlockName (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehRanked10x10StatsBlock — INHERITS → gui.shared.gui_items.dossier.stats.VehRankedStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.VehRankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehRankedStatsBlock._getBlockName (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehRankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehRankedStatsBlock._getMaxBlockName (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehRankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehRankedStatsBlock._getSeasonsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehRankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehRankedStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehRankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehRankedStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehRankedStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehRankedStatsBlock.getTotalRanksCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehRankedStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats.RankedStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.VehRankedStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehicleDossierStats.getBattleRoyaleSoloStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehicleDossierStats.getBattleRoyaleSquadStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehicleDossierStats.getClanStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehicleDossierStats.getCompanyStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehicleDossierStats.getEpicBattleStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehicleDossierStats.getEpicRandomStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehicleDossierStats.getFalloutStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehicleDossierStats.getFortBattlesStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehicleDossierStats.getFortSortiesStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehicleDossierStats.getGlobalMapStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehicleDossierStats.getGlobalStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehicleDossierStats.getHistoricalStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRandomStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRanked10x10Stats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRankedStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRated7x7Stats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehicleDossierStats.getTeam7x7Stats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.VehicleDossierStats.getTotalStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.VehicleDossierStats — INHERITS → gui.shared.gui_items.dossier.stats._DossierStats (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._AchievementsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._AchievementsBlock._AchievementsBlock__isAchieveValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._AchievementsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._AchievementsBlock._getAcceptableAchieves (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._AchievementsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._AchievementsBlock.getAchievement (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._AchievementsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._AchievementsBlock.getAchievements (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._AchievementsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._AchievementsBlock.getNearestAchievements (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._AchievementsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._AchievementsBlock.getSignificantAchievements (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._AchievementsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._AchievementsBlock.getTopAchievements (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._AchievementsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._AchievementsBlock.isAchievementInLayout (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._AchievementsBlock — INHERITS → gui.shared.gui_items.dossier.stats._StatsBlockAbstract (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock._getStat2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock._getStats2Block (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getArmorUsingEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getAvgDamageAssistedStun (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getAvgDamageBlocked (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getAvgStunNumber (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getBattlesCountWithStun (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedEfficiencyWithStan (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedRadio (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedStun (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedTrack (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageBlockedByArmor (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getHeHits (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getHeHitsReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getNoDamageShotsReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getOriginalXP (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getPierced (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getPiercedReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getPotentialDamageReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getRecord (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getShotsReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getStunNumber (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._Battle2StatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._StatsBlockAbstract (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgDamage (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgDamageReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgEnemiesSpotted (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgFrags (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgXP (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._BattleStatsBlock.getCapturePoints (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDamageDealt (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDamageEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDamageReceived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDeathsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDroppedCapturePoints (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._BattleStatsBlock.getFrags8p (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._BattleStatsBlock.getFragsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._BattleStatsBlock.getFragsEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._BattleStatsBlock.getHitsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._BattleStatsBlock.getHitsEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._BattleStatsBlock.getShotsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._BattleStatsBlock.getSpottedEnemiesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._BattleStatsBlock.getSurvivalEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._BattleStatsBlock.getSurvivedBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._BattleStatsBlock.getWinAndSurvived (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._BattleStatsBlock.getXP (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._BattleStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock.getDrawsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock.getLossesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock.getLossesEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock.getWinsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock.getWinsEfficiency (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._CommonStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._CommonStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._CommonStatsBlock.getBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._CommonStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._DossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._DossierStats._getDossierDescr (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._DossierStats — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._DossierStats._getDossierItem (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._DossierStats — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._FalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._FalloutStatsBlock.getAvgVictoryPoints (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._FalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._FalloutStatsBlock.getDeathsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._FalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._FalloutStatsBlock.getFlagsAbsorbed (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._FalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._FalloutStatsBlock.getFlagsDelivered (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._FalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._FalloutStatsBlock.getVictoryPoints (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._FalloutStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._GlobalMapAccountStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._GlobalMapAccountStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._GlobalMapStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._MapStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._MapStatsBlock._getMapDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MapStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._MapStatsBlock._packMap (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MapStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._MapStatsBlock.getMaps (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MapStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._StatsBlockAbstract (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._MaxAvatarFalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._MaxAvatarFalloutStatsBlock.getMaxDamageWithAvatar (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MaxAvatarFalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._MaxAvatarFalloutStatsBlock.getMaxFragsWithAvatar (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MaxAvatarFalloutStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._MaxFalloutStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._MaxFalloutStatsBlock.getMaxVictoryPoints (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MaxFalloutStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._MaxRandomStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._MaxRandomStatsBlock.getMaxAssisted (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MaxRandomStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._MaxRandomStatsBlock.getMaxDamageBlockedByArmor (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MaxRandomStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._MaxRandomVehicleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._MaxRandomVehicleStatsBlock.getMaxAssistedVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MaxRandomVehicleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._MaxRandomVehicleStatsBlock.getMaxDamageBlockedByArmorVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MaxRandomVehicleStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._MaxStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._MaxStatsBlock.getMaxDamage (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MaxStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._MaxStatsBlock.getMaxFrags (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MaxStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._MaxStatsBlock.getMaxXp (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MaxStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._StatsMaxBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock.getMaxDamageVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock.getMaxFragsVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock.getMaxXpVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._StatsMaxBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._RankedSeasonsStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._RankedSeasonsStatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._RankedSeasonsStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._StatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._SequenceAchieveFactory — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._SequenceAchieveFactory.create (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._SequenceAchieveFactory — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._SequenceAchieveFactory.get (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._SequenceAchieveFactory — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._SequenceAchieveFactory.isInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._SequenceAchieveFactory — INHERITS → gui.shared.gui_items.dossier.factories._AchieveFactory (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._StatsBlockAbstract — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._StatsBlockAbstract._getAvgValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StatsBlockAbstract — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._StatsBlock._getStat (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._StatsBlock._getStatsBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._StatsBlock.getRecord (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._StatsBlockAbstract (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._StatsMaxBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._StatsMaxBlock._getStatMax (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StatsMaxBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._StatsMaxBlock._getStatsMaxBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StatsMaxBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._StatsMaxBlock.getRecord (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StatsMaxBlock — INHERITS → gui.shared.gui_items.dossier.stats._StatsBlockAbstract (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock._StoredRankedSeasonsStatsBlock__getSeasonData (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock._StoredRankedSeasonsStatsBlock__getTotalStatistics (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock.getAchievedRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock.getSeasonStepsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock.getSeasonsStepsCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock.hadAchievedRank (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StoredRankedSeasonsStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._RankedSeasonsStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._StoredVehRankedSeasonsStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._StoredVehRankedSeasonsStatsBlock.getTotalRanksCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._StoredVehRankedSeasonsStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._RankedSeasonsStatsBlock (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats._VehiclesStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._getBattlesStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._VehiclesStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._VehiclesStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._packVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._VehiclesStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getBattlesStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._VehiclesStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getMarkOfMasteryForVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._VehiclesStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getMarksOfMastery (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._VehiclesStatsBlock — DECLARES_METHOD → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats._VehiclesStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._StatsBlockAbstract (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats.range — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.range._newrange__getitem_slice (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.range — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.range.count (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.range — DECLARES_METHOD → gui.shared.gui_items.dossier.stats.range.index (Runtime class dictionary)
- gui.shared.gui_items.dossier.stats.range — DECLARES_PROPERTY → gui.shared.gui_items.dossier.stats.range.start (Runtime property descriptor)
- gui.shared.gui_items.dossier.stats.range — DECLARES_PROPERTY → gui.shared.gui_items.dossier.stats.range.step (Runtime property descriptor)
- gui.shared.gui_items.dossier.stats.range — DECLARES_PROPERTY → gui.shared.gui_items.dossier.stats.range.stop (Runtime property descriptor)
- gui.shared.gui_items.dossier.stats.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- gui.shared.gui_items.dossier.stats — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.dossier.stats — IMPORTS → collections (Runtime module namespace reference)
- gui.shared.gui_items.dossier.stats — IMPORTS → constants (Runtime module namespace reference)
- gui.shared.gui_items.dossier.stats — IMPORTS → dossiers2.ui.layouts (Runtime module namespace reference)
- gui.shared.gui_items.dossier.stats — IMPORTS → gui.shared.gui_items.dossier.achievements.mark_of_mastery (Runtime module namespace reference)
- gui.shared.gui_items.dossier.stats — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.dossier.stats — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.shared.gui_items.dossier.stats — IMPORTS → itertools (Runtime module namespace reference)
- gui.shared.gui_items.dossier.stats — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.gui_items.dossier.stats — IMPORTS → nations (Runtime module namespace reference)
- gui.shared.gui_items.dossier.stats — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:45:24Z | runtime_introspection | Read-only REPL inventory: 719 symbols and 769 relationships.
