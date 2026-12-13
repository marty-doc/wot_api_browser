# battle_royale.notification.decorators runtime API

- Module: battle_royale.notification.decorators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:14Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### battle_royale.notification.decorators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BRProgressionLockButtonDecorator", 
    "IBRProgressionOnTokensController", 
    "MessageDecorator", 
    "NOTIFICATION_BUTTON_STATE", 
    "absolute_import", 
    "dependency"
  ]
}

### battle_royale.notification.decorators.BRProgressionLockButtonDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BRProgressionLockButtonDecorator__update", 
    "_BRProgressionLockButtonDecorator__updateEntityButtons", 
    "_brProgressionController", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### battle_royale.notification.decorators.BRProgressionLockButtonDecorator._BRProgressionLockButtonDecorator__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.BRProgressionLockButtonDecorator"
}

### battle_royale.notification.decorators.BRProgressionLockButtonDecorator._BRProgressionLockButtonDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.BRProgressionLockButtonDecorator"
}

### battle_royale.notification.decorators.BRProgressionLockButtonDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.BRProgressionLockButtonDecorator"
}

### battle_royale.notification.decorators.BRProgressionLockButtonDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.BRProgressionLockButtonDecorator"
}

### battle_royale.notification.decorators.IBRProgressionOnTokensController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "PROGRESSION_COMPLETE_TOKEN", 
    "fini", 
    "getCurPoints", 
    "getPrevPoints", 
    "getProgessionPointsData", 
    "getProgressionData", 
    "init", 
    "isEnabled", 
    "isFinished", 
    "onProgressPointsUpdated", 
    "onSettingsChanged", 
    "progressionToken", 
    "saveCurPoints", 
    "setSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### battle_royale.notification.decorators.IBRProgressionOnTokensController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.IBRProgressionOnTokensController"
}

### battle_royale.notification.decorators.IBRProgressionOnTokensController.getCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.IBRProgressionOnTokensController"
}

### battle_royale.notification.decorators.IBRProgressionOnTokensController.getPrevPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.IBRProgressionOnTokensController"
}

### battle_royale.notification.decorators.IBRProgressionOnTokensController.getProgessionPointsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.IBRProgressionOnTokensController"
}

### battle_royale.notification.decorators.IBRProgressionOnTokensController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.IBRProgressionOnTokensController"
}

### battle_royale.notification.decorators.IBRProgressionOnTokensController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.IBRProgressionOnTokensController"
}

### battle_royale.notification.decorators.IBRProgressionOnTokensController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.notification.decorators.IBRProgressionOnTokensController"
}

### battle_royale.notification.decorators.IBRProgressionOnTokensController.isFinished

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.notification.decorators.IBRProgressionOnTokensController"
}

### battle_royale.notification.decorators.IBRProgressionOnTokensController.saveCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.IBRProgressionOnTokensController"
}

### battle_royale.notification.decorators.IBRProgressionOnTokensController.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.IBRProgressionOnTokensController"
}

### battle_royale.notification.decorators.MessageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_make", 
    "getGroup", 
    "getOrder", 
    "getSavedData", 
    "getType", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

### battle_royale.notification.decorators.MessageDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.MessageDecorator"
}

### battle_royale.notification.decorators.MessageDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.MessageDecorator"
}

### battle_royale.notification.decorators.MessageDecorator.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.MessageDecorator"
}

### battle_royale.notification.decorators.MessageDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.MessageDecorator"
}

### battle_royale.notification.decorators.MessageDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.MessageDecorator"
}

### battle_royale.notification.decorators.MessageDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.notification.decorators.MessageDecorator"
}

### battle_royale.notification.decorators.NOTIFICATION_BUTTON_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "ENABLED", 
    "HIDDEN", 
    "VISIBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.notification.decorators.BRProgressionLockButtonDecorator — DECLARES_METHOD → battle_royale.notification.decorators.BRProgressionLockButtonDecorator._BRProgressionLockButtonDecorator__update (Runtime class dictionary)
- battle_royale.notification.decorators.BRProgressionLockButtonDecorator — DECLARES_METHOD → battle_royale.notification.decorators.BRProgressionLockButtonDecorator._BRProgressionLockButtonDecorator__updateEntityButtons (Runtime class dictionary)
- battle_royale.notification.decorators.BRProgressionLockButtonDecorator — DECLARES_METHOD → battle_royale.notification.decorators.BRProgressionLockButtonDecorator._make (Runtime class dictionary)
- battle_royale.notification.decorators.BRProgressionLockButtonDecorator — DECLARES_METHOD → battle_royale.notification.decorators.BRProgressionLockButtonDecorator.clear (Runtime class dictionary)
- battle_royale.notification.decorators.BRProgressionLockButtonDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- battle_royale.notification.decorators.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.notification.decorators.IBRProgressionOnTokensController.fini (Runtime class dictionary)
- battle_royale.notification.decorators.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.notification.decorators.IBRProgressionOnTokensController.getCurPoints (Runtime class dictionary)
- battle_royale.notification.decorators.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.notification.decorators.IBRProgressionOnTokensController.getPrevPoints (Runtime class dictionary)
- battle_royale.notification.decorators.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.notification.decorators.IBRProgressionOnTokensController.getProgessionPointsData (Runtime class dictionary)
- battle_royale.notification.decorators.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.notification.decorators.IBRProgressionOnTokensController.getProgressionData (Runtime class dictionary)
- battle_royale.notification.decorators.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.notification.decorators.IBRProgressionOnTokensController.init (Runtime class dictionary)
- battle_royale.notification.decorators.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.notification.decorators.IBRProgressionOnTokensController.saveCurPoints (Runtime class dictionary)
- battle_royale.notification.decorators.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.notification.decorators.IBRProgressionOnTokensController.setSettings (Runtime class dictionary)
- battle_royale.notification.decorators.IBRProgressionOnTokensController — DECLARES_PROPERTY → battle_royale.notification.decorators.IBRProgressionOnTokensController.isEnabled (Runtime property descriptor)
- battle_royale.notification.decorators.IBRProgressionOnTokensController — DECLARES_PROPERTY → battle_royale.notification.decorators.IBRProgressionOnTokensController.isFinished (Runtime property descriptor)
- battle_royale.notification.decorators.IBRProgressionOnTokensController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.notification.decorators.MessageDecorator — DECLARES_METHOD → battle_royale.notification.decorators.MessageDecorator._make (Runtime class dictionary)
- battle_royale.notification.decorators.MessageDecorator — DECLARES_METHOD → battle_royale.notification.decorators.MessageDecorator.getGroup (Runtime class dictionary)
- battle_royale.notification.decorators.MessageDecorator — DECLARES_METHOD → battle_royale.notification.decorators.MessageDecorator.getOrder (Runtime class dictionary)
- battle_royale.notification.decorators.MessageDecorator — DECLARES_METHOD → battle_royale.notification.decorators.MessageDecorator.getSavedData (Runtime class dictionary)
- battle_royale.notification.decorators.MessageDecorator — DECLARES_METHOD → battle_royale.notification.decorators.MessageDecorator.getType (Runtime class dictionary)
- battle_royale.notification.decorators.MessageDecorator — DECLARES_METHOD → battle_royale.notification.decorators.MessageDecorator.update (Runtime class dictionary)
- battle_royale.notification.decorators.MessageDecorator — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- battle_royale.notification.decorators.NOTIFICATION_BUTTON_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.notification.decorators — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:14Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 25 relationships.
