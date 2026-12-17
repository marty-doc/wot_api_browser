# gui.impl.lobby.battle_pass.battle_pass_entry_point_view runtime API

- Module: gui.impl.lobby.battle_pass.battle_pass_entry_point_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:31Z
- Symbols: 182
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BaseBattlePassEntryPointView", 
    "CurrencyBP", 
    "EVENT_BUS_SCOPE", 
    "EventsHandler", 
    "FULL_PROGRESS", 
    "IBattlePassController", 
    "IGlobalListener", 
    "IItemsCache", 
    "ISettingsCore", 
    "R", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_prbLoader", 
    "getSupportedCurrentArenaBonusType", 
    "isPostProgressionChapter", 
    "showBattlePass"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_BaseBattlePassEntryPointView__battlePass", 
    "_BaseBattlePassEntryPointView__itemsCache", 
    "_BaseBattlePassEntryPointView__onAwardViewClose", 
    "_BaseBattlePassEntryPointView__settingsCore", 
    "_addListeners", 
    "_getCurrentArenaBonusType", 
    "_getEvents", 
    "_getListeners", 
    "_getNotChosenRewardCount", 
    "_getQueueType", 
    "_getTooltip", 
    "_onChapterChanged", 
    "_onClick", 
    "_onOffersUpdated", 
    "_onPointsUpdated", 
    "_removeListeners", 
    "_start", 
    "_stop", 
    "_updateData", 
    "battlePassState", 
    "chapterID", 
    "currentLevel", 
    "cycle", 
    "freePoints", 
    "hasExtra", 
    "isBought", 
    "isChapterChosen", 
    "isCompleted", 
    "isHoliday", 
    "isPaused", 
    "isPostProgressionActive", 
    "level", 
    "onPrbEntitySwitched", 
    "progress", 
    "seasonNum"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener", 
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._BaseBattlePassEntryPointView__onAwardViewClose

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._getCurrentArenaBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._onChapterChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._onOffersUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._onPointsUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._updateData

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.battlePassState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.chapterID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.currentLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.cycle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.freePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.hasExtra

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.isBought

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.isChapterChosen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.isCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.isHoliday

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.isPaused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.seasonNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.CurrencyBP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BIT", 
    "TALER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.FULL_PROGRESS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 112, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "fromLevel", 
      "toLevel", 
      "awardType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2771, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "fromLevel", 
      "toLevel", 
      "awardType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameMode", 
      "vehCompDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameMode", 
      "vehCompDesc", 
      "needPlacesWithoutPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "29", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterID", 
      "points", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "level", 
      "awardType", 
      "needSort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "awardType", 
      "chapterId", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterId", 
      "awardType", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanGroupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isWaiting"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.getSupportedCurrentArenaBonusType

- Kind: function
- Signature: (queueType=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "queueType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_helpers.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.isPostProgressionChapter

- Kind: function
- Signature: (chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.showBattlePass

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._BaseBattlePassEntryPointView__onAwardViewClose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._addListeners (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._getCurrentArenaBonusType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._getQueueType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._getTooltip (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._onChapterChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._onClick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._onOffersUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._onPointsUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._start (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._stop (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._updateData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.battlePassState (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.chapterID (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.currentLevel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.cycle (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.freePoints (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.hasExtra (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.isBought (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.isChapterChosen (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.isCompleted (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.isHoliday (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.isPaused (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.isPostProgressionActive (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.level (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.progress (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.seasonNum (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.CurrencyBP — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler._subscribe (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:31Z | runtime_introspection | Read-only REPL inventory: 182 symbols and 184 relationships.
