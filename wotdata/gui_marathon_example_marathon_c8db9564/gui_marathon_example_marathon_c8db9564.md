# gui.marathon.example_marathon runtime API

- Module: gui.marathon.example_marathon
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:50Z
- Symbols: 96
- Resources: 0

## Runtime symbols

### gui.marathon.example_marathon

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ExampleMarathon", 
    "ExampleMarathonEvent", 
    "MarathonEvent", 
    "MarathonEventContainer", 
    "QUESTS", 
    "R", 
    "marathonCreator"
  ]
}

### gui.marathon.example_marathon.ExampleMarathon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_override"
  ], 
  "bases": [
    "gui.marathon.marathon_event_container.MarathonEventContainer"
  ]
}

### gui.marathon.example_marathon.ExampleMarathon._override

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.ExampleMarathon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/example_marathon.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.ExampleMarathonEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "createMarathonWebHandlers", 
    "entryTooltip", 
    "finishedPostfix", 
    "grindPostfix", 
    "isNeedHandlingEscape", 
    "label", 
    "packagePrefix", 
    "packageTemplate", 
    "proPostfix", 
    "tabTooltip", 
    "tokenPrefix"
  ], 
  "bases": [
    "gui.marathon.marathon_event.MarathonEvent"
  ]
}

### gui.marathon.example_marathon.ExampleMarathonEvent.createMarathonWebHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.ExampleMarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/example_marathon.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.ExampleMarathonEvent.entryTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.ExampleMarathonEvent"
}

### gui.marathon.example_marathon.ExampleMarathonEvent.finishedPostfix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.ExampleMarathonEvent"
}

### gui.marathon.example_marathon.ExampleMarathonEvent.grindPostfix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.ExampleMarathonEvent"
}

### gui.marathon.example_marathon.ExampleMarathonEvent.isNeedHandlingEscape

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.ExampleMarathonEvent"
}

### gui.marathon.example_marathon.ExampleMarathonEvent.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.ExampleMarathonEvent"
}

### gui.marathon.example_marathon.ExampleMarathonEvent.packagePrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.ExampleMarathonEvent"
}

### gui.marathon.example_marathon.ExampleMarathonEvent.packageTemplate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.ExampleMarathonEvent"
}

### gui.marathon.example_marathon.ExampleMarathonEvent.proPostfix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.ExampleMarathonEvent"
}

### gui.marathon.example_marathon.ExampleMarathonEvent.tabTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.ExampleMarathonEvent"
}

### gui.marathon.example_marathon.ExampleMarathonEvent.tokenPrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.ExampleMarathonEvent"
}

### gui.marathon.example_marathon.MarathonEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "_MarathonEvent__getHangarFlagHeaderIcon", 
    "_MarathonEvent__getHangarFlagStateIcon", 
    "_MarathonEvent__getProgress", 
    "_MarathonEvent__getRewardShownMarkKey", 
    "_MarathonEvent__getTooltip", 
    "_MarathonEvent__marathonFilterFunc", 
    "_MarathonEvent__rewardQuestsFilterFunc", 
    "_MarathonEvent__setScreenWasShown", 
    "_MarathonEvent__styleQuestFilterFunc", 
    "_eventsCache", 
    "_getQuestsWithRewards", 
    "_getRemainingRewards", 
    "_getUrl", 
    "_itemsCache", 
    "_lobbyContext", 
    "_packRewards", 
    "backBtnLabel", 
    "checkForWarnings", 
    "getClosestStatusUpdateTime", 
    "getExtraTimeToBuy", 
    "getFinishSaleTime", 
    "getHangarFlag", 
    "getMarathonDiscount", 
    "getMarathonFlagState", 
    "getMarathonPostProgress", 
    "getMarathonPostProgressionDiscount", 
    "getMarathonProgress", 
    "getMarathonQuests", 
    "getMarathonStyleUrlIgb", 
    "getMarathonVehicleUrl", 
    "getMarathonVehicleUrlIgb", 
    "getPreviewBuyBtnData", 
    "getQuestsData", 
    "getRewardsForQuestNumber", 
    "getState", 
    "getStyleQuestReward", 
    "getTokensData", 
    "getTooltipHeader", 
    "getUrl", 
    "getVehicleCrewReward", 
    "getVehiclePreviewTitleTooltip", 
    "hasIgbLink", 
    "icons", 
    "isAvailable", 
    "isEnabled", 
    "isPostRewardObtained", 
    "isRewardObtained", 
    "label", 
    "prbEntity", 
    "prefix", 
    "remainingPackedRewards", 
    "remainingRewards", 
    "rewardPostfix", 
    "setState", 
    "showFlagTooltipBottom", 
    "showRewardScreen", 
    "showRewardVideo", 
    "styleID", 
    "tabTooltip", 
    "tooltips", 
    "updateQuestsData", 
    "vehicle", 
    "vehicleID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.marathon.example_marathon.MarathonEvent._MarathonEvent__getHangarFlagHeaderIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent._MarathonEvent__getHangarFlagStateIcon

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent._MarathonEvent__getProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "progressType", 
      "prefix", 
      "postfix"
    ], 
    "code_flags": 3, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent._MarathonEvent__getRewardShownMarkKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent._MarathonEvent__getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 642, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent._MarathonEvent__marathonFilterFunc

- Kind: method
- Signature: (self, q)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "q"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent._MarathonEvent__rewardQuestsFilterFunc

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent._MarathonEvent__setScreenWasShown

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent._MarathonEvent__styleQuestFilterFunc

- Kind: method
- Signature: (self, q)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "q"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent._getQuestsWithRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent._getRemainingRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent._getUrl

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "urlType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "marathonUrl"
    ], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent._packRewards

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewards"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.backBtnLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

### gui.marathon.example_marathon.MarathonEvent.checkForWarnings

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.getClosestStatusUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.getExtraTimeToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.getFinishSaleTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.getHangarFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.getMarathonDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.getMarathonFlagState

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.getMarathonPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.getMarathonPostProgressionDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.getMarathonProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.getMarathonQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.getMarathonStyleUrlIgb

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.marathon.example_marathon.MarathonEvent.getMarathonVehicleUrl

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.marathon.example_marathon.MarathonEvent.getMarathonVehicleUrlIgb

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.marathon.example_marathon.MarathonEvent.getPreviewBuyBtnData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.getQuestsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prefix", 
      "postfix"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.getRewardsForQuestNumber

- Kind: method
- Signature: (self, questNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.getStyleQuestReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.getTokensData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prefix", 
      "postfix"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.getTooltipHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.getUrl

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.marathon.example_marathon.MarathonEvent.getVehicleCrewReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.getVehiclePreviewTitleTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.hasIgbLink

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.icons

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

### gui.marathon.example_marathon.MarathonEvent.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.isPostRewardObtained

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.isRewardObtained

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

### gui.marathon.example_marathon.MarathonEvent.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

### gui.marathon.example_marathon.MarathonEvent.prefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

### gui.marathon.example_marathon.MarathonEvent.remainingPackedRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

### gui.marathon.example_marathon.MarathonEvent.remainingRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

### gui.marathon.example_marathon.MarathonEvent.rewardPostfix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

### gui.marathon.example_marathon.MarathonEvent.setState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.showFlagTooltipBottom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

### gui.marathon.example_marathon.MarathonEvent.showRewardScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.showRewardVideo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.styleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

### gui.marathon.example_marathon.MarathonEvent.tabTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

### gui.marathon.example_marathon.MarathonEvent.tooltips

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

### gui.marathon.example_marathon.MarathonEvent.updateQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEvent.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

### gui.marathon.example_marathon.MarathonEvent.vehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.example_marathon.MarathonEvent"
}

### gui.marathon.example_marathon.MarathonEventContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "_override", 
    "getGroupStartFinishTime", 
    "getGroupTimeInterval", 
    "getQuestStartFinishTime", 
    "getQuestTimeInterval", 
    "getTimeFromGroupStart", 
    "setGroup", 
    "setPostRewardObtained", 
    "setQuest", 
    "setRewardObtained", 
    "setState", 
    "vehicleID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.marathon.example_marathon.MarathonEventContainer._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEventContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_container.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEventContainer._override

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEventContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_container.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEventContainer.getGroupStartFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEventContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_container.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEventContainer.getGroupTimeInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEventContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_container.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEventContainer.getQuestStartFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEventContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_container.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEventContainer.getQuestTimeInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEventContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_container.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEventContainer.getTimeFromGroupStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEventContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_container.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEventContainer.setGroup

- Kind: method
- Signature: (self, groups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEventContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groups"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_container.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEventContainer.setPostRewardObtained

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEventContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_container.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEventContainer.setQuest

- Kind: method
- Signature: (self, quests, currentStep)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEventContainer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "quests", 
      "currentStep"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_container.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEventContainer.setRewardObtained

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEventContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_container.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.MarathonEventContainer.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.MarathonEventContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_event_container.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.QUESTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1726, 
  "attribute_names": [
    "ACTION_AUTO_BERTHSPRICES", 
    "ACTION_AUTO_CALENDAR", 
    "ACTION_AUTO_CHANGEROLECOST", 
    "ACTION_AUTO_CLANCREATIONCOST", 
    "ACTION_AUTO_CREDITSDROPSKILLSCOST", 
    "ACTION_AUTO_CREDITSTANKMANCOST", 
    "ACTION_AUTO_DROPSKILLS_MIXED", 
    "ACTION_AUTO_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_MIXED", 
    "ACTION_AUTO_EXCHANGERATE", 
    "ACTION_AUTO_FEMALEPASSPORTCHANGECOST", 
    "ACTION_AUTO_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_AUTO_FREEXPTOTMANXPRATE", 
    "ACTION_AUTO_GOLDDROPSKILLSCOST", 
    "ACTION_AUTO_GOLDTANKMANCOST", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICE", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICEALL", 
    "ACTION_AUTO_MUL_GOODIEPRICE", 
    "ACTION_AUTO_MUL_GOODIEPRICEALL", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICE", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_AUTO_MUL_SHELLPRICE", 
    "ACTION_AUTO_MUL_SHELLPRICEALL", 
    "ACTION_AUTO_PAIDREMOVALCOST", 
    "ACTION_AUTO_PASSPORTCHANGECOST", 
    "ACTION_AUTO_PREMIUMPACKET14COST", 
    "ACTION_AUTO_PREMIUMPACKET180COST", 
    "ACTION_AUTO_PREMIUMPACKET1COST", 
    "ACTION_AUTO_PREMIUMPACKET30COST", 
    "ACTION_AUTO_PREMIUMPACKET360COST", 
    "ACTION_AUTO_PREMIUMPACKET3COST", 
    "ACTION_AUTO_PREMIUMPACKET7COST", 
    "ACTION_AUTO_PREMIUMPACKET90COST", 
    "ACTION_AUTO_SET_EQUIPMENTPRICE", 
    "ACTION_AUTO_SET_GOODIEPRICE", 
    "ACTION_AUTO_SET_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_SET_PRICEGROUPPRICE", 
    "ACTION_AUTO_SET_SHELLPRICE", 
    "ACTION_AUTO_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_MIXED", 
    "ACTION_AUTO_SLOTSPRICES", 
    "ACTION_AUTO_TANKMEN_MIXED", 
    "ACTION_AUTO_TRADEINSELLPRICEFACTOR", 
    "ACTION_AUTO_VEHICLEBUYPRICE", 
    "ACTION_AUTO_VEHICLERENTPRICE", 
    "ACTION_AUTO_WINXPFACTORMODE_ALWAYS", 
    "ACTION_AUTO_WINXPFACTORMODE_DAILY", 
    "ACTION_BOOSTER_BOOSTER_CREDITS", 
    "ACTION_BOOSTER_BOOSTER_CREW_XP", 
    "ACTION_BOOSTER_BOOSTER_FREE_XP", 
    "ACTION_BOOSTER_BOOSTER_REPAIR", 
    "ACTION_BOOSTER_BOOSTER_XP", 
    "ACTION_BUTTON_BERTHSPRICES", 
    "ACTION_BUTTON_CALENDAR", 
    "ACTION_BUTTON_CHANGEROLECOST", 
    "ACTION_BUTTON_CLANCREATIONCOST", 
    "ACTION_BUTTON_CREDITSDROPSKILLSCOST", 
    "ACTION_BUTTON_CREDITSTANKMANCOST", 
    "ACTION_BUTTON_DROPSKILLS_MIXED", 
    "ACTION_BUTTON_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_MIXED", 
    "ACTION_BUTTON_EXCHANGERATE", 
    "ACTION_BUTTON_FEMALEPASSPORTCHANGECOST", 
    "ACTION_BUTTON_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_BUTTON_FREEXPTOTMANXPRATE", 
    "ACTION_BUTTON_GOLDDROPSKILLSCOST", 
    "ACTION_BUTTON_GOLDTANKMANCOST", 
    "ACTION_BUTTON_MUL_EQUIPMENTPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICEALL", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICE", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_BUTTON_MUL_SHELLPRICE", 
    "ACTION_BUTTON_PAIDREMOVALCOST", 
    "ACTION_BUTTON_PASSPORTCHANGECOST", 
    "ACTION_BUTTON_PREMIUMPACKET_CONTINUE", 
    "ACTION_BUTTON_PREMIUMPACKET_NEW", 
    "ACTION_BUTTON_SET_EQUIPMENTPRICE", 
    "ACTION_BUTTON_SET_GOODIEPRICE", 
    "ACTION_BUTTON_SET_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_SET_PRICEGROUPPRICE", 
    "ACTION_BUTTON_SET_SHELLPRICE", 
    "ACTION_BUTTON_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_MIXED", 
    "ACTION_BUTTON_SLOTSPRICES", 
    "ACTION_BUTTON_TANKMEN_MIXED", 
    "ACTION_BUTTON_TRADEINSELLPRICEFACTOR", 
    "ACTION_BUTTON_VEHICLEBUYPRICE", 
    "ACTION_BUTTON_VEHICLERENTPRICE", 
    "ACTION_BUTTON_WINXPFACTORMODE_ALWAYS", 
    "ACTION_BUTTON_WINXPFACTORMODE_DAILY", 
    "ACTION_CHAIN_HINT_CAMOUFLAGES", 
    "ACTION_CHAIN_HINT_CHANGEDOCUMENTS", 
    "ACTION_CHAIN_HINT_CHANGEROLEDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETRAINING", 
    "ACTION_CHAIN_HINT_CUSTOMIZATION", 
    "ACTION_CHAIN_HINT_DROPSKILLS", 
    "ACTION_CHAIN_HINT_EMBLEMS", 
    "ACTION_CHAIN_HINT_INSCRIPTIONS", 
    "ACTION_CHAIN_HINT_OPENCREWBOOKS", 
    "ACTION_CHAIN_HINT_OPENPERSONALCASE", 
    "ACTION_CHAIN_HINT_PREMDAYS", 
    "ACTION_CHAIN_HINT_REMOVALCOST", 
    "ACTION_CHAIN_HINT_RETRAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_SHELLSPRICE", 
    "ACTION_CHAIN_HINT_WINXPFACTORMODE", 
    "ACTION_COMINGSOON_LABEL", 
    "ACTION_COMINGSOON_TIME", 
    "ACTION_DISCOUNT_DISCOUNTTEXT", 
    "ACTION_DISCOUNT_DISCOUNTUPTOTEXT", 
    "ACTION_DISCOUNT_MODIFIER", 
    "ACTION_DISCOUNT_MORE", 
    "ACTION_DISCOUNT_PERCENT", 
    "ACTION_DISCOUNT_TRADEINLABELTEXT", 
    "ACTION_DISCOUNT_XP", 
    "ACTION_EMPTY_BTNLABEL", 
    "ACTION_EMPTY_INFO", 
    "ACTION_ENUM", 
    "ACTION_EXCHANGERATE_GOLD2CREDIT", 
    "ACTION_FULL_BERTHSPRICES", 
    "ACTION_FULL_CALENDAR", 
    "ACTION_FULL_CHANGEROLECOST", 
    "ACTION_FULL_CLANCREATIONCOST", 
    "ACTION_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_FULL_CREDITSTANKMANCOST", 
    "ACTION_FULL_DROPSKILLS_MIXED", 
    "ACTION_FULL_EXCHANGERATE", 
    "ACTION_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_FULL_GOLDTANKMANCOST", 
    "ACTION_FULL_MUL_SHELLPRICE", 
    "ACTION_FULL_PAIDREMOVALCOST", 
    "ACTION_FULL_PASSPORTCHANGECOST", 
    "ACTION_FULL_PREMIUMPACKET14COST", 
    "ACTION_FULL_PREMIUMPACKET180COST", 
    "ACTION_FULL_PREMIUMPACKET1COST", 
    "ACTION_FULL_PREMIUMPACKET30COST", 
    "ACTION_FULL_PREMIUMPACKET360COST", 
    "ACTION_FULL_PREMIUMPACKET3COST", 
    "ACTION_FULL_PREMIUMPACKET7COST", 
    "ACTION_FULL_PREMIUMPACKET90COST", 
    "ACTION_FULL_SET_SHELLPRICE", 
    "ACTION_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_MIXED", 
    "ACTION_FULL_SLOTSPRICES", 
    "ACTION_FULL_TANKMEN_MIXED", 
    "ACTION_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_FULL_VEHICLEBUYPRICE", 
    "ACTION_FULL_VEHICLERENTPRICE", 
    "ACTION_FULL_WINXPFACTORMODE_ALWAYS", 
    "ACTION_FULL_WINXPFACTORMODE_DAILY", 
    "ACTION_HERO_FULL_BERTHSPRICES", 
    "ACTION_HERO_FULL_CALENDAR", 
    "ACTION_HERO_FULL_CHANGEROLECOST", 
    "ACTION_HERO_FULL_CLANCREATIONCOST", 
    "ACTION_HERO_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_HERO_FULL_DROPSKILLS_MIXED", 
    "ACTION_HERO_FULL_EXCHANGERATE", 
    "ACTION_HERO_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_HERO_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_HERO_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_HERO_FULL_MUL_SHELLPRICE", 
    "ACTION_HERO_FULL_PAIDREMOVALCOST", 
    "ACTION_HERO_FULL_PASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_PREMIUMPACKET14COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET180COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET1COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET30COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET360COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET3COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET7COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET90COST", 
    "ACTION_HERO_FULL_SET_SHELLPRICE", 
    "ACTION_HERO_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_MIXED", 
    "ACTION_HERO_FULL_SLOTSPRICES", 
    "ACTION_HERO_FULL_TANKMEN_MIXED", 
    "ACTION_HERO_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_LABEL_BATTLEQUESTS", 
    "ACTION_MORE_TYPE_CUSTOMIZATIONS", 
    "ACTION_MORE_TYPE_EQUIPMENT", 
    "ACTION_MORE_TYPE_GOODIES", 
    "ACTION_MORE_TYPE_OPT

### gui.marathon.example_marathon.QUESTS.getActionDescription

- Kind: method
- Signature: (cls, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.QUESTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.QUESTS.getAddBottomVehType

- Kind: method
- Signature: (cls, alliance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.QUESTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "alliance"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.QUESTS.getBonusName

- Kind: method
- Signature: (cls, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.QUESTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.QUESTS.getDetailsDossier

- Kind: method
- Signature: (cls, battleTypeName, keyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.QUESTS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "battleTypeName", 
      "keyName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.QUESTS.getTokenTitle

- Kind: method
- Signature: (cls, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.example_marathon.QUESTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.example_marathon.marathonCreator

- Kind: function
- Signature: (event=<class 'gui.marathon.marathon_event.MarathonEvent'>, resourceManager=<class 'gui.marathon.marathon_resource_manager.MarathonResourceManager'>)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "event", 
      "resourceManager"
    ], 
    "code_flags": 3, 
    "defaults": [
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 17, 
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

- gui.marathon.example_marathon.ExampleMarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.ExampleMarathonEvent.createMarathonWebHandlers (Runtime class dictionary)
- gui.marathon.example_marathon.ExampleMarathonEvent — DECLARES_PROPERTY → gui.marathon.example_marathon.ExampleMarathonEvent.entryTooltip (Runtime property descriptor)
- gui.marathon.example_marathon.ExampleMarathonEvent — DECLARES_PROPERTY → gui.marathon.example_marathon.ExampleMarathonEvent.finishedPostfix (Runtime property descriptor)
- gui.marathon.example_marathon.ExampleMarathonEvent — DECLARES_PROPERTY → gui.marathon.example_marathon.ExampleMarathonEvent.grindPostfix (Runtime property descriptor)
- gui.marathon.example_marathon.ExampleMarathonEvent — DECLARES_PROPERTY → gui.marathon.example_marathon.ExampleMarathonEvent.isNeedHandlingEscape (Runtime property descriptor)
- gui.marathon.example_marathon.ExampleMarathonEvent — DECLARES_PROPERTY → gui.marathon.example_marathon.ExampleMarathonEvent.label (Runtime property descriptor)
- gui.marathon.example_marathon.ExampleMarathonEvent — DECLARES_PROPERTY → gui.marathon.example_marathon.ExampleMarathonEvent.packagePrefix (Runtime property descriptor)
- gui.marathon.example_marathon.ExampleMarathonEvent — DECLARES_PROPERTY → gui.marathon.example_marathon.ExampleMarathonEvent.packageTemplate (Runtime property descriptor)
- gui.marathon.example_marathon.ExampleMarathonEvent — DECLARES_PROPERTY → gui.marathon.example_marathon.ExampleMarathonEvent.proPostfix (Runtime property descriptor)
- gui.marathon.example_marathon.ExampleMarathonEvent — DECLARES_PROPERTY → gui.marathon.example_marathon.ExampleMarathonEvent.tabTooltip (Runtime property descriptor)
- gui.marathon.example_marathon.ExampleMarathonEvent — DECLARES_PROPERTY → gui.marathon.example_marathon.ExampleMarathonEvent.tokenPrefix (Runtime property descriptor)
- gui.marathon.example_marathon.ExampleMarathonEvent — INHERITS → gui.marathon.marathon_event.MarathonEvent (Runtime class __bases__)
- gui.marathon.example_marathon.ExampleMarathon — DECLARES_METHOD → gui.marathon.example_marathon.ExampleMarathon._override (Runtime class dictionary)
- gui.marathon.example_marathon.ExampleMarathon — INHERITS → gui.marathon.marathon_event_container.MarathonEventContainer (Runtime class __bases__)
- gui.marathon.example_marathon.MarathonEventContainer — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEventContainer._initialize (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEventContainer — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEventContainer._override (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEventContainer — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEventContainer.getGroupStartFinishTime (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEventContainer — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEventContainer.getGroupTimeInterval (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEventContainer — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEventContainer.getQuestStartFinishTime (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEventContainer — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEventContainer.getQuestTimeInterval (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEventContainer — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEventContainer.getTimeFromGroupStart (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEventContainer — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEventContainer.setGroup (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEventContainer — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEventContainer.setPostRewardObtained (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEventContainer — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEventContainer.setQuest (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEventContainer — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEventContainer.setRewardObtained (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEventContainer — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEventContainer.setState (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEventContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent._MarathonEvent__getHangarFlagHeaderIcon (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent._MarathonEvent__getHangarFlagStateIcon (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent._MarathonEvent__getProgress (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent._MarathonEvent__getRewardShownMarkKey (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent._MarathonEvent__getTooltip (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent._MarathonEvent__marathonFilterFunc (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent._MarathonEvent__rewardQuestsFilterFunc (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent._MarathonEvent__setScreenWasShown (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent._MarathonEvent__styleQuestFilterFunc (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent._getQuestsWithRewards (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent._getRemainingRewards (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent._getUrl (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent._packRewards (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.checkForWarnings (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.getClosestStatusUpdateTime (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.getExtraTimeToBuy (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.getFinishSaleTime (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.getHangarFlag (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.getMarathonDiscount (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.getMarathonFlagState (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.getMarathonPostProgress (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.getMarathonPostProgressionDiscount (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.getMarathonProgress (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.getMarathonQuests (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.getMarathonStyleUrlIgb (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.getMarathonVehicleUrl (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.getMarathonVehicleUrlIgb (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.getPreviewBuyBtnData (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.getQuestsData (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.getRewardsForQuestNumber (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.getState (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.getStyleQuestReward (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.getTokensData (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.getTooltipHeader (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.getUrl (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.getVehicleCrewReward (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.getVehiclePreviewTitleTooltip (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.hasIgbLink (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.isAvailable (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.isEnabled (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.isPostRewardObtained (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.isRewardObtained (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.setState (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.showRewardScreen (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.showRewardVideo (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_METHOD → gui.marathon.example_marathon.MarathonEvent.updateQuestsData (Runtime class dictionary)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_PROPERTY → gui.marathon.example_marathon.MarathonEvent.backBtnLabel (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_PROPERTY → gui.marathon.example_marathon.MarathonEvent.icons (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_PROPERTY → gui.marathon.example_marathon.MarathonEvent.label (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_PROPERTY → gui.marathon.example_marathon.MarathonEvent.prbEntity (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_PROPERTY → gui.marathon.example_marathon.MarathonEvent.prefix (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_PROPERTY → gui.marathon.example_marathon.MarathonEvent.remainingPackedRewards (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_PROPERTY → gui.marathon.example_marathon.MarathonEvent.remainingRewards (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_PROPERTY → gui.marathon.example_marathon.MarathonEvent.rewardPostfix (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_PROPERTY → gui.marathon.example_marathon.MarathonEvent.showFlagTooltipBottom (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_PROPERTY → gui.marathon.example_marathon.MarathonEvent.styleID (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_PROPERTY → gui.marathon.example_marathon.MarathonEvent.tabTooltip (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_PROPERTY → gui.marathon.example_marathon.MarathonEvent.tooltips (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_PROPERTY → gui.marathon.example_marathon.MarathonEvent.vehicle (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent — DECLARES_PROPERTY → gui.marathon.example_marathon.MarathonEvent.vehicleID (Runtime property descriptor)
- gui.marathon.example_marathon.MarathonEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.marathon.example_marathon.QUESTS — DECLARES_METHOD → gui.marathon.example_marathon.QUESTS.getActionDescription (Runtime class dictionary)
- gui.marathon.example_marathon.QUESTS — DECLARES_METHOD → gui.marathon.example_marathon.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.marathon.example_marathon.QUESTS — DECLARES_METHOD → gui.marathon.example_marathon.QUESTS.getBonusName (Runtime class dictionary)
- gui.marathon.example_marathon.QUESTS — DECLARES_METHOD → gui.marathon.example_marathon.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.marathon.example_marathon.QUESTS — DECLARES_METHOD → gui.marathon.example_marathon.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.marathon.example_marathon.QUESTS — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:50Z | runtime_introspection | Read-only REPL inventory: 96 symbols and 94 relationships.
