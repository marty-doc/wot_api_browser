# comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils runtime API

- Module: comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:09Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "AVERAGE_SECTION_COMP7_FIELDS", 
    "AVERAGE_SECTION_COMP7_VEHICLE_FIELDS", 
    "COMMON_SECTION_COMP7_FIELDS", 
    "COMMON_SECTION_COMP7_VEHICLE_FIELDS", 
    "COMP7_STATISTICS_LAYOUT", 
    "COMP7_VEHICLE_STATISTICS_LAYOUT", 
    "DetailedStatisticsUtils", 
    "PROFILE", 
    "ProfileUtils", 
    "RECORD_SECTION_COMP7_FIELDS", 
    "RECORD_SECTION_COMP7_VEHICLE_FIELDS", 
    "_AvgAssistedStunDmgComp7Field", 
    "_AvgPoiCapturedField", 
    "_AvgPrestigePointsField", 
    "_AvgRoleSkillUsedField", 
    "_MaxEquipmentDamageDealtField", 
    "_MaxHealthRepairField", 
    "_MaxPrestigePointsField", 
    "_MaxWinSeriesField", 
    "_PoiCapturedField", 
    "_avgAssignedDmgComp7Field", 
    "absolute_import", 
    "backport", 
    "commonProfileUtils"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.DetailedStatisticsUtils

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getDetailedDataObject", 
    "getStatistics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.DetailedStatisticsUtils.getDetailedDataObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.DetailedStatisticsUtils", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "label", 
      "value", 
      "tooltip", 
      "tooltipData"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.DetailedStatisticsUtils.getStatistics

- Kind: method
- Signature: (targetData, isCurrentUser, layout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.DetailedStatisticsUtils", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "targetData", 
      "isCurrentUser", 
      "layout"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.PROFILE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 693, 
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

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.PROFILE.get_ranked_season_lbl

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.PROFILE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/PROFILE.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.PROFILE.profile_dropdown_labels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.PROFILE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/PROFILE.py", 
    "first_line": 734, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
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

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.createToolTipData

- Kind: method
- Signature: (bodyParamsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bodyParamsList"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1064, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.formatEfficiency

- Kind: method
- Signature: (coeff2, valueReceiveFunction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "coeff2", 
      "valueReceiveFunction"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1001, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.formatFloatPercent

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getAvailableValueStr

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getAvgDamageBlockedValue

- Kind: method
- Signature: (targetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "targetData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getEfficiencyPercent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "dividend", 
      "delimiter", 
      "unavailableValue"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getFormattedWinsEfficiency

- Kind: method
- Signature: (targetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "targetData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 995, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getIconPath

- Kind: method
- Signature: (icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "icon"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getLabelDataObject

- Kind: method
- Signature: (label, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "label", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getLabelViewTypeDataObject

- Kind: method
- Signature: (label, data, viewType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "label", 
      "data", 
      "viewType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getRecordTooltipDataByVehicle

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getTotalBattlesHeaderParam

- Kind: method
- Signature: (targetData, description, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "targetData", 
      "description", 
      "tooltip"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getValueOrUnavailable

- Kind: method
- Signature: (targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "targetValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getVehicleRecordTooltipData

- Kind: method
- Signature: (cls, getValueMethod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "getValueMethod"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.packLditItemData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "text", 
      "description", 
      "tooltip", 
      "icon", 
      "tooltipData"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.packProfileCommonInfo

- Kind: method
- Signature: (targetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "targetData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 969, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.packProfileDossierInfo

- Kind: method
- Signature: (cls, targetData, accountDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "targetData", 
      "accountDossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgAssistedStunDmgComp7Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getOtherStrings", 
    "_getSelfStrings"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgAssistedStunDmgComp7Field._getOtherStrings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgAssistedStunDmgComp7Field", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/profile_utils.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgAssistedStunDmgComp7Field._getSelfStrings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgAssistedStunDmgComp7Field", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/profile_utils.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgPoiCapturedField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgPoiCapturedField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgPoiCapturedField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/profile_utils.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgPrestigePointsField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgPrestigePointsField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgPrestigePointsField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/profile_utils.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgRoleSkillUsedField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgRoleSkillUsedField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgRoleSkillUsedField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/profile_utils.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_MaxEquipmentDamageDealtField__getVehicle", 
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField._MaxEquipmentDamageDealtField__getVehicle

- Kind: method
- Signature: (self, targetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/profile_utils.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/profile_utils.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField._buildTooltipData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/profile_utils.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_MaxHealthRepairField__getVehicle", 
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField._MaxHealthRepairField__getVehicle

- Kind: method
- Signature: (self, targetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/profile_utils.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/profile_utils.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField._buildTooltipData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/profile_utils.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_MaxPrestigePointsField__getVehicle", 
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField._MaxPrestigePointsField__getVehicle

- Kind: method
- Signature: (self, targetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/profile_utils.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/profile_utils.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField._buildTooltipData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/profile_utils.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxWinSeriesField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxWinSeriesField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxWinSeriesField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/profile_utils.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._PoiCapturedField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._PoiCapturedField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._PoiCapturedField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/profile_utils.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._avgAssignedDmgComp7Field

- Kind: function
- Signature: (targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/profile_utils.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.DetailedStatisticsUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.DetailedStatisticsUtils.getDetailedDataObject (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.DetailedStatisticsUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.DetailedStatisticsUtils.getStatistics (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.DetailedStatisticsUtils — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.PROFILE — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.PROFILE.get_ranked_season_lbl (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.PROFILE — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.PROFILE.profile_dropdown_labels (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.PROFILE — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.createToolTipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.formatEfficiency (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.formatFloatPercent (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getAvailableValueStr (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getAvgDamageBlockedValue (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getEfficiencyPercent (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getFormattedWinsEfficiency (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getIconPath (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getLabelDataObject (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getLabelViewTypeDataObject (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getRecordTooltipDataByVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getTotalBattlesHeaderParam (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getValueOrUnavailable (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.getVehicleRecordTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.packLditItemData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.packProfileCommonInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils.packProfileDossierInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils.ProfileUtils — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgAssistedStunDmgComp7Field — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgAssistedStunDmgComp7Field._getOtherStrings (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgAssistedStunDmgComp7Field — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgAssistedStunDmgComp7Field._getSelfStrings (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgAssistedStunDmgComp7Field — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgPoiCapturedField — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgPoiCapturedField._buildData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgPoiCapturedField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgPrestigePointsField — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgPrestigePointsField._buildData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgPrestigePointsField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgRoleSkillUsedField — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgRoleSkillUsedField._buildData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._AvgRoleSkillUsedField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField._MaxEquipmentDamageDealtField__getVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField._buildData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField._buildTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxEquipmentDamageDealtField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField._MaxHealthRepairField__getVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField._buildData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField._buildTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxHealthRepairField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField._MaxPrestigePointsField__getVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField._buildData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField._buildTooltipData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxPrestigePointsField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxWinSeriesField — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxWinSeriesField._buildData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._MaxWinSeriesField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._PoiCapturedField — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._PoiCapturedField._buildData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils._PoiCapturedField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils — IMPORTS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils (Runtime module namespace reference)
- comp7.gui.Scaleform.daapi.view.lobby.profile.profile_utils — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:09Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 51 relationships.
