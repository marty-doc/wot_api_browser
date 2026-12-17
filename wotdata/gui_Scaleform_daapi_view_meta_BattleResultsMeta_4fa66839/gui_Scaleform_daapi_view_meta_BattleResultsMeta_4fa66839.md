# gui.Scaleform.daapi.view.meta.BattleResultsMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.BattleResultsMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:37:44Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.BattleResultsMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AbstractWindowView", 
    "BattleResultsMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.BattleResultsMeta.AbstractWindowView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_populate", 
    "onTryClosing"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.BattleResultsMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleResultsMeta.AbstractWindowView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/AbstractWindowView.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleResultsMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleResultsMeta.AbstractWindowView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/AbstractWindowView.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "as_setClanEmblemS", 
    "as_setDataS", 
    "as_setIsInBattleQueueS", 
    "as_setTeamInfoS", 
    "getClanEmblem", 
    "onAppliedPremiumBonus", 
    "onResultsSharingBtnPress", 
    "onShowDetailsPremium", 
    "onShowDetailsWotPlus", 
    "onShowManageableXPScreen", 
    "saveSorting", 
    "showDogTagWindow", 
    "showEventsWindow", 
    "showProgressiveRewardView", 
    "showUnlockWindow", 
    "showVehicleStats"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.as_setClanEmblemS

- Kind: method
- Signature: (self, uid, iconTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "iconTag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.as_setIsInBattleQueueS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.as_setTeamInfoS

- Kind: method
- Signature: (self, uid, iconTag, teamName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "uid", 
      "iconTag", 
      "teamName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.getClanEmblem

- Kind: method
- Signature: (self, uid, clanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "clanID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.onAppliedPremiumBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.onResultsSharingBtnPress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.onShowDetailsPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.onShowDetailsWotPlus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.onShowManageableXPScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.saveSorting

- Kind: method
- Signature: (self, iconType, sortDirection, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "iconType", 
      "sortDirection", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.showDogTagWindow

- Kind: method
- Signature: (self, componentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.showEventsWindow

- Kind: method
- Signature: (self, questID, eventType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questID", 
      "eventType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.showProgressiveRewardView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.showUnlockWindow

- Kind: method
- Signature: (self, itemId, unlockType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemId", 
      "unlockType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.showVehicleStats

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleResultsMeta.py", 
    "first_line": 55, 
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

- gui.Scaleform.daapi.view.meta.BattleResultsMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleResultsMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleResultsMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleResultsMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleResultsMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.as_setClanEmblemS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.as_setIsInBattleQueueS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.as_setTeamInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.getClanEmblem (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.onAppliedPremiumBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.onResultsSharingBtnPress (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.onShowDetailsPremium (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.onShowDetailsWotPlus (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.onShowManageableXPScreen (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.saveSorting (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.showDogTagWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.showEventsWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.showProgressiveRewardView (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.showUnlockWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta.showVehicleStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleResultsMeta.BattleResultsMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:37:44Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 20 relationships.
