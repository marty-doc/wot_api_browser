# gui.gift_system.hubs.base.hub_core runtime API

- Module: gui.gift_system.hubs.base.hub_core
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:25Z
- Symbols: 101
- Resources: 0

## Runtime symbols

### gui.gift_system.hubs.base.hub_core

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "Event", 
    "EventManager", 
    "GiftEventBaseGifter", 
    "GiftEventBaseHub", 
    "GiftEventBaseKeeper", 
    "GiftEventBaseMessenger", 
    "GiftEventBaseStamper", 
    "HubUpdateReason", 
    "IGiftEventHub", 
    "typing"
  ]
}

### gui.gift_system.hubs.base.hub_core.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.gift_system.hubs.base.hub_core.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.gift_system.hubs.base.hub_core.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.hubs.base.hub_core.EventManager"
}

### gui.gift_system.hubs.base.hub_core.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_GiftEventBaseGifter__doExternalRequest", 
    "_GiftEventBaseGifter__requestCtx", 
    "_GiftEventBaseGifter__responseCallback", 
    "_GiftEventBaseGifter__webController", 
    "_isRequestsEnabled", 
    "destroy", 
    "getActiveRequest", 
    "getRequestRestriction", 
    "sendGift"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.gifter.IGiftEventGifter"
  ]
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter._GiftEventBaseGifter__doExternalRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter", 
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

### gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter._isRequestsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/gifter.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/gifter.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter.getActiveRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/gifter.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter.getRequestRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/gifter.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter.sendGift

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter", 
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

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_createGifter", 
    "_createKeeper", 
    "_createMessenger", 
    "_createStamper", 
    "_eventManager", 
    "_gifter", 
    "_isHistoryEnabled", 
    "_isHistoryReceived", 
    "_isWebStateEnabled", 
    "_isWebStateReceived", 
    "_keeper", 
    "_messenger", 
    "_onGifterResponse", 
    "_onKeeperCleared", 
    "_onStamperUpdate", 
    "_settings", 
    "_stamper", 
    "_updateSettings", 
    "destroy", 
    "getGifter", 
    "getKeeper", 
    "getMessenger", 
    "getSettings", 
    "getStamper", 
    "isHistoryReceived", 
    "isHistoryRequired", 
    "isWebStateReceived", 
    "isWebStateRequired", 
    "onHubUpdated", 
    "processHistory", 
    "processMessage", 
    "processWebState", 
    "reset", 
    "updateSettings"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.hub_core.IGiftEventHub"
  ]
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._createGifter

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventSettings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._createKeeper

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventSettings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._createMessenger

- Kind: method
- Signature: (self, eventSettings, isMessagesAllowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventSettings", 
      "isMessagesAllowed"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._createStamper

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventSettings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._isHistoryEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventSettings"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._isWebStateEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventSettings"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._onGifterResponse

- Kind: method
- Signature: (self, responseData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "responseData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._onKeeperCleared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._onStamperUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._updateSettings

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventSettings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.getGifter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.getKeeper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.getMessenger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.getStamper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.isHistoryReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.isHistoryRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.isWebStateReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.isWebStateRequired

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "strategy"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.processHistory

- Kind: method
- Signature: (self, history)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "history"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.processMessage

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.processWebState

- Kind: method
- Signature: (self, webState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "webState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.updateSettings

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventSettings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_GiftEventBaseKeeper__clearAllRelations", 
    "_GiftEventBaseKeeper__clearCallback", 
    "_GiftEventBaseKeeper__currentTimeInterval", 
    "_GiftEventBaseKeeper__expireDelta", 
    "_GiftEventBaseKeeper__expireTime", 
    "_GiftEventBaseKeeper__getTimestampInterval", 
    "_GiftEventBaseKeeper__incomeRelations", 
    "_GiftEventBaseKeeper__isCurrentTimestamp", 
    "_GiftEventBaseKeeper__outcomeRelations", 
    "_GiftEventBaseKeeper__sendLimit", 
    "_GiftEventBaseKeeper__updateCurrentTimeInterval", 
    "_GiftEventBaseKeeper__updateExpiredRelations", 
    "_processIncomeMessage", 
    "_processOutcomeMessage", 
    "_processWebState", 
    "destroy", 
    "getClearingDelta", 
    "getExpirationDelta", 
    "getIncomeRelations", 
    "getOutcomeRelations", 
    "getSendLimit", 
    "isMessagesEnabled", 
    "isMessagesSuspended", 
    "processIncomeMessage", 
    "processOutcomeMessage", 
    "processWebState", 
    "reset", 
    "updateSettings"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._GiftEventBaseKeeper__clearAllRelations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._GiftEventBaseKeeper__getTimestampInterval

- Kind: method
- Signature: (self, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timestamp"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._GiftEventBaseKeeper__isCurrentTimestamp

- Kind: method
- Signature: (self, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timestamp"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._GiftEventBaseKeeper__updateCurrentTimeInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._GiftEventBaseKeeper__updateExpiredRelations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._processIncomeMessage

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "messenger"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/wrappers.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._processOutcomeMessage

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "messenger"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/wrappers.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._processWebState

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "messenger"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/wrappers.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.getClearingDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.getExpirationDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.getIncomeRelations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "implicitCopy"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.getOutcomeRelations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "implicitCopy"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.getSendLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.isMessagesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.isMessagesSuspended

- Kind: method
- Signature: (self, messageData, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "messageData"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.processIncomeMessage

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "messenger"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/wrappers.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.processOutcomeMessage

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "messenger"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/wrappers.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.processWebState

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "messenger"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/wrappers.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.updateSettings

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventSettings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_GiftEventBaseMessenger__isMessagesAllowed", 
    "_pushHistoryMessage", 
    "_pushIncomeMessage", 
    "_pushOutcomeMessage", 
    "isMessagesEnabled", 
    "isMessagesSuspended", 
    "pushHistoryMessage", 
    "pushIncomeMessage", 
    "pushOutcomeMessage", 
    "setMessagesAllowed", 
    "updateSettings"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.messenger.IGiftEventMessenger"
  ]
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger._pushHistoryMessage

- Kind: method
- Signature: (self, history)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "history"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/messenger.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger._pushIncomeMessage

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/messenger.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger._pushOutcomeMessage

- Kind: method
- Signature: (self, outcomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outcomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/messenger.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.isMessagesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/messenger.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.isMessagesSuspended

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/messenger.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.pushHistoryMessage

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "messenger"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/wrappers.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.pushIncomeMessage

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "messenger"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/wrappers.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.pushOutcomeMessage

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "messenger"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/wrappers.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.setMessagesAllowed

- Kind: method
- Signature: (self, isMessagesAllowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isMessagesAllowed"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/messenger.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.updateSettings

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventSettings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/messenger.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_GiftEventBaseStamper__initBalanceWatchers", 
    "_GiftEventBaseStamper__isBalanceAvailable", 
    "_GiftEventBaseStamper__itemsCache", 
    "_GiftEventBaseStamper__notifyGiftEventHub", 
    "_GiftEventBaseStamper__onItemsSyncCompleted", 
    "_GiftEventBaseStamper__updateBalanceAvailability", 
    "_GiftEventBaseStamper__updateBalanceContent", 
    "_GiftEventBaseStamper__updateCallback", 
    "_GiftEventBaseStamper__wasBalanceAvailable", 
    "_STAMPS", 
    "_isNotificationsEnabled", 
    "destroy", 
    "getStampCount", 
    "isBalanceAvailable", 
    "wasBalanceAvailable"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.stamper.IGiftEventStamper"
  ]
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper._GiftEventBaseStamper__initBalanceWatchers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/stamper.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper._GiftEventBaseStamper__notifyGiftEventHub

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/stamper.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper._GiftEventBaseStamper__onItemsSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/stamper.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper._GiftEventBaseStamper__updateBalanceAvailability

- Kind: method
- Signature: (self, isAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAvailable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/stamper.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper._GiftEventBaseStamper__updateBalanceContent

- Kind: method
- Signature: (self, entitlementsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entitlementsData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/stamper.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper._isNotificationsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/stamper.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/stamper.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper.getStampCount

- Kind: method
- Signature: (self, stampName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stampName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/stamper.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper.isBalanceAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/stamper.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper.wasBalanceAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/stamper.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.HubUpdateReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "HISTORY", 
    "INCOME_GIFT", 
    "KEEPER_CLEAR", 
    "OUTCOME_GIFT", 
    "SETTINGS", 
    "STAMPER_UPDATE", 
    "WEB_STATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.gift_system.hubs.base.hub_core.IGiftEventHub

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "destroy", 
    "getGifter", 
    "getKeeper", 
    "getMessenger", 
    "getSettings", 
    "getStamper", 
    "isHistoryReceived", 
    "isHistoryRequired", 
    "isWebStateReceived", 
    "isWebStateRequired", 
    "onHubUpdated", 
    "processHistory", 
    "processMessage", 
    "processWebState", 
    "reset", 
    "updateSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.getGifter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.getKeeper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.getMessenger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.getStamper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.isHistoryReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.isHistoryRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.isWebStateReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.isWebStateRequired

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "strategy"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.processHistory

- Kind: method
- Signature: (self, history)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "history"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.processMessage

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.processWebState

- Kind: method
- Signature: (self, webState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "webState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.updateSettings

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventSettings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/hub_core.py", 
    "first_line": 96, 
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

- gui.gift_system.hubs.base.hub_core.EventManager — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.EventManager.clear (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.EventManager — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.EventManager.register (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.EventManager — DECLARES_PROPERTY → gui.gift_system.hubs.base.hub_core.EventManager.hasAnyListener (Runtime property descriptor)
- gui.gift_system.hubs.base.hub_core.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.gift_system.hubs.base.hub_core.Event — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.Event.clear (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter._GiftEventBaseGifter__doExternalRequest (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter._isRequestsEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter.destroy (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter.getActiveRequest (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter.getRequestRestriction (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter.sendGift (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter — INHERITS → gui.gift_system.hubs.base.gifter.IGiftEventGifter (Runtime class __bases__)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._createGifter (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._createKeeper (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._createMessenger (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._createStamper (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._isHistoryEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._isWebStateEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._onGifterResponse (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._onKeeperCleared (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._onStamperUpdate (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.destroy (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.getGifter (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.getKeeper (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.getMessenger (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.getSettings (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.getStamper (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.isHistoryReceived (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.isHistoryRequired (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.isWebStateReceived (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.isWebStateRequired (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.processHistory (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.processMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.processWebState (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.reset (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub — INHERITS → gui.gift_system.hubs.base.hub_core.IGiftEventHub (Runtime class __bases__)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._GiftEventBaseKeeper__clearAllRelations (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._GiftEventBaseKeeper__getTimestampInterval (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._GiftEventBaseKeeper__isCurrentTimestamp (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._GiftEventBaseKeeper__updateCurrentTimeInterval (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._GiftEventBaseKeeper__updateExpiredRelations (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._processIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._processOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._processWebState (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.destroy (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.getClearingDelta (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.getExpirationDelta (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.getIncomeRelations (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.getOutcomeRelations (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.getSendLimit (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.isMessagesEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.isMessagesSuspended (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.processIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.processOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.processWebState (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.reset (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper — INHERITS → gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper (Runtime class __bases__)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger._pushHistoryMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger._pushIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger._pushOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.isMessagesEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.isMessagesSuspended (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.pushHistoryMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.pushIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.pushOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.setMessagesAllowed (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger — INHERITS → gui.gift_system.hubs.base.messenger.IGiftEventMessenger (Runtime class __bases__)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper._GiftEventBaseStamper__initBalanceWatchers (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper._GiftEventBaseStamper__notifyGiftEventHub (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper._GiftEventBaseStamper__onItemsSyncCompleted (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper._GiftEventBaseStamper__updateBalanceAvailability (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper._GiftEventBaseStamper__updateBalanceContent (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper._isNotificationsEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper.destroy (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper.getStampCount (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper.isBalanceAvailable (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper.wasBalanceAvailable (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper — INHERITS → gui.gift_system.hubs.base.stamper.IGiftEventStamper (Runtime class __bases__)
- gui.gift_system.hubs.base.hub_core.HubUpdateReason — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.IGiftEventHub.destroy (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.IGiftEventHub.getGifter (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.IGiftEventHub.getKeeper (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.IGiftEventHub.getMessenger (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.IGiftEventHub.getSettings (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.IGiftEventHub.getStamper (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.IGiftEventHub.isHistoryReceived (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.IGiftEventHub.isHistoryRequired (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.IGiftEventHub.isWebStateReceived (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.IGiftEventHub.isWebStateRequired (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.IGiftEventHub.processHistory (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.IGiftEventHub.processMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.IGiftEventHub.processWebState (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.IGiftEventHub.reset (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub — DECLARES_METHOD → gui.gift_system.hubs.base.hub_core.IGiftEventHub.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.gift_system.hubs.base.hub_core — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:25Z | runtime_introspection | Read-only REPL inventory: 101 symbols and 102 relationships.
