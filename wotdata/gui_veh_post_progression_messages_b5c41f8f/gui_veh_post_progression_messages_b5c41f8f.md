# gui.veh_post_progression.messages runtime API

- Module: gui.veh_post_progression.messages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:57Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.veh_post_progression.messages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ACTION_TYPES", 
    "ExtendedCurrency", 
    "NotificationPriorityLevel", 
    "R", 
    "SM_TYPE", 
    "SystemMessages", 
    "_SPENT_MESSAGES", 
    "_getSlotCategoryName", 
    "backport", 
    "formatExtendedCurrencyValue", 
    "makeAllPairsDiscardMsg", 
    "makeBuyPairMsg", 
    "makeChangeSlotCategoryMsg", 
    "makeDiscardPairsMsg", 
    "makeError", 
    "makeModificationErrorMsg", 
    "makePurchasePerksMsg", 
    "makePurchaseStepsMsg", 
    "makeSetSlotCategoryMsg", 
    "makeSpentString", 
    "makeSuccess", 
    "makeUnlockFeatureMessage", 
    "makeVehiclePostProgressionUnlockMsg", 
    "showWelcomeUnlockMsg"
  ]
}

### gui.veh_post_progression.messages.ACTION_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BIT_PACK", 
    "FEATURE", 
    "MODIFICATION", 
    "PAIR_MODIFICATION"
  ], 
  "bases": []
}

### gui.veh_post_progression.messages.ExtendedCurrency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BY_WEIGHT", 
    "FREE_XP", 
    "VEH_XP", 
    "XP"
  ], 
  "bases": [
    "gui.shared.money.Currency"
  ]
}

### gui.veh_post_progression.messages.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_post_progression.messages.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.messages.NotificationPriorityLevel"
}

### gui.veh_post_progression.messages._getSlotCategoryName

- Kind: function
- Signature: (slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.messages.formatExtendedCurrencyValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.messages.makeAllPairsDiscardMsg

- Kind: function
- Signature: (vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.messages.makeBuyPairMsg

- Kind: function
- Signature: (vehicle, stepID, modID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.messages.makeChangeSlotCategoryMsg

- Kind: function
- Signature: (vehicle, slot, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.messages.makeDiscardPairsMsg

- Kind: function
- Signature: (vehicle, modifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.messages.makeError

- Kind: function
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.messages.makeModificationErrorMsg

- Kind: function
- Signature: (msgKey=ResAccessor(resId=111268, path=R.strings.system_messages.vehiclePostProgression.)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.messages.makePurchasePerksMsg

- Kind: function
- Signature: (vehicle, stepIDs, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.messages.makePurchaseStepsMsg

- Kind: function
- Signature: (vehicle, stepIDs, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.messages.makeSetSlotCategoryMsg

- Kind: function
- Signature: (vehicle, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.messages.makeSpentString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.messages.makeSuccess

- Kind: function
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.messages.makeUnlockFeatureMessage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.messages.makeVehiclePostProgressionUnlockMsg

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.messages.showWelcomeUnlockMsg

- Kind: function
- Signature: ()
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

- gui.veh_post_progression.messages.ExtendedCurrency — INHERITS → gui.shared.money.Currency (Runtime class __bases__)
- gui.veh_post_progression.messages.NotificationPriorityLevel — DECLARES_METHOD → gui.veh_post_progression.messages.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.veh_post_progression.messages.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.messages — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.veh_post_progression.messages — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:57Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 5 relationships.
