# gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:39:25Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ProfileSection", 
    "ProfileStatisticsMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ProfileSection__getData", 
    "_ProfileSection__initHandlers", 
    "_ProfileSection__receiveDossier", 
    "_dispose", 
    "_formIconLabelInitObject", 
    "_getNecessaryStats", 
    "_getTotalStatsBlock", 
    "_makeBattleTypesDropDown", 
    "_populate", 
    "_receiveFortDossier", 
    "_sendAccountData", 
    "invokeUpdate", 
    "isActive", 
    "itemsCache", 
    "lobbyContext", 
    "onSectionActivated", 
    "onSectionDeactivated", 
    "requestDossier", 
    "setActive"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ProfileSectionMeta.ProfileSectionMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection._ProfileSection__getData

- Kind: method
- Signature: (self, battleType, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleType", 
      "obj"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection._ProfileSection__initHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection._ProfileSection__receiveDossier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection._formIconLabelInitObject

- Kind: method
- Signature: (self, i18key, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "i18key", 
      "icon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection._getNecessaryStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection", 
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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection._getTotalStatsBlock

- Kind: method
- Signature: (cls, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection._makeBattleTypesDropDown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection", 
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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection._receiveFortDossier

- Kind: method
- Signature: (self, accountDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection._sendAccountData

- Kind: method
- Signature: (self, targetData, accountDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "accountDossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection.invokeUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection"
}

### gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection.onSectionActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection.onSectionDeactivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection.requestDossier

- Kind: method
- Signature: (self, bType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection.setActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileStatisticsMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_updatePlayerStatsBtnS", 
    "getData", 
    "setSeason", 
    "showPlayersStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileSection.ProfileSection"
  ]
}

### gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileStatisticsMeta.as_updatePlayerStatsBtnS

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileStatisticsMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ProfileStatisticsMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileStatisticsMeta.getData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileStatisticsMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ProfileStatisticsMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileStatisticsMeta.setSeason

- Kind: method
- Signature: (self, seasonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileStatisticsMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ProfileStatisticsMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileStatisticsMeta.showPlayersStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileStatisticsMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ProfileStatisticsMeta.py", 
    "first_line": 19, 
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

- gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection._ProfileSection__getData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection._ProfileSection__initHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection._ProfileSection__receiveDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection._formIconLabelInitObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection._getNecessaryStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection._getTotalStatsBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection._makeBattleTypesDropDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection._receiveFortDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection._sendAccountData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection.invokeUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection.onSectionActivated (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection.onSectionDeactivated (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection.requestDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection.isActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileSection — INHERITS → gui.Scaleform.daapi.view.meta.ProfileSectionMeta.ProfileSectionMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileStatisticsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileStatisticsMeta.as_updatePlayerStatsBtnS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileStatisticsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileStatisticsMeta.getData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileStatisticsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileStatisticsMeta.setSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileStatisticsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileStatisticsMeta.showPlayersStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileStatisticsMeta — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileSection.ProfileSection (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:39:25Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 23 relationships.
