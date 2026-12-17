# gui.Scaleform.daapi.view.meta.ProfileAwardsMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.ProfileAwardsMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:39:22Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.ProfileAwardsMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ProfileAchievementSection", 
    "ProfileAwardsMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAchievementSection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_disposeRequester", 
    "_onRareImageReceived", 
    "rareAchievesCache"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileAchievementSectionMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAchievementSection._disposeRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAchievementSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileAchievementSection.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAchievementSection._onRareImageReceived

- Kind: method
- Signature: (self, imgType, rareID, imageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAchievementSection", 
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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileAchievementSection.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAwardsMeta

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

### gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAwardsMeta.setFilter

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAwardsMeta", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAchievementSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAchievementSection._disposeRequester (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAchievementSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAchievementSection._onRareImageReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAchievementSection — INHERITS → gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileAchievementSectionMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAwardsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAwardsMeta.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAwardsMeta — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:39:22Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
