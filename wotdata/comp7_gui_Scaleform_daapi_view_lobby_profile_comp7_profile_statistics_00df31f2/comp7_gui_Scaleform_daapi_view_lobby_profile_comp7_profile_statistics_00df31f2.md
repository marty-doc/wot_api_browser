# comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics runtime API

- Module: comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:07Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "Comp7ProfileStatistics", 
    "PROFILE_DROPDOWN_KEYS", 
    "ProfileStatistics", 
    "absolute_import", 
    "getBattleHandlers", 
    "getComp7SeasonManagers", 
    "getComp7StatisticsVO"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.Comp7ProfileStatistics

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_makeBattleTypesDropDown", 
    "_setStatisticsVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.Comp7ProfileStatistics._makeBattleTypesDropDown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.Comp7ProfileStatistics", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "accountDossier", 
      "forVehiclesPage"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/comp7_profile_statistics.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.Comp7ProfileStatistics._setStatisticsVO

- Kind: method
- Signature: (self, targetData, accountDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.Comp7ProfileStatistics", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "accountDossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/comp7_profile_statistics.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.PROFILE_DROPDOWN_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ProfileStatistics__rankedController", 
    "_ProfileStatistics__updateStaticDropdownData", 
    "_dispose", 
    "_getNecessaryStats", 
    "_populate", 
    "_receiveFortDossier", 
    "_sendAccountData", 
    "_setInitData", 
    "_setStatisticsVO", 
    "lobbyContext", 
    "onCompletedSeasonsInfoChanged", 
    "requestDossier", 
    "setSeason", 
    "showPlayersStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileStatisticsMeta"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._ProfileStatistics__updateStaticDropdownData

- Kind: method
- Signature: (cls, vo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileStatistics.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileStatistics.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._getNecessaryStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDossier"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileStatistics.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileStatistics.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._receiveFortDossier

- Kind: method
- Signature: (self, accountDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileStatistics.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._sendAccountData

- Kind: method
- Signature: (self, targetData, accountDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "accountDossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileStatistics.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._setInitData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDossier"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileStatistics.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._setStatisticsVO

- Kind: method
- Signature: (self, targetData, accountDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "accountDossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileStatistics.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics.onCompletedSeasonsInfoChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileStatistics.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics.requestDossier

- Kind: method
- Signature: (self, bType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileStatistics.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics.setSeason

- Kind: method
- Signature: (self, seasonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileStatistics.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics.showPlayersStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileStatistics.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.getBattleHandlers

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
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/comp7_profile_helper.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.getComp7SeasonManagers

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
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/seasons_manager.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.getComp7StatisticsVO

- Kind: function
- Signature: (battlesType, targetData, accountDossier, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "battlesType", 
      "targetData", 
      "accountDossier", 
      "isCurrentUser"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 72, 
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

- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.Comp7ProfileStatistics — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.Comp7ProfileStatistics._makeBattleTypesDropDown (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.Comp7ProfileStatistics — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.Comp7ProfileStatistics._setStatisticsVO (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.Comp7ProfileStatistics — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.PROFILE_DROPDOWN_KEYS — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._ProfileStatistics__updateStaticDropdownData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._dispose (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._getNecessaryStats (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._populate (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._receiveFortDossier (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._sendAccountData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._setInitData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._setStatisticsVO (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics.onCompletedSeasonsInfoChanged (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics.requestDossier (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics.setSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics.showPlayersStats (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics — INHERITS → gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileStatisticsMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:07Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 17 relationships.
