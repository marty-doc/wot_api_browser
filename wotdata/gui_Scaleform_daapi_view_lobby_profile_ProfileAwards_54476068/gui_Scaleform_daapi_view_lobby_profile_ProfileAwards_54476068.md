# gui.Scaleform.daapi.view.lobby.profile.ProfileAwards runtime API

- Module: gui.Scaleform.daapi.view.lobby.profile.ProfileAwards
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:32:58Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.profile.ProfileAwards

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AchievementsUtils", 
    "IMAGE_TYPE", 
    "PROFILE", 
    "ProfileAwards", 
    "ProfileAwardsMeta", 
    "absolute_import", 
    "dumpDossier", 
    "i18n"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.AchievementsUtils

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getBattleResultAchievementData", 
    "getCommonAchievementData", 
    "getCounterType", 
    "packAchievement", 
    "packAchievementList"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.AchievementsUtils.getBattleResultAchievementData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.AchievementsUtils", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "achievement", 
      "aType", 
      "customData", 
      "isUnique"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/AchievementsUtils.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.AchievementsUtils.getCommonAchievementData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.AchievementsUtils", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "achievement", 
      "dossierType", 
      "dossierCompDescr", 
      "iconAlpha"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/AchievementsUtils.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.AchievementsUtils.getCounterType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.AchievementsUtils", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "achievement", 
      "defaultSeriesCounter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/AchievementsUtils.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.AchievementsUtils.packAchievement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.AchievementsUtils", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "achievement", 
      "dossierType", 
      "dossierCompDescr", 
      "isDossierForCurrentUser", 
      "defaultShowProgress", 
      "defaultSeriesCounter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/AchievementsUtils.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.AchievementsUtils.packAchievementList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.AchievementsUtils", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "target", 
      "dossierType", 
      "dossierCompactDescriptor", 
      "isDossierForCurrentUser", 
      "defaultShowProgress", 
      "defaultSeriesCounter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/AchievementsUtils.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.IMAGE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "IT_180X180", 
    "IT_67X71"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.PROFILE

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

### gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.PROFILE.get_ranked_season_lbl

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.PROFILE", 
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

### gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.PROFILE.profile_dropdown_labels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.PROFILE", 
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

### gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ProfileAwards__packProviderItem", 
    "_dispose", 
    "_getTotalStatsBlock", 
    "_onRareImageReceived", 
    "_populate", 
    "_sendAccountData", 
    "setFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAwardsMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards._ProfileAwards__packProviderItem

- Kind: method
- Signature: (key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileAwards.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileAwards.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards._getTotalStatsBlock

- Kind: method
- Signature: (cls, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileAwards.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards._onRareImageReceived

- Kind: method
- Signature: (self, imgType, rareID, imageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "imgType", 
      "rareID", 
      "imageData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileAwards.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileAwards.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards._sendAccountData

- Kind: method
- Signature: (self, targetData, accountDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "accountDossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileAwards.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards.setFilter

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileAwards.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwardsMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwardsMeta.setFilter

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwardsMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ProfileAwardsMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.dumpDossier

- Kind: function
- Signature: (dossierItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dossierItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.i18n

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "makeString"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.i18n.makeString

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.i18n", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/web_stubs.py", 
    "first_line": 3, 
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

- gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.AchievementsUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.AchievementsUtils.getBattleResultAchievementData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.AchievementsUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.AchievementsUtils.getCommonAchievementData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.AchievementsUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.AchievementsUtils.getCounterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.AchievementsUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.AchievementsUtils.packAchievement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.AchievementsUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.AchievementsUtils.packAchievementList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.AchievementsUtils — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.IMAGE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.PROFILE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.PROFILE.get_ranked_season_lbl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.PROFILE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.PROFILE.profile_dropdown_labels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.PROFILE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwardsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwardsMeta.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwardsMeta — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards._ProfileAwards__packProviderItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards._getTotalStatsBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards._onRareImageReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards._sendAccountData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.ProfileAwards — INHERITS → gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAwardsMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.i18n — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAwards.i18n.makeString (Runtime class dictionary)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:32:58Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 21 relationships.
