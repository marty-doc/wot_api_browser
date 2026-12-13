# comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos runtime API

- Module: comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:15Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "COMP7_STATISTICS_LAYOUT", 
    "PROFILE", 
    "PROFILE_DROPDOWN_KEYS", 
    "PUtils", 
    "ProfileComp7StatisticsVO", 
    "ProfileDictStatisticsVO", 
    "R", 
    "absolute_import", 
    "backport", 
    "formatChartsData", 
    "getComp7StatisticsVO", 
    "getDetailedStatisticsData", 
    "getVehStatsByNation", 
    "getVehStatsByTypes", 
    "packAvgDmgLditItemData"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 697, 
  "attribute_names": [
    "PROFILE_DROPDOWN_BATTLESTYPE", 
    "PROFILE_DROPDOWN_EXISTENCE", 
    "PROFILE_DROPDOWN_LABELS_ALL", 
    "PROFILE_DROPDOWN_LABELS_BATTLEROYALESOLO", 
    "PROFILE_DROPDOWN_LABELS_BATTLEROYALESQUAD", 
    "PROFILE_DROPDOWN_LABELS_CLAN", 
    "PROFILE_DROPDOWN_LABELS_COMP7", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_DRAGON", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_GRIFFIN", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_MANTICORE", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_PEGASUS", 
    "PROFILE_DROPDOWN_LABELS_COMP7_SEASON_1", 
    "PROFILE_DROPDOWN_LABELS_COMP7_SEASON_2", 
    "PROFILE_DROPDOWN_LABELS_COMP7_SEASON_3", 
    "PROFILE_DROPDOWN_LABELS_ENUM", 
    "PROFILE_DROPDOWN_LABELS_EPICRANDOM", 
    "PROFILE_DROPDOWN_LABELS_FALLOUT", 
    "PROFILE_DROPDOWN_LABELS_FORTIFICATIONS", 
    "PROFILE_DROPDOWN_LABELS_FORTIFICATIONS_BATTLES", 
    "PROFILE_DROPDOWN_LABELS_FORTIFICATIONS_SORTIES", 
    "PROFILE_DROPDOWN_LABELS_HISTORICAL", 
    "PROFILE_DROPDOWN_LABELS_RANDOM", 
    "PROFILE_DROPDOWN_LABELS_RANKED", 
    "PROFILE_DROPDOWN_LABELS_RANKED_10X10", 
    "PROFILE_DROPDOWN_LABELS_STATICTEAM", 
    "PROFILE_DROPDOWN_LABELS_STATICTEAM_SEASON", 
    "PROFILE_DROPDOWN_LABELS_TEAM", 
    "PROFILE_PARAMS_TOOLTIP_ACHIEVEMENTSCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_ACHIEVEMENTSCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ACHIEVEMENTSCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_ARMORUSING", 
    "PROFILE_PARAMS_TOOLTIP_ARMORUSING_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ARMORUSING_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDMG_SHORT", 
    "PROFILE_PARAMS_TOOLTIP_AVGDMG_SHORT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDMG_SHORT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGEXP", 
    "PROFILE_PARAMS_TOOLTIP_AVGEXP_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGEXP_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGEX_SHORT", 
    "PROFILE_PARAMS_TOOLTIP_AVGEX_SHORT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGEX_SHORT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGHEALTHREPAIR", 
    "PROFILE_PARAMS_TOOLTIP_AVGHEALTHREPAIR_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGHEALTHREPAIR_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGPOICAPTURED", 
    "PROFILE_PARAMS_TOOLTIP_AVGPOICAPTURED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGPOICAPTURED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGPRESTIGEPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_AVGPRESTIGEPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGPRESTIGEPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGRECEIVEDDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGRECEIVEDDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGRECEIVEDDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGROLESKILLUSED", 
    "PROFILE_PARAMS_TOOLTIP_AVGROLESKILLUSED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGROLESKILLUSED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGVICTORYPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_AVGVICTORYPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGVICTORYPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BATTLESCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_BATTLESCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BATTLESCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGELEVEL", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGELEVEL_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGELEVEL_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGERANK", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGERANK_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGERANK_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRAVGDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_BRAVGDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRAVGDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRBATTLESCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_BRBATTLESCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRBATTLESCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXEXP", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXEXP_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXEXP_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXFRAGS", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXFRAGS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXFRAGS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRWINS", 
    "PROFILE_PARAMS_TOOLTIP_BRWINS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRWINS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_CAPTUREPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_CAPTUREPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_CAPTUREPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_CLAN_SUMMARYDAMAGECOEFFICIENT", 
    "PROFILE_PARAMS_TOOLTIP_CLAN_SUMMARYDAMAGECOEFFICIENT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_CLAN_SUMMARYDAMAGECOEFFICIENT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DAMAGECOEFF", 
    "PROFILE_PARAMS_TOOLTIP_DAMAGECOEFF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DAMAGECOEFF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DESTROYCOEFF", 
    "PROFILE_PARAMS_TOOLTIP_DESTROYCOEFF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DESTROYCOEFF_HEADER", 
    "PROFILE_PARAMS_TO

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE.get_ranked_season_lbl

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE.profile_dropdown_labels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE_DROPDOWN_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ALL", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "CLAN", 
    "COMP7", 
    "COMPANY", 
    "EPIC_RANDOM", 
    "EQUIPMENT", 
    "FALLOUT", 
    "FORTIFICATIONS", 
    "FORTIFICATIONS_BATTLES", 
    "FORTIFICATIONS_SORTIES", 
    "HISTORICAL", 
    "RANKED", 
    "RANKED_10X10", 
    "STATICTEAM", 
    "STATICTEAM_SEASON", 
    "TEAM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "PERCENT_SYMBOL", 
    "UNAVAILABLE_SYMBOL", 
    "UNAVAILABLE_VALUE", 
    "VIEW_TYPE_CHARTS", 
    "VIEW_TYPE_TABLE", 
    "VIEW_TYPE_TABLES", 
    "createToolTipData", 
    "formatEfficiency", 
    "formatFloatPercent", 
    "getAvailableValueStr", 
    "getAvgDamageBlockedValue", 
    "getEfficiencyPercent", 
    "getFormattedWinsEfficiency", 
    "getIconPath", 
    "getLabelDataObject", 
    "getLabelViewTypeDataObject", 
    "getRecordTooltipDataByVehicle", 
    "getTotalBattlesHeaderParam", 
    "getValueOrUnavailable", 
    "getVehicleRecordTooltipData", 
    "itemsCache", 
    "packLditItemData", 
    "packProfileCommonInfo", 
    "packProfileDossierInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.createToolTipData

- Kind: method
- Signature: (bodyParamsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.formatEfficiency

- Kind: method
- Signature: (coeff2, valueReceiveFunction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.formatFloatPercent

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getAvailableValueStr

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getAvgDamageBlockedValue

- Kind: method
- Signature: (targetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getEfficiencyPercent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getFormattedWinsEfficiency

- Kind: method
- Signature: (targetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getIconPath

- Kind: method
- Signature: (icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getLabelDataObject

- Kind: method
- Signature: (label, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getLabelViewTypeDataObject

- Kind: method
- Signature: (label, data, viewType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getRecordTooltipDataByVehicle

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getTotalBattlesHeaderParam

- Kind: method
- Signature: (targetData, description, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getValueOrUnavailable

- Kind: method
- Signature: (targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getVehicleRecordTooltipData

- Kind: method
- Signature: (cls, getValueMethod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.packLditItemData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.packProfileCommonInfo

- Kind: method
- Signature: (targetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.packProfileDossierInfo

- Kind: method
- Signature: (cls, targetData, accountDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDetailedData", 
    "_getHeaderData", 
    "_getHeaderText"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO._getDetailedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO._getHeaderData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO._getHeaderText

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.formatChartsData

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getComp7StatisticsVO

- Kind: function
- Signature: (battlesType, targetData, accountDossier, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getDetailedStatisticsData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getVehStatsByNation

- Kind: function
- Signature: (battlesStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getVehStatsByTypes

- Kind: function
- Signature: (battlesStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.packAvgDmgLditItemData

- Kind: function
- Signature: (avgDmg)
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

- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE_DROPDOWN_KEYS — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE.get_ranked_season_lbl (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE.profile_dropdown_labels (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.createToolTipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.formatEfficiency (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.formatFloatPercent (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getAvailableValueStr (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getAvgDamageBlockedValue (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getEfficiencyPercent (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getFormattedWinsEfficiency (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getIconPath (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getLabelDataObject (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getLabelViewTypeDataObject (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getRecordTooltipDataByVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getTotalBattlesHeaderParam (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getValueOrUnavailable (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getVehicleRecordTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.packLditItemData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.packProfileCommonInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.packProfileDossierInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO._getDetailedData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO._getHeaderData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO._getHeaderText (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileComp7StatisticsVO — INHERITS → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO — INHERITS → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:15Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 28 relationships.
