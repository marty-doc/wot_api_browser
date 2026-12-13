# last_stand.skeletons.ls_artefacts_controller runtime API

- Module: last_stand.skeletons.ls_artefacts_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:44Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### last_stand.skeletons.ls_artefacts_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "IGameController", 
    "ILSArtefactsController", 
    "absolute_import", 
    "typing"
  ]
}

### last_stand.skeletons.ls_artefacts_controller.IGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "init", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onServerReplayEntering", 
    "onServerReplayExiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.skeletons.ls_artefacts_controller.IGameController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.IGameController"
}

### last_stand.skeletons.ls_artefacts_controller.IGameController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.IGameController"
}

### last_stand.skeletons.ls_artefacts_controller.IGameController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.IGameController"
}

### last_stand.skeletons.ls_artefacts_controller.IGameController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.IGameController"
}

### last_stand.skeletons.ls_artefacts_controller.IGameController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.IGameController"
}

### last_stand.skeletons.ls_artefacts_controller.IGameController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.IGameController"
}

### last_stand.skeletons.ls_artefacts_controller.IGameController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.IGameController"
}

### last_stand.skeletons.ls_artefacts_controller.IGameController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.IGameController"
}

### last_stand.skeletons.ls_artefacts_controller.IGameController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.IGameController"
}

### last_stand.skeletons.ls_artefacts_controller.IGameController.onServerReplayEntering

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.IGameController"
}

### last_stand.skeletons.ls_artefacts_controller.IGameController.onServerReplayExiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.IGameController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "artefactsSorted", 
    "geArtefactIDFromOpenToken", 
    "getArtefact", 
    "getArtefactIDByIndex", 
    "getArtefactProgressPointsCost", 
    "getArtefactsCount", 
    "getAvailableArtefactProgress", 
    "getCurrentArtefactProgress", 
    "getFinalArtefact", 
    "getIndex", 
    "getKingRewardArtefact", 
    "getLackOfPointsForArtefact", 
    "getLackOfPointsForArtefacts", 
    "getLastUnopenedArtefactId", 
    "getMainGift", 
    "getMaxArtefactsProgress", 
    "getProgressPointsQuantity", 
    "getRareAttachmentsFromArtefact", 
    "isAnyArtefactsHasLootBoxGift", 
    "isArtefactHasLootBoxGift", 
    "isArtefactOpened", 
    "isArtefactReceived", 
    "isEnabled", 
    "isFinalArtefact", 
    "isKingRewardArtefact", 
    "isProgressCompleted", 
    "onArtefactSettingsUpdated", 
    "onArtefactStatusUpdated", 
    "onProgressPointsUpdated", 
    "openArtefact", 
    "regularArtefacts", 
    "remainNotOpened", 
    "resetSelectedArtefactID", 
    "selectedArtefactID"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.artefactsSorted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.geArtefactIDFromOpenToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getArtefact

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getArtefactIDByIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getArtefactProgressPointsCost

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getArtefactsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getAvailableArtefactProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getCurrentArtefactProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getFinalArtefact

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getIndex

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getKingRewardArtefact

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getLackOfPointsForArtefact

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getLackOfPointsForArtefacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getLastUnopenedArtefactId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getMainGift

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getMaxArtefactsProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getProgressPointsQuantity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getRareAttachmentsFromArtefact

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isAnyArtefactsHasLootBoxGift

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isArtefactHasLootBoxGift

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isArtefactOpened

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isArtefactReceived

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isFinalArtefact

- Kind: method
- Signature: (self, artefect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isKingRewardArtefact

- Kind: method
- Signature: (self, artefect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isProgressCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.openArtefact

- Kind: method
- Signature: (self, artefactID, isSkipQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.regularArtefacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.remainNotOpened

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.resetSelectedArtefactID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.selectedArtefactID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.skeletons.ls_artefacts_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.IGameController.fini (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.IGameController.init (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.IGameController.onConnected (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.IGameController.onDisconnected (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.IGameController.onLobbyInited (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.IGameController.onLobbyStarted (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.IGameController.onServerReplayEntering (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.IGameController.onServerReplayExiting (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.IGameController — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.artefactsSorted (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.geArtefactIDFromOpenToken (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getArtefact (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getArtefactIDByIndex (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getArtefactProgressPointsCost (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getArtefactsCount (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getAvailableArtefactProgress (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getCurrentArtefactProgress (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getFinalArtefact (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getIndex (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getKingRewardArtefact (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getLackOfPointsForArtefact (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getLackOfPointsForArtefacts (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getLastUnopenedArtefactId (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getMainGift (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getMaxArtefactsProgress (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getProgressPointsQuantity (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getRareAttachmentsFromArtefact (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isAnyArtefactsHasLootBoxGift (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isArtefactHasLootBoxGift (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isArtefactOpened (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isArtefactReceived (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isEnabled (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isFinalArtefact (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isKingRewardArtefact (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isProgressCompleted (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.openArtefact (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.regularArtefacts (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.remainNotOpened (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.resetSelectedArtefactID (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — DECLARES_PROPERTY → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.selectedArtefactID (Runtime property descriptor)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.skeletons.ls_artefacts_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:44Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 45 relationships.
