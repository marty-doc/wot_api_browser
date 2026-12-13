# account_helpers.challenges runtime API

- Module: account_helpers.challenges
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:40Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### account_helpers.challenges

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AccountCommands", 
    "CHALLENGES_PDATA_KEY", 
    "Challenges", 
    "_getProxy", 
    "absolute_import", 
    "partial", 
    "synchronizeDicts", 
    "typing"
  ]
}

### account_helpers.challenges.CHALLENGES_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.challenges.Challenges

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_Challenges__onGetCacheResponse", 
    "activateChallenge", 
    "completeActiveChallenge", 
    "completeActiveQuest", 
    "failActiveQuest", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "resetChallengeProgress", 
    "restartChallenge", 
    "setActiveChallengeAttempts", 
    "setChallengeCompletions", 
    "setChallengeRestartsUsed", 
    "surrenderChallenge", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.challenges.Challenges._Challenges__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges.Challenges.activateChallenge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges.Challenges.completeActiveChallenge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges.Challenges.completeActiveQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges.Challenges.failActiveQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges.Challenges.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges.Challenges.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges.Challenges.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges.Challenges.resetChallengeProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges.Challenges.restartChallenge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges.Challenges.setActiveChallengeAttempts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges.Challenges.setChallengeCompletions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges.Challenges.setChallengeRestartsUsed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges.Challenges.surrenderChallenge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges.Challenges.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges._getProxy

- Kind: function
- Signature: (callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.challenges.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.challenges.synchronizeDicts

- Kind: function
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

- account_helpers.challenges.Challenges — DECLARES_METHOD → account_helpers.challenges.Challenges._Challenges__onGetCacheResponse (Runtime class dictionary)
- account_helpers.challenges.Challenges — DECLARES_METHOD → account_helpers.challenges.Challenges.activateChallenge (Runtime class dictionary)
- account_helpers.challenges.Challenges — DECLARES_METHOD → account_helpers.challenges.Challenges.completeActiveChallenge (Runtime class dictionary)
- account_helpers.challenges.Challenges — DECLARES_METHOD → account_helpers.challenges.Challenges.completeActiveQuest (Runtime class dictionary)
- account_helpers.challenges.Challenges — DECLARES_METHOD → account_helpers.challenges.Challenges.failActiveQuest (Runtime class dictionary)
- account_helpers.challenges.Challenges — DECLARES_METHOD → account_helpers.challenges.Challenges.getCache (Runtime class dictionary)
- account_helpers.challenges.Challenges — DECLARES_METHOD → account_helpers.challenges.Challenges.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.challenges.Challenges — DECLARES_METHOD → account_helpers.challenges.Challenges.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.challenges.Challenges — DECLARES_METHOD → account_helpers.challenges.Challenges.resetChallengeProgress (Runtime class dictionary)
- account_helpers.challenges.Challenges — DECLARES_METHOD → account_helpers.challenges.Challenges.restartChallenge (Runtime class dictionary)
- account_helpers.challenges.Challenges — DECLARES_METHOD → account_helpers.challenges.Challenges.setActiveChallengeAttempts (Runtime class dictionary)
- account_helpers.challenges.Challenges — DECLARES_METHOD → account_helpers.challenges.Challenges.setChallengeCompletions (Runtime class dictionary)
- account_helpers.challenges.Challenges — DECLARES_METHOD → account_helpers.challenges.Challenges.setChallengeRestartsUsed (Runtime class dictionary)
- account_helpers.challenges.Challenges — DECLARES_METHOD → account_helpers.challenges.Challenges.surrenderChallenge (Runtime class dictionary)
- account_helpers.challenges.Challenges — DECLARES_METHOD → account_helpers.challenges.Challenges.synchronize (Runtime class dictionary)
- account_helpers.challenges.Challenges — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.challenges.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.challenges — IMPORTS → AccountCommands (Runtime module namespace reference)
- account_helpers.challenges — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:04Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 19 relationships.
