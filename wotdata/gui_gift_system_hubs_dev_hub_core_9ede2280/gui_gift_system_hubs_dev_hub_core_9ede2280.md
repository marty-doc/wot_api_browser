# gui.gift_system.hubs.dev.hub_core runtime API

- Module: gui.gift_system.hubs.dev.hub_core
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:46:42Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### gui.gift_system.hubs.dev.hub_core

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "GiftEventBaseHub", 
    "GiftEventDevGifter", 
    "GiftEventDevHub", 
    "GiftEventDevKeeper", 
    "GiftEventDevMessenger", 
    "GiftEventDevStamper", 
    "IDevMessagesPusher", 
    "_logger", 
    "logging", 
    "typing"
  ]
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub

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

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._createGifter

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._createKeeper

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._createMessenger

- Kind: method
- Signature: (self, eventSettings, isMessagesAllowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._createStamper

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._isHistoryEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._isWebStateEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._onGifterResponse

- Kind: method
- Signature: (self, responseData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._onKeeperCleared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._onStamperUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._updateSettings

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.getGifter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.getKeeper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.getMessenger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.getStamper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.isHistoryReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.isHistoryRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.isWebStateReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.isWebStateRequired

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.processHistory

- Kind: method
- Signature: (self, history)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.processMessage

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.processWebState

- Kind: method
- Signature: (self, webState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.updateSettings

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevGifter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_formatMessage", 
    "sendGift"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.gifter.GiftEventBaseGifter", 
    "gui.gift_system.hubs.dev.IDevMessagesPusher"
  ]
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevGifter._formatMessage

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevGifter"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevGifter.sendGift

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevGifter"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevHub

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

### gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._createGifter

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._createKeeper

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._createMessenger

- Kind: method
- Signature: (self, eventSetting, isMessagesAllowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._createStamper

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._onGifterResponse

- Kind: method
- Signature: (self, responseData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._onKeeperCleared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._onStamperUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._updateSettings

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevHub.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevHub.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevHub"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_formatMessage", 
    "_processIncomeMessage", 
    "_processOutcomeMessage", 
    "_processWebState", 
    "processWebState"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
    "gui.gift_system.hubs.dev.IDevMessagesPusher"
  ]
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper._formatMessage

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper._processIncomeMessage

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper._processOutcomeMessage

- Kind: method
- Signature: (self, outcomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper._processWebState

- Kind: method
- Signature: (self, webState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper.processWebState

- Kind: method
- Signature: (self, webState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_formatMessage", 
    "_pushHistoryMessage", 
    "_pushIncomeMessage", 
    "_pushOutcomeMessage"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger", 
    "gui.gift_system.hubs.dev.IDevMessagesPusher"
  ]
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger._formatMessage

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger._pushHistoryMessage

- Kind: method
- Signature: (self, history)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger._pushIncomeMessage

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger._pushOutcomeMessage

- Kind: method
- Signature: (self, outcomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger"
}

### gui.gift_system.hubs.dev.hub_core.GiftEventDevStamper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_STAMPS"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.stamper.GiftEventBaseStamper"
  ]
}

### gui.gift_system.hubs.dev.hub_core.IDevMessagesPusher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_formatMessage", 
    "_pushClientMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.gift_system.hubs.dev.hub_core.IDevMessagesPusher._formatMessage

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.IDevMessagesPusher"
}

### gui.gift_system.hubs.dev.hub_core.IDevMessagesPusher._pushClientMessage

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.IDevMessagesPusher"
}

### gui.gift_system.hubs.dev.hub_core._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._createGifter (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._createKeeper (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._createMessenger (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._createStamper (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._isHistoryEnabled (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._isWebStateEnabled (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._onGifterResponse (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._onKeeperCleared (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._onStamperUpdate (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.destroy (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.getGifter (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.getKeeper (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.getMessenger (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.getSettings (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.getStamper (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.isHistoryReceived (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.isHistoryRequired (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.isWebStateReceived (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.isWebStateRequired (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.processHistory (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.processMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.processWebState (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.reset (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub — INHERITS → gui.gift_system.hubs.base.hub_core.IGiftEventHub (Runtime class __bases__)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevGifter — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventDevGifter._formatMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevGifter — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventDevGifter.sendGift (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevGifter — INHERITS → gui.gift_system.hubs.base.gifter.GiftEventBaseGifter (Runtime class __bases__)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevGifter — INHERITS → gui.gift_system.hubs.dev.IDevMessagesPusher (Runtime class __bases__)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._createGifter (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._createKeeper (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._createMessenger (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._createStamper (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._onGifterResponse (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._onKeeperCleared (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._onStamperUpdate (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventDevHub.destroy (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevHub — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventDevHub.reset (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevHub — INHERITS → gui.gift_system.hubs.base.hub_core.GiftEventBaseHub (Runtime class __bases__)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevHub — INHERITS → gui.gift_system.hubs.dev.IDevMessagesPusher (Runtime class __bases__)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper._formatMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper._processIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper._processOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper._processWebState (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper.processWebState (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper — INHERITS → gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper (Runtime class __bases__)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper — INHERITS → gui.gift_system.hubs.dev.IDevMessagesPusher (Runtime class __bases__)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger._formatMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger._pushHistoryMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger._pushIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger._pushOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger — INHERITS → gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger (Runtime class __bases__)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger — INHERITS → gui.gift_system.hubs.dev.IDevMessagesPusher (Runtime class __bases__)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevStamper — INHERITS → gui.gift_system.hubs.base.stamper.GiftEventBaseStamper (Runtime class __bases__)
- gui.gift_system.hubs.dev.hub_core.IDevMessagesPusher — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.IDevMessagesPusher._formatMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.IDevMessagesPusher — DECLARES_METHOD → gui.gift_system.hubs.dev.hub_core.IDevMessagesPusher._pushClientMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.IDevMessagesPusher — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.gift_system.hubs.dev.hub_core — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.gift_system.hubs.dev.hub_core — IMPORTS → logging (Runtime module namespace reference)
- gui.gift_system.hubs.dev.hub_core — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:46:42Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 62 relationships.
