# gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:38:57Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "MissionView", 
    "MissionsGroupedViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_MissionView__battleMattersController", 
    "_MissionView__filter", 
    "_MissionView__onPremiumTypeChanged", 
    "_MissionView__onUnlocksUpdate", 
    "_MissionView__rankedController", 
    "_MissionView__spaceSwitchController", 
    "_MissionView__updateEvents", 
    "_appendBlockDataToResult", 
    "_dispose", 
    "_filterMissions", 
    "_getDummy", 
    "_getQuestFilteredCountFromBlockData", 
    "_getQuestTotalCountFromBlockData", 
    "_getViewQuestFilter", 
    "_onBattleMattersStateChanged", 
    "_onEventsUpdate", 
    "_populate", 
    "dummyClicked", 
    "eventsCache", 
    "gameSession", 
    "markVisited", 
    "openMissionDetailsView", 
    "setFilters"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._MissionView__filter

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 902, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._MissionView__onPremiumTypeChanged

- Kind: method
- Signature: (self, newAcctType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newAcctType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 912, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._MissionView__onUnlocksUpdate

- Kind: method
- Signature: (self, unlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlocks"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._MissionView__updateEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._appendBlockDataToResult

- Kind: method
- Signature: (self, result, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._filterMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 836, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._getDummy

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._getQuestFilteredCountFromBlockData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._getQuestTotalCountFromBlockData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._getViewQuestFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._onBattleMattersStateChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 887, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._onEventsUpdate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView.dummyClicked

- Kind: method
- Signature: (self, clickType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clickType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView.markVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView.openMissionDetailsView

- Kind: method
- Signature: (self, eventID, blockID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventID", 
      "blockID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView.setFilters

- Kind: method
- Signature: (self, filterData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionsGroupedViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "clickActionBtn", 
    "expand", 
    "onClickButtonDetails"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionsGroupedViewMeta.clickActionBtn

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionsGroupedViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MissionsGroupedViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionsGroupedViewMeta.expand

- Kind: method
- Signature: (self, id, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionsGroupedViewMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "id", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MissionsGroupedViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionsGroupedViewMeta.onClickButtonDetails

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionsGroupedViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MissionsGroupedViewMeta.py", 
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

- gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._MissionView__filter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._MissionView__onPremiumTypeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._MissionView__onUnlocksUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._MissionView__updateEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._appendBlockDataToResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._filterMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._getDummy (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._getQuestFilteredCountFromBlockData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._getQuestTotalCountFromBlockData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._getViewQuestFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._onBattleMattersStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._onEventsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView.dummyClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView.markVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView.openMissionDetailsView (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView.setFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionView — INHERITS → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionsGroupedViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionsGroupedViewMeta.clickActionBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionsGroupedViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionsGroupedViewMeta.expand (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionsGroupedViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionsGroupedViewMeta.onClickButtonDetails (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsGroupedViewMeta.MissionsGroupedViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:38:57Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 23 relationships.
