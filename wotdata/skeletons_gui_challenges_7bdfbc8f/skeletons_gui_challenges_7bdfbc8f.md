# skeletons.gui.challenges runtime API

- Module: skeletons.gui.challenges
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:00Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### skeletons.gui.challenges

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "IChallengesController", 
    "IGameController", 
    "absolute_import", 
    "typing"
  ]
}

### skeletons.gui.challenges.IChallengesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "activateChallenge", 
    "activeChallengeID", 
    "availableChallenges", 
    "challengesAvailableForCompletions", 
    "getChallenge", 
    "getChallengeProgress", 
    "getNearestChallengeFinishTime", 
    "getSoonEndingChallenges", 
    "getSoonEndingChallengesForCompletions", 
    "getSortedChallenges", 
    "getTimeToNearestChallengeEnd", 
    "getTimeToUpdateAvailableChallenges", 
    "isChallengeCompleted", 
    "isEnabled", 
    "isEnoughMoneyForRestart", 
    "iterChallenges", 
    "onActiveChallengeChanged", 
    "onChallengesClientUpdated", 
    "onChallengesSettingsChanged", 
    "restartChallenge", 
    "surrenderChallenge", 
    "systemConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### skeletons.gui.challenges.IChallengesController.activateChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

### skeletons.gui.challenges.IChallengesController.activeChallengeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

### skeletons.gui.challenges.IChallengesController.availableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

### skeletons.gui.challenges.IChallengesController.challengesAvailableForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

### skeletons.gui.challenges.IChallengesController.getChallenge

- Kind: method
- Signature: (self, challengeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

### skeletons.gui.challenges.IChallengesController.getChallengeProgress

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

### skeletons.gui.challenges.IChallengesController.getNearestChallengeFinishTime

- Kind: method
- Signature: (self, challenges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

### skeletons.gui.challenges.IChallengesController.getSoonEndingChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

### skeletons.gui.challenges.IChallengesController.getSoonEndingChallengesForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

### skeletons.gui.challenges.IChallengesController.getSortedChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

### skeletons.gui.challenges.IChallengesController.getTimeToNearestChallengeEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

### skeletons.gui.challenges.IChallengesController.getTimeToUpdateAvailableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

### skeletons.gui.challenges.IChallengesController.isChallengeCompleted

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

### skeletons.gui.challenges.IChallengesController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

### skeletons.gui.challenges.IChallengesController.isEnoughMoneyForRestart

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

### skeletons.gui.challenges.IChallengesController.iterChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

### skeletons.gui.challenges.IChallengesController.restartChallenge

- Kind: method
- Signature: (self, challengeID, isFree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

### skeletons.gui.challenges.IChallengesController.surrenderChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

### skeletons.gui.challenges.IChallengesController.systemConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

### skeletons.gui.challenges.IGameController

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

### skeletons.gui.challenges.IGameController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IGameController"
}

### skeletons.gui.challenges.IGameController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IGameController"
}

### skeletons.gui.challenges.IGameController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IGameController"
}

### skeletons.gui.challenges.IGameController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IGameController"
}

### skeletons.gui.challenges.IGameController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IGameController"
}

### skeletons.gui.challenges.IGameController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IGameController"
}

### skeletons.gui.challenges.IGameController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IGameController"
}

### skeletons.gui.challenges.IGameController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IGameController"
}

### skeletons.gui.challenges.IGameController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IGameController"
}

### skeletons.gui.challenges.IGameController.onServerReplayEntering

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IGameController"
}

### skeletons.gui.challenges.IGameController.onServerReplayExiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.challenges.IGameController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.gui.challenges.IChallengesController — DECLARES_METHOD → skeletons.gui.challenges.IChallengesController.activateChallenge (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController — DECLARES_METHOD → skeletons.gui.challenges.IChallengesController.availableChallenges (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController — DECLARES_METHOD → skeletons.gui.challenges.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController — DECLARES_METHOD → skeletons.gui.challenges.IChallengesController.getChallenge (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController — DECLARES_METHOD → skeletons.gui.challenges.IChallengesController.getChallengeProgress (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController — DECLARES_METHOD → skeletons.gui.challenges.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController — DECLARES_METHOD → skeletons.gui.challenges.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController — DECLARES_METHOD → skeletons.gui.challenges.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController — DECLARES_METHOD → skeletons.gui.challenges.IChallengesController.getSortedChallenges (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController — DECLARES_METHOD → skeletons.gui.challenges.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController — DECLARES_METHOD → skeletons.gui.challenges.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController — DECLARES_METHOD → skeletons.gui.challenges.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController — DECLARES_METHOD → skeletons.gui.challenges.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController — DECLARES_METHOD → skeletons.gui.challenges.IChallengesController.iterChallenges (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController — DECLARES_METHOD → skeletons.gui.challenges.IChallengesController.restartChallenge (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController — DECLARES_METHOD → skeletons.gui.challenges.IChallengesController.surrenderChallenge (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController — DECLARES_PROPERTY → skeletons.gui.challenges.IChallengesController.activeChallengeID (Runtime property descriptor)
- skeletons.gui.challenges.IChallengesController — DECLARES_PROPERTY → skeletons.gui.challenges.IChallengesController.isEnabled (Runtime property descriptor)
- skeletons.gui.challenges.IChallengesController — DECLARES_PROPERTY → skeletons.gui.challenges.IChallengesController.systemConfig (Runtime property descriptor)
- skeletons.gui.challenges.IChallengesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.challenges.IGameController — DECLARES_METHOD → skeletons.gui.challenges.IGameController.fini (Runtime class dictionary)
- skeletons.gui.challenges.IGameController — DECLARES_METHOD → skeletons.gui.challenges.IGameController.init (Runtime class dictionary)
- skeletons.gui.challenges.IGameController — DECLARES_METHOD → skeletons.gui.challenges.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- skeletons.gui.challenges.IGameController — DECLARES_METHOD → skeletons.gui.challenges.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- skeletons.gui.challenges.IGameController — DECLARES_METHOD → skeletons.gui.challenges.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- skeletons.gui.challenges.IGameController — DECLARES_METHOD → skeletons.gui.challenges.IGameController.onConnected (Runtime class dictionary)
- skeletons.gui.challenges.IGameController — DECLARES_METHOD → skeletons.gui.challenges.IGameController.onDisconnected (Runtime class dictionary)
- skeletons.gui.challenges.IGameController — DECLARES_METHOD → skeletons.gui.challenges.IGameController.onLobbyInited (Runtime class dictionary)
- skeletons.gui.challenges.IGameController — DECLARES_METHOD → skeletons.gui.challenges.IGameController.onLobbyStarted (Runtime class dictionary)
- skeletons.gui.challenges.IGameController — DECLARES_METHOD → skeletons.gui.challenges.IGameController.onServerReplayEntering (Runtime class dictionary)
- skeletons.gui.challenges.IGameController — DECLARES_METHOD → skeletons.gui.challenges.IGameController.onServerReplayExiting (Runtime class dictionary)
- skeletons.gui.challenges.IGameController — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.challenges — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:00Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 33 relationships.
