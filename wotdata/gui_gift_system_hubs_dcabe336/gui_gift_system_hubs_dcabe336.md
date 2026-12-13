# gui.gift_system.hubs runtime API

- Module: gui.gift_system.hubs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:46:38Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### gui.gift_system.hubs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "GiftEventBaseHub", 
    "GiftEventDevHub", 
    "GiftEventID", 
    "_HUB_BY_EVENT_ID", 
    "base", 
    "createGiftEventHub", 
    "dev", 
    "subsystems", 
    "typing"
  ]
}

### gui.gift_system.hubs.GiftEventBaseHub

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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

### gui.gift_system.hubs.GiftEventBaseHub._createGifter

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventBaseHub._createKeeper

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventBaseHub._createMessenger

- Kind: method
- Signature: (self, eventSettings, isMessagesAllowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventBaseHub._createStamper

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventBaseHub._isHistoryEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventBaseHub._isWebStateEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventBaseHub._onGifterResponse

- Kind: method
- Signature: (self, responseData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventBaseHub._onKeeperCleared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventBaseHub._onStamperUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventBaseHub._updateSettings

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventBaseHub.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventBaseHub.getGifter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventBaseHub.getKeeper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventBaseHub.getMessenger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventBaseHub.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventBaseHub.getStamper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventBaseHub.isHistoryReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventBaseHub.isHistoryRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventBaseHub.isWebStateReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventBaseHub.isWebStateRequired

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventBaseHub.processHistory

- Kind: method
- Signature: (self, history)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventBaseHub.processMessage

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventBaseHub.processWebState

- Kind: method
- Signature: (self, webState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventBaseHub.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventBaseHub.updateSettings

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

### gui.gift_system.hubs.GiftEventDevHub

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_createGifter", 
    "_createKeeper", 
    "_createMessenger", 
    "_createStamper", 
    "_onGifterResponse", 
    "_onKeeperCleared", 
    "_onStamperUpdate", 
    "_updateSettings", 
    "destroy", 
    "reset"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
    "gui.gift_system.hubs.dev.IDevMessagesPusher"
  ]
}

### gui.gift_system.hubs.GiftEventDevHub._createGifter

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventDevHub"
}

### gui.gift_system.hubs.GiftEventDevHub._createKeeper

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventDevHub"
}

### gui.gift_system.hubs.GiftEventDevHub._createMessenger

- Kind: method
- Signature: (self, eventSetting, isMessagesAllowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventDevHub"
}

### gui.gift_system.hubs.GiftEventDevHub._createStamper

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventDevHub"
}

### gui.gift_system.hubs.GiftEventDevHub._onGifterResponse

- Kind: method
- Signature: (self, responseData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventDevHub"
}

### gui.gift_system.hubs.GiftEventDevHub._onKeeperCleared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventDevHub"
}

### gui.gift_system.hubs.GiftEventDevHub._onStamperUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventDevHub"
}

### gui.gift_system.hubs.GiftEventDevHub._updateSettings

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventDevHub"
}

### gui.gift_system.hubs.GiftEventDevHub.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventDevHub"
}

### gui.gift_system.hubs.GiftEventDevHub.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.GiftEventDevHub"
}

### gui.gift_system.hubs.GiftEventID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "DEV_TEST", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.gift_system.hubs.createGiftEventHub

- Kind: function
- Signature: (eventID, eventSettings, isMessagesAllowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub._createGifter (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub._createKeeper (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub._createMessenger (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub._createStamper (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub._isHistoryEnabled (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub._isWebStateEnabled (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub._onGifterResponse (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub._onKeeperCleared (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub._onStamperUpdate (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub._updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub.destroy (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub.getGifter (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub.getKeeper (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub.getMessenger (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub.getSettings (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub.getStamper (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub.isHistoryReceived (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub.isHistoryRequired (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub.isWebStateReceived (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub.isWebStateRequired (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub.processHistory (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub.processMessage (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub.processWebState (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub.reset (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventBaseHub.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub — INHERITS → gui.gift_system.hubs.base.hub_core.IGiftEventHub (Runtime class __bases__)
- gui.gift_system.hubs.GiftEventDevHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventDevHub._createGifter (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventDevHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventDevHub._createKeeper (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventDevHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventDevHub._createMessenger (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventDevHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventDevHub._createStamper (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventDevHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventDevHub._onGifterResponse (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventDevHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventDevHub._onKeeperCleared (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventDevHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventDevHub._onStamperUpdate (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventDevHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventDevHub._updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventDevHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventDevHub.destroy (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventDevHub — DECLARES_METHOD → gui.gift_system.hubs.GiftEventDevHub.reset (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventDevHub — INHERITS → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub (Runtime class __bases__)
- gui.gift_system.hubs.GiftEventDevHub — INHERITS → gui.gift_system.hubs.dev.IDevMessagesPusher (Runtime class __bases__)
- gui.gift_system.hubs.GiftEventID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.gift_system.hubs — IMPORTS → gui.gift_system.hubs.base (Runtime module namespace reference)
- gui.gift_system.hubs — IMPORTS → gui.gift_system.hubs.dev (Runtime module namespace reference)
- gui.gift_system.hubs — IMPORTS → gui.gift_system.hubs.subsystems (Runtime module namespace reference)
- gui.gift_system.hubs — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:46:38Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 43 relationships.
