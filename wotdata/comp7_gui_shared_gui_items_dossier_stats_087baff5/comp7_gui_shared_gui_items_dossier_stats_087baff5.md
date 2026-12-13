# comp7.gui.shared.gui_items.dossier.stats runtime API

- Module: comp7.gui.shared.gui_items.dossier.stats
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:16Z
- Symbols: 155
- Resources: 0

## Runtime symbols

### comp7.gui.shared.gui_items.dossier.stats

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "AccountComp7StatsBlock", 
    "AccountDossierStats", 
    "Comp7StatsBlock", 
    "Comp7VehiclesDossiersCut", 
    "VehicleDossierStats", 
    "_Battle2StatsBlock", 
    "_BattleStatsBlock", 
    "_Comp7VehiclesDossiersCut", 
    "_MaxStatsBlock", 
    "_MaxVehicleStatsBlock", 
    "_VehiclesStatsBlock", 
    "_logger", 
    "absolute_import", 
    "getComp7DossierStats", 
    "logging", 
    "math", 
    "namedtuple", 
    "round_py2_style_int", 
    "typing"
  ]
}

### comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getVehDossiersCut", 
    "_packVehicle", 
    "getMaxEquipmentDamageDealtVehicle", 
    "getMaxHealthRepairVehicle", 
    "getMaxPrestigePointsVehicle"
  ], 
  "bases": [
    "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock", 
    "gui.shared.gui_items.dossier.stats._VehiclesStatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock"
  ]
}

### comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock._getVehDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock._packVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock.getMaxEquipmentDamageDealtVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock.getMaxHealthRepairVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock.getMaxPrestigePointsVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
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

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getBattleRoyaleSoloStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getBattleRoyaleSquadStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getClanStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getCompanyStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getEpicBattleStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getEpicRandomStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getFalloutStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortBattlesInClanStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortBattlesStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortSortiesInClanStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortSortiesStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapAbsoluteStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapChampionStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapMiddleStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getHistoricalStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getPrestigeStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getRandomStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getRanked10x10Stats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getRankedStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getRated7x7Stats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getSeasonRanked15x15Stats

- Kind: method
- Signature: (self, seasonKey, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getSeasonRankedStats

- Kind: method
- Signature: (self, seasonKey, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getSeasonRated7x7Stats

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getStatTrackersVehicleStatsBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getTeam7x7Stats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getTotalStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_getDossierBlock", 
    "_getStats2Block", 
    "_getStatsBlock", 
    "_getStatsMaxBlock", 
    "getAvgHealthRepair", 
    "getAvgPoiCaptured", 
    "getAvgPrestigePoints", 
    "getAvgRoleSkillUsed", 
    "getBattlesCountVer2", 
    "getBattlesCountVer3", 
    "getHealthRepair", 
    "getMaxEquipmentDamageDealt", 
    "getMaxHealthRepair", 
    "getMaxPrestigePoints", 
    "getMaxSquadWinSeries", 
    "getMaxWinSeries", 
    "getPoiCaptured", 
    "getPrestigePoints", 
    "getRoleSkillUsed", 
    "getSuperSquadBattlesCount", 
    "getSuperSquadWins"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock", 
    "gui.shared.gui_items.dossier.stats._Battle2StatsBlock", 
    "gui.shared.gui_items.dossier.stats._MaxStatsBlock"
  ]
}

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock._getDossierBlock

- Kind: method
- Signature: (self, dossier, blockPrefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock._getStats2Block

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock._getStatsBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock._getStatsMaxBlock

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getAvgHealthRepair

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getAvgPoiCaptured

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getAvgPrestigePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getAvgRoleSkillUsed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getBattlesCountVer2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getBattlesCountVer3

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getHealthRepair

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getMaxEquipmentDamageDealt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getMaxHealthRepair

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getMaxPrestigePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getMaxSquadWinSeries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getMaxWinSeries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getPoiCaptured

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getPrestigePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getRoleSkillUsed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getSuperSquadBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getSuperSquadWins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats.Comp7VehiclesDossiersCut

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "comp7.gui.shared.gui_items.dossier.stats.Comp7VehiclesDossiersCut"
  ]
}

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getBattleRoyaleSoloStats

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getBattleRoyaleSquadStats

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getClanStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getCompanyStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getEpicBattleStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getEpicRandomStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getFalloutStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getFortBattlesStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getFortSortiesStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getGlobalMapStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getGlobalStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getHistoricalStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRandomStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRanked10x10Stats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRankedStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRated7x7Stats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getTeam7x7Stats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getTotalStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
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

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock._getStat2

- Kind: method
- Signature: (self, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock._getStats2Block

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getArmorUsingEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getAvgDamageAssistedStun

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getAvgDamageBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getAvgStunNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getBattlesCountVer2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getBattlesCountVer3

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getBattlesCountWithStun

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedEfficiencyWithStan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedRadio

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedStun

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedTrack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageBlockedByArmor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getHeHits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getHeHitsReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getNoDamageShotsReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getOriginalXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getPierced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getPiercedReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getPotentialDamageReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getRecord

- Kind: method
- Signature: (self, recordName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getShotsReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getStunNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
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

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgDamageReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgEnemiesSpotted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgFrags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getCapturePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDamageDealt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDamageEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDamageReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDeathsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDroppedCapturePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getFrags8p

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getFragsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getFragsEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getHitsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getHitsEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getShotsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getSpottedEnemiesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getSurvivalEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getSurvivedBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getWinAndSurvived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Comp7VehiclesDossiersCut(battlesCount, wins, xp, prestigePoints)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "battlesCount", 
    "prestigePoints", 
    "wins", 
    "xp"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut"
}

### comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Comp7VehiclesDossiersCut object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut"
}

### comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Comp7VehiclesDossiersCut object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut"
}

### comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut"
}

### comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut.prestigePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut"
}

### comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut.wins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut"
}

### comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut"
}

### comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getMaxDamage", 
    "getMaxFrags", 
    "getMaxXp"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsMaxBlock"
  ]
}

### comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock.getMaxDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock.getMaxFrags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock.getMaxXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getMaxDamageVehicle", 
    "getMaxFragsVehicle", 
    "getMaxXpVehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsMaxBlock"
  ]
}

### comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock.getMaxDamageVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock.getMaxFragsVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock.getMaxXpVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._getBattlesStats

- Kind: method
- Signature: (self, availableRange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._getVehDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._packVehicle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getBattlesStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getMarkOfMasteryForVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getMarksOfMastery

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock"
}

### comp7.gui.shared.gui_items.dossier.stats._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### comp7.gui.shared.gui_items.dossier.stats.getComp7DossierStats

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.shared.gui_items.dossier.stats.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.shared.gui_items.dossier.stats.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock._getVehDossiersCut (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock._packVehicle (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock.getMaxEquipmentDamageDealtVehicle (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock.getMaxHealthRepairVehicle (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock.getMaxPrestigePointsVehicle (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock — INHERITS → comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats.AccountComp7StatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._VehiclesStatsBlock (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getBattleRoyaleSoloStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getBattleRoyaleSquadStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getClanStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getCompanyStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getEpicBattleStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getEpicRandomStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getFalloutStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortBattlesInClanStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortBattlesStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortSortiesInClanStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getFortSortiesStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapAbsoluteStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapChampionStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapMiddleStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalMapStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getGlobalStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getHistoricalStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getPrestigeStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getRandomStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getRanked10x10Stats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getRankedStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getRated7x7Stats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getSeasonRanked15x15Stats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getSeasonRankedStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getSeasonRated7x7Stats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getStatTrackersVehicleStatsBlock (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getTeam7x7Stats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats.getTotalStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.AccountDossierStats — INHERITS → gui.shared.gui_items.dossier.stats._DossierStats (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock._getDossierBlock (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock._getStats2Block (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock._getStatsBlock (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock._getStatsMaxBlock (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getAvgHealthRepair (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getAvgPoiCaptured (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getAvgPrestigePoints (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getAvgRoleSkillUsed (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getHealthRepair (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getMaxEquipmentDamageDealt (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getMaxHealthRepair (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getMaxPrestigePoints (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getMaxSquadWinSeries (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getMaxWinSeries (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getPoiCaptured (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getPrestigePoints (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getRoleSkillUsed (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getSuperSquadBattlesCount (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock.getSuperSquadWins (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._Battle2StatsBlock (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats.Comp7StatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._MaxStatsBlock (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats.Comp7VehiclesDossiersCut — INHERITS → comp7.gui.shared.gui_items.dossier.stats.Comp7VehiclesDossiersCut (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getBattleRoyaleSoloStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getBattleRoyaleSquadStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getClanStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getCompanyStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getEpicBattleStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getEpicRandomStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getFalloutStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getFortBattlesStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getFortSortiesStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getGlobalMapStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getGlobalStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getHistoricalStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRandomStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRanked10x10Stats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRankedStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getRated7x7Stats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getTeam7x7Stats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats.getTotalStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats.VehicleDossierStats — INHERITS → gui.shared.gui_items.dossier.stats._DossierStats (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock._getStat2 (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock._getStats2Block (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getArmorUsingEfficiency (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getAvgDamageAssistedStun (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getAvgDamageBlocked (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getAvgStunNumber (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getBattlesCountVer2 (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getBattlesCountVer3 (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getBattlesCountWithStun (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedEfficiency (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedEfficiencyWithStan (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedRadio (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedStun (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageAssistedTrack (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getDamageBlockedByArmor (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getHeHits (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getHeHitsReceived (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getNoDamageShotsReceived (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getOriginalXP (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getPierced (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getPiercedReceived (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getPotentialDamageReceived (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getRecord (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getShotsReceived (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock.getStunNumber (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Battle2StatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._StatsBlockAbstract (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgDamage (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgDamageReceived (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgEnemiesSpotted (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgFrags (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getAvgXP (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getCapturePoints (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDamageDealt (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDamageEfficiency (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDamageReceived (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDeathsCount (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getDroppedCapturePoints (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getFrags8p (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getFragsCount (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getFragsEfficiency (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getHitsCount (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getHitsEfficiency (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getShotsCount (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getSpottedEnemiesCount (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getSurvivalEfficiency (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getSurvivedBattlesCount (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getWinAndSurvived (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock.getXP (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._BattleStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._CommonBattleStatsBlock (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut._asdict (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut._make (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut._replace (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut — DECLARES_PROPERTY → comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut.battlesCount (Runtime property descriptor)
- comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut — DECLARES_PROPERTY → comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut.prestigePoints (Runtime property descriptor)
- comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut — DECLARES_PROPERTY → comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut.wins (Runtime property descriptor)
- comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut — DECLARES_PROPERTY → comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut.xp (Runtime property descriptor)
- comp7.gui.shared.gui_items.dossier.stats._Comp7VehiclesDossiersCut — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock.getMaxDamage (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock.getMaxFrags (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock.getMaxXp (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._MaxStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._StatsMaxBlock (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock.getMaxDamageVehicle (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock.getMaxFragsVehicle (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock.getMaxXpVehicle (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._MaxVehicleStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._StatsMaxBlock (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._getBattlesStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._getVehDossiersCut (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock._packVehicle (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getBattlesStats (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getMarkOfMasteryForVehicle (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getMarksOfMastery (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock — DECLARES_METHOD → comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock.getVehicles (Runtime class dictionary)
- comp7.gui.shared.gui_items.dossier.stats._VehiclesStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._StatsBlockAbstract (Runtime class __bases__)
- comp7.gui.shared.gui_items.dossier.stats — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.shared.gui_items.dossier.stats — IMPORTS → logging (Runtime module namespace reference)
- comp7.gui.shared.gui_items.dossier.stats — IMPORTS → math (Runtime module namespace reference)
- comp7.gui.shared.gui_items.dossier.stats — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:16Z | runtime_introspection | Read-only REPL inventory: 155 symbols and 158 relationships.
