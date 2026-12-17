# gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:39:21Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ProfileAchievementSectionMeta", 
    "ProfileSection"
  ]
}

### gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileAchievementSectionMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "as_setRareAchievementDataS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileSection.ProfileSection"
  ]
}

### gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileAchievementSectionMeta.as_setRareAchievementDataS

- Kind: method
- Signature: (self, rareID, rareIconId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileAchievementSectionMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rareID", 
      "rareIconId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ProfileAchievementSectionMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection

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

### gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection._ProfileSection__getData

- Kind: method
- Signature: (self, battleType, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection", 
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

### gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection._ProfileSection__initHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection", 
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

### gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection._ProfileSection__receiveDossier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection", 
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

### gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection", 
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

### gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection._formIconLabelInitObject

- Kind: method
- Signature: (self, i18key, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection", 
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

### gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection._getNecessaryStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection", 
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

### gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection._getTotalStatsBlock

- Kind: method
- Signature: (cls, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection", 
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

### gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection._makeBattleTypesDropDown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection", 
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

### gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection", 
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

### gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection._receiveFortDossier

- Kind: method
- Signature: (self, accountDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection", 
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

### gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection._sendAccountData

- Kind: method
- Signature: (self, targetData, accountDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection", 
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

### gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection.invokeUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection", 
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

### gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection"
}

### gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection.onSectionActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection", 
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

### gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection.onSectionDeactivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection", 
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

### gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection.requestDossier

- Kind: method
- Signature: (self, bType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection", 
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

### gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection.setActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileAchievementSectionMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileAchievementSectionMeta.as_setRareAchievementDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileAchievementSectionMeta — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileSection.ProfileSection (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection._ProfileSection__getData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection._ProfileSection__initHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection._ProfileSection__receiveDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection._formIconLabelInitObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection._getNecessaryStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection._getTotalStatsBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection._makeBattleTypesDropDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection._receiveFortDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection._sendAccountData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection.invokeUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection.onSectionActivated (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection.onSectionDeactivated (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection.requestDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection.isActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileSection — INHERITS → gui.Scaleform.daapi.view.meta.ProfileSectionMeta.ProfileSectionMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:39:21Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 20 relationships.
