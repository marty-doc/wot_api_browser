# gui.impl.lobby.pet_system.event_view runtime API

- Module: gui.impl.lobby.pet_system.event_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:50Z
- Symbols: 181
- Resources: 0

## Runtime symbols

### gui.impl.lobby.pet_system.event_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BigWorld", 
    "CreditsBonus", 
    "EventView", 
    "EventViewModel", 
    "EventViewWindow", 
    "GoodiesBonus", 
    "ILobbyContext", 
    "IPetSystemController", 
    "ISystemMessages", 
    "ItemsBonus", 
    "PetEvent", 
    "R", 
    "SCH_CLIENT_MSG_TYPE", 
    "ViewComponent", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowStatus", 
    "backport", 
    "dependency", 
    "getDefaultBonusPacker", 
    "getNonQuestBonuses", 
    "packBonusModelAndTooltipData", 
    "pet_constants", 
    "typing"
  ]
}

### gui.impl.lobby.pet_system.event_view.CreditsBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getIcon", 
    "getIconLabel", 
    "getList", 
    "getTooltipIcon", 
    "hasIconFormat", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.IntegralBonus"
  ]
}

### gui.impl.lobby.pet_system.event_view.CreditsBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.CreditsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.CreditsBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.CreditsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.CreditsBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.CreditsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.CreditsBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.CreditsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.CreditsBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.CreditsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.CreditsBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.CreditsBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.EventView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.pet_system.event_view.PetEvent"
  ]
}

### gui.impl.lobby.pet_system.event_view.EventView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.EventView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.EventView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.EventView"
}

### gui.impl.lobby.pet_system.event_view.EventViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getEventId", 
    "getEventType", 
    "getRewards", 
    "getRewardsType", 
    "onClose", 
    "setEventId", 
    "setEventType", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.pet_system.event_view.EventViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.EventViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/event_view_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.EventViewModel.getEventId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.EventViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/event_view_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.EventViewModel.getEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.EventViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/event_view_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.EventViewModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.EventViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/event_view_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.EventViewModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.EventViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/event_view_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.EventViewModel.setEventId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.EventViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/event_view_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.EventViewModel.setEventType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.EventViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/event_view_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.EventViewModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.EventViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/event_view_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.EventViewWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_onFocus", 
    "show"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.pet_system.event_view.EventViewWindow._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.EventViewWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.EventViewWindow.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.EventViewWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focus"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.GoodiesBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "GOODIES", 
    "_GoodiesBonus__getCommonAwardsVOs", 
    "_GoodiesBonus__itemTooltip", 
    "_GoodiesBonus__makeBoosterVO", 
    "_getGoodies", 
    "_getWrappedBonusList", 
    "format", 
    "formattedList", 
    "getBoosters", 
    "getDemountKits", 
    "getDiscounts", 
    "getList", 
    "getMentoringLicenses", 
    "getRecertificationForms", 
    "getWrappedLootBoxesBonusList", 
    "goodiesCache", 
    "hasIconFormat", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### gui.impl.lobby.pet_system.event_view.GoodiesBonus._GoodiesBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "iconSize", 
      "align", 
      "withCounts"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small", 
      "right", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.GoodiesBonus._GoodiesBonus__itemTooltip

- Kind: method
- Signature: (booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "booster"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1987, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.GoodiesBonus._GoodiesBonus__makeBoosterVO

- Kind: method
- Signature: (booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "booster"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.GoodiesBonus._getGoodies

- Kind: method
- Signature: (self, goodieGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieGetter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.GoodiesBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.GoodiesBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.GoodiesBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.GoodiesBonus.getBoosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.GoodiesBonus.getDemountKits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.GoodiesBonus.getDiscounts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.GoodiesBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1835, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.GoodiesBonus.getMentoringLicenses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.GoodiesBonus.getRecertificationForms

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1797, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.GoodiesBonus.getWrappedLootBoxesBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.GoodiesBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.GoodiesBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1965, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "addPetDev", 
    "addSynergyDev", 
    "buyPet", 
    "canInteractInHangar", 
    "changePet", 
    "checkBonusCapsForPetBonus", 
    "commandSender", 
    "getActiveEvent", 
    "getActivePet", 
    "getAvailableBonuses", 
    "getAvailableNames", 
    "getBonusConfig", 
    "getGeneralConfig", 
    "getPetEventConfig", 
    "getPetIDInHangar", 
    "getPetSynergyConfig", 
    "getPetsConfig", 
    "getPetsPromoConfig", 
    "getStateBehavior", 
    "getUnlockedAndPromoPets", 
    "getUnlockedPets", 
    "haveActivePromotion", 
    "isEnabled", 
    "isFirstClickEnable", 
    "isInEventFullscreen", 
    "isInStorage", 
    "isPetInHangarPromoting", 
    "onStorageEntered", 
    "onStorageExited", 
    "onUpdateActivePet", 
    "onUpdateAppliedBonus", 
    "onUpdateCanInteractInHangar", 
    "onUpdateEventData", 
    "onUpdatePrefab", 
    "onUpdateSynergy", 
    "onUpdateUnlockedPetsIDs", 
    "petInHangar", 
    "petProxy", 
    "requester", 
    "selectActivePet", 
    "selectPetName", 
    "selectPetStateBehavior", 
    "sendFirstClick", 
    "showEventView", 
    "storageProxy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.addPetDev

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.addSynergyDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "synergyPoints", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.buyPet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.canInteractInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.changePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.checkBonusCapsForPetBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.commandSender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getActiveEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getActivePet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getAvailableBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getAvailableNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getGeneralConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getPetEventConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getPetIDInHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getPetSynergyConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getPetsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getPetsPromoConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getStateBehavior

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getUnlockedAndPromoPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getUnlockedPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.haveActivePromotion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.isFirstClickEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.isInEventFullscreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.isInStorage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.isPetInHangarPromoting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.onStorageEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.onStorageExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.petInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.petProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.selectActivePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.selectPetName

- Kind: method
- Signature: (self, petID, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "petID", 
      "nameID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.selectPetStateBehavior

- Kind: method
- Signature: (self, stateBehavior)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateBehavior"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.sendFirstClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.showEventView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isFullScreen"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.storageProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.event_view.ISystemMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.pet_system.event_view.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.ISystemMessages"
}

### gui.impl.lobby.pet_system.event_view.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ISystemMessages", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.pet_system.event_view.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ISystemMessages", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "text", 
      "type", 
      "priority", 
      "messageData", 
      "savedData"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ItemsBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ItemsBonus__getCommonAwardsVOs", 
    "_getWrappedBonusList", 
    "format", 
    "getItems", 
    "getLightViewModelData", 
    "getList", 
    "hasIconFormat", 
    "makeItemTooltip", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### gui.impl.lobby.pet_system.event_view.ItemsBonus._ItemsBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ItemsBonus", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "iconSize", 
      "align", 
      "withCounts"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small", 
      "right", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ItemsBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ItemsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ItemsBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ItemsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ItemsBonus.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ItemsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ItemsBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ItemsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1756, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ItemsBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ItemsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ItemsBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ItemsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ItemsBonus.makeItemTooltip

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ItemsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ItemsBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ItemsBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.PetEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_PetEvent__getRewards", 
    "_PetEvent__lobbyContext", 
    "_PetEvent__petController", 
    "_PetEvent__pushCreditsNotification", 
    "_PetEvent__pushGoodieNotification", 
    "_PetEvent__pushItemNotification", 
    "_PetEvent__systemMessages", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onClose", 
    "_onLoading", 
    "_onServerSettingsChanged", 
    "_pushRewardNotification", 
    "_updateData", 
    "_updateRewards", 
    "createToolTip", 
    "getTooltipData"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.pet_system.event_view.PetEvent._PetEvent__getRewards

- Kind: method
- Signature: (rewardsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rewardsData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.PetEvent._PetEvent__pushCreditsNotification

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.PetEvent._PetEvent__pushGoodieNotification

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.PetEvent._PetEvent__pushItemNotification

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.PetEvent._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.PetEvent._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.PetEvent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.pet_system.event_view.PetEvent._onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.PetEvent._pushRewardNotification

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewards"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.PetEvent._updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.PetEvent._updateRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.PetEvent.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.PetEvent.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/event_view.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "ACHIEVEMENTS20_EARNING_SM_TYPE", 
    "ACHIEVEMENTS20_SM_TYPE", 
    "ACTION_NOTIFY_TYPE", 
    "AOGAS_NOTIFY_TYPE", 
    "BATTLE_MATTERS_BATTLE_AWARD", 
    "BATTLE_MATTERS_TOKEN_AWARD", 
    "BLUEPRINTS_CONVERT_SALE", 
    "COLLECTOR20_REWARD_RECEIVED", 
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "FREE_XP_RESERVE_SWITCH", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "GF_SM_TYPE", 
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "INTEGRATED_AUCTION_LOST_RATE", 
    "KOREA_PARENTAL_CONTROL_TYPE", 
    "MAPBOX_EVENT_ENDED", 
    "MAPBOX_EVENT_STARTED", 
    "MAPBOX_PROGRESSION_REWARD", 
    "MAPBOX_SURVEY_AVAILABLE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "PERSONAL_RESERVES_FIRST_LOGIN", 
    "PERSONAL_RESERVES_SOON_EXPIRATION", 
    "PET_SYSTEM_EVENT_CREDITS_AWARD", 
    "PET_SYSYEM_EVENT_ITEMS_AWARD", 
    "PREMIUM_ACCOUNT_EXPIRY_MSG", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "SYS_MSG_TYPE", 
    "TECH_TREE_ACTION_DISCOUNT", 
    "WINBACK_BATTLERESULTS_REWARD", 
    "WINBACK_SELECTABLE_REWARD", 
    "WOTPLUS_FEATURE_DISABLED", 
    "WOTPLUS_SUBSCRIPTION_UNLOCKED", 
    "WOTPLUS_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.pet_system.event_view.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent"
}

### gui.impl.lobby.pet_system.event_view.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent"
}

### gui.impl.lobby.pet_system.event_view.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.pet_system.event_view.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.pet_system.event_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.WindowImpl"
}

### gui.impl.lobby.pet_system.event_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.event_view.WindowImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.WindowImpl"
}

### gui.impl.lobby.pet_system.event_view.WindowStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.pet_system.event_view.getDefaultBonusPacker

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
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "name", 
      "value", 
      "bonusesDict", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.event_view.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "bonuses", 
      "bonusModelsList", 
      "tooltipData", 
      "packer", 
      "showAttachmentsSets"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/common/view_helpers.py", 
    "first_line": 21, 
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

- gui.impl.lobby.pet_system.event_view.CreditsBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.CreditsBonus.getIcon (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.CreditsBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.CreditsBonus.getIconLabel (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.CreditsBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.CreditsBonus.getList (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.CreditsBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.CreditsBonus.getTooltipIcon (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.CreditsBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.CreditsBonus.hasIconFormat (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.CreditsBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.CreditsBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.CreditsBonus — INHERITS → gui.server_events.bonuses.IntegralBonus (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.EventViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.EventViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.EventViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.EventViewModel.getEventId (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.EventViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.EventViewModel.getEventType (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.EventViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.EventViewModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.EventViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.EventViewModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.EventViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.EventViewModel.setEventId (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.EventViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.EventViewModel.setEventType (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.EventViewModel — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.EventViewModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.EventViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.EventViewWindow — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.EventViewWindow._onFocus (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.EventViewWindow — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.EventViewWindow.show (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.EventViewWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.EventView — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.EventView._getEvents (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.EventView — DECLARES_PROPERTY → gui.impl.lobby.pet_system.event_view.EventView.viewModel (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.EventView — INHERITS → gui.impl.lobby.pet_system.event_view.PetEvent (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.GoodiesBonus._GoodiesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.GoodiesBonus._GoodiesBonus__itemTooltip (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.GoodiesBonus._GoodiesBonus__makeBoosterVO (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.GoodiesBonus._getGoodies (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.GoodiesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.GoodiesBonus.format (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.GoodiesBonus.formattedList (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.GoodiesBonus.getBoosters (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.GoodiesBonus.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.GoodiesBonus.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.GoodiesBonus.getList (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.GoodiesBonus.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.GoodiesBonus.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.GoodiesBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.GoodiesBonus.hasIconFormat (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.GoodiesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.pet_system.event_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.pet_system.event_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.buyPet (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.changePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.IPetSystemController.showEventView (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.event_view.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.event_view.IPetSystemController.commandSender (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.event_view.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.event_view.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.event_view.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.event_view.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.event_view.IPetSystemController.petProxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.event_view.IPetSystemController.requester (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.event_view.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.IPetSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.ISystemMessages — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ISystemMessages.destroy (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ISystemMessages — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ISystemMessages.init (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ISystemMessages — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ISystemMessages — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ISystemMessages — DECLARES_PROPERTY → gui.impl.lobby.pet_system.event_view.ISystemMessages.proto (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.ItemsBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ItemsBonus._ItemsBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ItemsBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ItemsBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ItemsBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ItemsBonus.format (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ItemsBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ItemsBonus.getItems (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ItemsBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ItemsBonus.getLightViewModelData (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ItemsBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ItemsBonus.getList (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ItemsBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ItemsBonus.hasIconFormat (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ItemsBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ItemsBonus.makeItemTooltip (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ItemsBonus — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ItemsBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ItemsBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.PetEvent._PetEvent__getRewards (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.PetEvent._PetEvent__pushCreditsNotification (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.PetEvent._PetEvent__pushGoodieNotification (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.PetEvent._PetEvent__pushItemNotification (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.PetEvent._getEvents (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.PetEvent._onClose (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.PetEvent._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.PetEvent._onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.PetEvent._pushRewardNotification (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.PetEvent._updateData (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.PetEvent._updateRewards (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.PetEvent.createToolTip (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.PetEvent.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.SCH_CLIENT_MSG_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.pet_system.event_view.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.pet_system.event_view.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.event_view.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.pet_system.event_view.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.pet_system.event_view.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.pet_system.event_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.pet_system.event_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.pet_system.event_view — IMPORTS → pet_system_common.pet_constants (Runtime module namespace reference)
- gui.impl.lobby.pet_system.event_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:50Z | runtime_introspection | Read-only REPL inventory: 181 symbols and 182 relationships.
