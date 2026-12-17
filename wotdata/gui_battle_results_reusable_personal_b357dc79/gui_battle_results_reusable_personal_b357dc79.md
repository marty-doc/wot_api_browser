# gui.battle_results.reusable.personal runtime API

- Module: gui.battle_results.reusable.personal
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:28Z
- Symbols: 178
- Resources: 0

## Runtime symbols

### gui.battle_results.reusable.personal

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "EconomicsRecordsChains", 
    "IEventsCache", 
    "IItemsCache", 
    "PREMIUM_TYPE", 
    "PersonalAvatarInfo", 
    "PersonalInfo", 
    "PlayerSatisfactionRating", 
    "PostBattleRankInfo", 
    "ReusableInfoFactory", 
    "SquadBonusInfo", 
    "_LifeTimeInfo", 
    "_RECORD", 
    "dependency", 
    "namedtuple", 
    "records", 
    "shared", 
    "sort_keys", 
    "typing"
  ]
}

### gui.battle_results.reusable.personal.EconomicsRecordsChains

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 60, 
  "attribute_names": [
    "_EconomicsRecordsChains__buildCreditsReplayForPremType", 
    "_EconomicsRecordsChains__buildCreditsReplayForWotPlus", 
    "_EconomicsRecordsChains__buildFreeXPReplayForWotPlus", 
    "_EconomicsRecordsChains__buildXPReplayForWotPlus", 
    "_EconomicsRecordsChains__getPremiumSquadCreditsFactor", 
    "_EconomicsRecordsChains__getWotPlusFactor", 
    "_EconomicsRecordsChains__isPremCreditsBonusEnabled", 
    "_EconomicsRecordsChains__isPremXpBonusEnabled", 
    "_EconomicsRecordsChains__updatePremiumXPFactor", 
    "_addCrystalResults", 
    "_addMoneyResults", 
    "_addXPResults", 
    "_additionalRecords", 
    "_baseCredits", 
    "_baseCreditsWithWotPlus", 
    "_baseFreeXP", 
    "_baseFreeXPAdd", 
    "_baseFreeXPAddWithWotPlus", 
    "_baseFreeXPWithWotPlus", 
    "_baseXP", 
    "_baseXPAdd", 
    "_baseXPAddWithWotPlus", 
    "_baseXPWithWotPlus", 
    "_crystal", 
    "_crystalDetails", 
    "_goldRecords", 
    "_premiumCredits", 
    "_premiumCreditsWithWotPlus", 
    "_premiumFreeXP", 
    "_premiumFreeXPAdd", 
    "_premiumFreeXPAddWithWotPlus", 
    "_premiumFreeXPWithWotPlus", 
    "_premiumPlusCredits", 
    "_premiumPlusCreditsWithWotPlus", 
    "_premiumPlusFreeXP", 
    "_premiumPlusFreeXPAdd", 
    "_premiumPlusFreeXPAddWithWotPlus", 
    "_premiumPlusFreeXPWithWotPlus", 
    "_premiumPlusXP", 
    "_premiumPlusXPAdd", 
    "_premiumPlusXPAddWithWotPlus", 
    "_premiumPlusXPWithWotPlus", 
    "_premiumXP", 
    "_premiumXPAdd", 
    "_premiumXPAddWithWotPlus", 
    "_premiumXPWithWotPlus", 
    "_tmenXPRecordsChains", 
    "addResults", 
    "getBaseCreditsRecords", 
    "getBaseXPRecords", 
    "getCreditsDiff", 
    "getCrystalDetails", 
    "getCrystalRecords", 
    "getMoneyRecords", 
    "getPremiumCreditsRecords", 
    "getPremiumXPAddRecords", 
    "getPremiumXPRecords", 
    "getTmenXPRecords", 
    "getXPDiff", 
    "getXPRecords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.personal.EconomicsRecordsChains._EconomicsRecordsChains__buildCreditsReplayForPremType

- Kind: method
- Signature: (self, targetPremiumType, results, replay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.EconomicsRecordsChains", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "targetPremiumType", 
      "results", 
      "replay"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/economics_records.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.EconomicsRecordsChains._EconomicsRecordsChains__buildCreditsReplayForWotPlus

- Kind: method
- Signature: (self, targetPremiumType, results, replay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.EconomicsRecordsChains", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "targetPremiumType", 
      "results", 
      "replay"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/economics_records.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.EconomicsRecordsChains._EconomicsRecordsChains__buildFreeXPReplayForWotPlus

- Kind: method
- Signature: (self, results, replay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.EconomicsRecordsChains", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "results", 
      "replay"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/economics_records.py", 
    "first_line": 650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.EconomicsRecordsChains._EconomicsRecordsChains__buildXPReplayForWotPlus

- Kind: method
- Signature: (self, isHighScope, results, replay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.EconomicsRecordsChains", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isHighScope", 
      "results", 
      "replay"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/economics_records.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.EconomicsRecordsChains._EconomicsRecordsChains__getPremiumSquadCreditsFactor

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.EconomicsRecordsChains", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_results.reusable.personal.EconomicsRecordsChains._EconomicsRecordsChains__getWotPlusFactor

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.EconomicsRecordsChains", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_results.reusable.personal.EconomicsRecordsChains._EconomicsRecordsChains__updatePremiumXPFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.EconomicsRecordsChains", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "replay", 
      "results", 
      "premType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/battle_results/reusable/economics_records.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.EconomicsRecordsChains._addCrystalResults

- Kind: method
- Signature: (self, connector, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.EconomicsRecordsChains", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "connector", 
      "results"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/economics_records.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.EconomicsRecordsChains._addMoneyResults

- Kind: method
- Signature: (self, connector, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.EconomicsRecordsChains", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "connector", 
      "results"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/economics_records.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.EconomicsRecordsChains._addXPResults

- Kind: method
- Signature: (self, connector, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.EconomicsRecordsChains", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "connector", 
      "results"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/economics_records.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.EconomicsRecordsChains.addResults

- Kind: method
- Signature: (self, _, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.EconomicsRecordsChains", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "results"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/economics_records.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.EconomicsRecordsChains.getBaseCreditsRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.EconomicsRecordsChains", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/economics_records.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.EconomicsRecordsChains.getBaseXPRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.EconomicsRecordsChains", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/economics_records.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.EconomicsRecordsChains.getCreditsDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.EconomicsRecordsChains", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/economics_records.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.EconomicsRecordsChains.getCrystalDetails

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.EconomicsRecordsChains", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/economics_records.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.EconomicsRecordsChains.getCrystalRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.EconomicsRecordsChains", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/economics_records.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.EconomicsRecordsChains.getMoneyRecords

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.EconomicsRecordsChains", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "premiumType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/battle_results/reusable/economics_records.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.EconomicsRecordsChains.getPremiumCreditsRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.EconomicsRecordsChains", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/economics_records.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.EconomicsRecordsChains.getPremiumXPAddRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.EconomicsRecordsChains", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/economics_records.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.EconomicsRecordsChains.getPremiumXPRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.EconomicsRecordsChains", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/economics_records.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.EconomicsRecordsChains.getTmenXPRecords

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.EconomicsRecordsChains", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "premiumType", 
      "addBonusApplied"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "False"
    ], 
    "filename": "scripts/client/gui/battle_results/reusable/economics_records.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.EconomicsRecordsChains.getXPDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.EconomicsRecordsChains", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/economics_records.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.EconomicsRecordsChains.getXPRecords

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.EconomicsRecordsChains", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "premiumType", 
      "addBonusApplied"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "False"
    ], 
    "filename": "scripts/client/gui/battle_results/reusable/economics_records.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.personal.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache"
}

### gui.battle_results.reusable.personal.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache"
}

### gui.battle_results.reusable.personal.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache"
}

### gui.battle_results.reusable.personal.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache"
}

### gui.battle_results.reusable.personal.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.IEventsCache"
}

### gui.battle_results.reusable.personal.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.battle_results.reusable.personal.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.IItemsCache"
}

### gui.battle_results.reusable.personal.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.IItemsCache"
}

### gui.battle_results.reusable.personal.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.IItemsCache"
}

### gui.battle_results.reusable.personal.PREMIUM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AFFECTING_TYPES", 
    "AFFECTING_TYPES_SET", 
    "ANY", 
    "BASIC", 
    "NONE", 
    "PLUS", 
    "TYPES_SORTED", 
    "VIP", 
    "activePremium", 
    "initialData"
  ], 
  "bases": []
}

### gui.battle_results.reusable.personal.PREMIUM_TYPE.activePremium

- Kind: method
- Signature: (cls, premMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PREMIUM_TYPE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "premMask"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PREMIUM_TYPE.initialData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PREMIUM_TYPE", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalAvatarInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_PersonalAvatarInfo__accountDBID", 
    "_PersonalAvatarInfo__clanDBID", 
    "_PersonalAvatarInfo__commendationsReceived", 
    "_PersonalAvatarInfo__eligibleForCrystalRewards", 
    "_PersonalAvatarInfo__extInfo", 
    "_PersonalAvatarInfo__fairplayViolations", 
    "_PersonalAvatarInfo__isPrematureLeave", 
    "_PersonalAvatarInfo__playerSatisfactionRating", 
    "_PersonalAvatarInfo__squadBonusInfo", 
    "_PersonalAvatarInfo__team", 
    "_PersonalAvatarInfo__winnerIfDraw", 
    "accountDBID", 
    "clanDBID", 
    "commendationsReceived", 
    "eligibleForCrystalRewards", 
    "extensionInfo", 
    "getPenaltyDetails", 
    "getPersonalSquadFlags", 
    "hasPenalties", 
    "isPrematureLeave", 
    "playerSatisfactionRating", 
    "team", 
    "winnerIfDraw"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.personal.PersonalAvatarInfo.accountDBID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.PersonalAvatarInfo"
}

### gui.battle_results.reusable.personal.PersonalAvatarInfo.clanDBID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.PersonalAvatarInfo"
}

### gui.battle_results.reusable.personal.PersonalAvatarInfo.commendationsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.PersonalAvatarInfo"
}

### gui.battle_results.reusable.personal.PersonalAvatarInfo.eligibleForCrystalRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.PersonalAvatarInfo"
}

### gui.battle_results.reusable.personal.PersonalAvatarInfo.extensionInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.PersonalAvatarInfo"
}

### gui.battle_results.reusable.personal.PersonalAvatarInfo.getPenaltyDetails

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalAvatarInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalAvatarInfo.getPersonalSquadFlags

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalAvatarInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalAvatarInfo.hasPenalties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalAvatarInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalAvatarInfo.isPrematureLeave

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.PersonalAvatarInfo"
}

### gui.battle_results.reusable.personal.PersonalAvatarInfo.playerSatisfactionRating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.PersonalAvatarInfo"
}

### gui.battle_results.reusable.personal.PersonalAvatarInfo.team

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.PersonalAvatarInfo"
}

### gui.battle_results.reusable.personal.PersonalAvatarInfo.winnerIfDraw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.PersonalAvatarInfo"
}

### gui.battle_results.reusable.personal.PersonalInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 61, 
  "attribute_names": [
    "_PersonalInfo__PM2Progress", 
    "_PersonalInfo__avatar", 
    "_PersonalInfo__c11nProgress", 
    "_PersonalInfo__collectRequiredData", 
    "_PersonalInfo__dogTags", 
    "_PersonalInfo__goldBankGain", 
    "_PersonalInfo__isAddXPBonusApplied", 
    "_PersonalInfo__isObserver", 
    "_PersonalInfo__isTeamKiller", 
    "_PersonalInfo__isWotPlus", 
    "_PersonalInfo__lifeTimeInfo", 
    "_PersonalInfo__premiumMask", 
    "_PersonalInfo__prestigeResults", 
    "_PersonalInfo__progressiveReward", 
    "_PersonalInfo__questTokensConvertion", 
    "_PersonalInfo__questTokensCount", 
    "_PersonalInfo__questsProgress", 
    "_PersonalInfo__rankInfo", 
    "_PersonalInfo__vehicles", 
    "_PersonalInfo__wotPlusTier", 
    "_PersonalInfo__xpProgress", 
    "_economicsRecords", 
    "avatar", 
    "getAchievements", 
    "getBaseCreditsRecords", 
    "getBaseXPRecords", 
    "getC11nProgress", 
    "getCreditsDiff", 
    "getCrystalDetailsRecords", 
    "getCrystalRecords", 
    "getDogTagsProgress", 
    "getGoldBankGain", 
    "getLifeTimeInfo", 
    "getMoneyRecords", 
    "getPM2Progress", 
    "getPremiumCreditsRecords", 
    "getPremiumXPAddRecords", 
    "getPremiumXPRecords", 
    "getPrestigeResults", 
    "getProgressiveReward", 
    "getQuestTokensConvertion", 
    "getQuestTokensCount", 
    "getQuestsProgress", 
    "getRankInfo", 
    "getTmenXPRecords", 
    "getVehicleCDsIterator", 
    "getVehicleItemsIterator", 
    "getXPDiff", 
    "getXPRecords", 
    "hasAnyPremium", 
    "isAddXPBonusApplied", 
    "isObserver", 
    "isPremium", 
    "isPremiumPlus", 
    "isPremiumVIP", 
    "isTeamKiller", 
    "isWotPlus", 
    "itemsCache", 
    "updateXPEarnings", 
    "wotPlusTier", 
    "xpProgress"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.UnpackedInfo"
  ]
}

### gui.battle_results.reusable.personal.PersonalInfo._PersonalInfo__collectRequiredData

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.avatar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo"
}

### gui.battle_results.reusable.personal.PersonalInfo.getAchievements

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getBaseCreditsRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getBaseXPRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getC11nProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getCreditsDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getCrystalDetailsRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getCrystalRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getDogTagsProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getGoldBankGain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getLifeTimeInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getMoneyRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getPM2Progress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getPremiumCreditsRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getPremiumXPAddRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getPremiumXPRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getPrestigeResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getQuestTokensConvertion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getQuestTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getQuestsProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getRankInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getTmenXPRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getVehicleCDsIterator

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getVehicleItemsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getXPDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.getXPRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.hasAnyPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo"
}

### gui.battle_results.reusable.personal.PersonalInfo.isAddXPBonusApplied

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo"
}

### gui.battle_results.reusable.personal.PersonalInfo.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo"
}

### gui.battle_results.reusable.personal.PersonalInfo.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo"
}

### gui.battle_results.reusable.personal.PersonalInfo.isPremiumPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo"
}

### gui.battle_results.reusable.personal.PersonalInfo.isPremiumVIP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo"
}

### gui.battle_results.reusable.personal.PersonalInfo.isTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo"
}

### gui.battle_results.reusable.personal.PersonalInfo.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo"
}

### gui.battle_results.reusable.personal.PersonalInfo.updateXPEarnings

- Kind: method
- Signature: (self, extraXPData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extraXPData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PersonalInfo.wotPlusTier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo"
}

### gui.battle_results.reusable.personal.PersonalInfo.xpProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.PersonalInfo"
}

### gui.battle_results.reusable.personal.PlayerSatisfactionRating

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BETTER", 
    "NONE", 
    "USUAL", 
    "WORSE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.battle_results.reusable.personal.PostBattleRankInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "fromDict", 
    "shieldHP", 
    "shieldState"
  ], 
  "bases": [
    "gui.ranked_battles.ranked_models.PostBattleRankInfo"
  ]
}

### gui.battle_results.reusable.personal.PostBattleRankInfo.fromDict

- Kind: method
- Signature: (cls, dictWithInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.PostBattleRankInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "dictWithInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.PostBattleRankInfo.shieldHP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.PostBattleRankInfo"
}

### gui.battle_results.reusable.personal.PostBattleRankInfo.shieldState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal.PostBattleRankInfo"
}

### gui.battle_results.reusable.personal.ReusableInfoFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "Keys", 
    "_ReusableInfoFactory__default", 
    "_ReusableInfoFactory__getForBonusType", 
    "_ReusableInfoFactory__infoForBonusType", 
    "addForBonusType", 
    "avatarInfoForBonusType", 
    "avatarsInfoForBonusType", 
    "commonInfoForBonusType", 
    "fairplayViolationForBonusType", 
    "personalInfoForBonusType", 
    "playerInfoForBonusType", 
    "playersInfoForBonusType", 
    "setDefaults", 
    "squadBonusInfoForBonusType", 
    "teamBasesInfoForBonusType", 
    "vehicleDetailedInfoForBonusType", 
    "vehicleSummarizeInfoForBonusType", 
    "vehiclesInfoForBonusType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.personal.ReusableInfoFactory._ReusableInfoFactory__getForBonusType

- Kind: method
- Signature: (cls, bonusType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonusType", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.ReusableInfoFactory.addForBonusType

- Kind: method
- Signature: (cls, bonusType, key, infoCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonusType", 
      "key", 
      "infoCls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.ReusableInfoFactory.avatarInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.ReusableInfoFactory.avatarsInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.ReusableInfoFactory.commonInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.ReusableInfoFactory.fairplayViolationForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.ReusableInfoFactory.personalInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.ReusableInfoFactory.playerInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.ReusableInfoFactory.playersInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.ReusableInfoFactory.setDefaults

- Kind: method
- Signature: (cls, defaults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "defaults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.ReusableInfoFactory.squadBonusInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.ReusableInfoFactory.teamBasesInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.ReusableInfoFactory.vehicleDetailedInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.ReusableInfoFactory.vehicleSummarizeInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.ReusableInfoFactory.vehiclesInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.SquadBonusInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SquadBonusInfo__joinedOnArena", 
    "_SquadBonusInfo__size", 
    "_SquadBonusInfo__vehicles", 
    "eventsCache", 
    "getSquadFlags", 
    "getVehiclesLevelsDistance", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.personal.SquadBonusInfo.getSquadFlags

- Kind: method
- Signature: (self, vehicleID, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.SquadBonusInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "intCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal.SquadBonusInfo.getVehiclesLevelsDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal.SquadBonusInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal._LifeTimeInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_LifeTimeInfo(isKilled, lifeTime)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isKilled", 
    "lifeTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_results.reusable.personal._LifeTimeInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal._LifeTimeInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal._LifeTimeInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _LifeTimeInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal._LifeTimeInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.personal._LifeTimeInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _LifeTimeInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.personal._LifeTimeInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_results.reusable.personal._LifeTimeInfo.isKilled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal._LifeTimeInfo"
}

### gui.battle_results.reusable.personal._LifeTimeInfo.lifeTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.personal._LifeTimeInfo"
}

### gui.battle_results.reusable.personal._RECORD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ARENA_UNIQUE_ID", 
    "AVATARS", 
    "COMMON", 
    "COMMON_BOTS", 
    "PERSONAL", 
    "PERSONAL_AVATAR", 
    "PLAYERS", 
    "TOP_LEVEL_RECORDS", 
    "VEHICLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.personal.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_results.reusable.personal.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.personal.EconomicsRecordsChains._EconomicsRecordsChains__buildCreditsReplayForPremType (Runtime class dictionary)
- gui.battle_results.reusable.personal.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.personal.EconomicsRecordsChains._EconomicsRecordsChains__buildCreditsReplayForWotPlus (Runtime class dictionary)
- gui.battle_results.reusable.personal.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.personal.EconomicsRecordsChains._EconomicsRecordsChains__buildFreeXPReplayForWotPlus (Runtime class dictionary)
- gui.battle_results.reusable.personal.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.personal.EconomicsRecordsChains._EconomicsRecordsChains__buildXPReplayForWotPlus (Runtime class dictionary)
- gui.battle_results.reusable.personal.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.personal.EconomicsRecordsChains._EconomicsRecordsChains__getPremiumSquadCreditsFactor (Runtime class dictionary)
- gui.battle_results.reusable.personal.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.personal.EconomicsRecordsChains._EconomicsRecordsChains__getWotPlusFactor (Runtime class dictionary)
- gui.battle_results.reusable.personal.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.personal.EconomicsRecordsChains._EconomicsRecordsChains__updatePremiumXPFactor (Runtime class dictionary)
- gui.battle_results.reusable.personal.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.personal.EconomicsRecordsChains._addCrystalResults (Runtime class dictionary)
- gui.battle_results.reusable.personal.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.personal.EconomicsRecordsChains._addMoneyResults (Runtime class dictionary)
- gui.battle_results.reusable.personal.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.personal.EconomicsRecordsChains._addXPResults (Runtime class dictionary)
- gui.battle_results.reusable.personal.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.personal.EconomicsRecordsChains.addResults (Runtime class dictionary)
- gui.battle_results.reusable.personal.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.personal.EconomicsRecordsChains.getBaseCreditsRecords (Runtime class dictionary)
- gui.battle_results.reusable.personal.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.personal.EconomicsRecordsChains.getBaseXPRecords (Runtime class dictionary)
- gui.battle_results.reusable.personal.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.personal.EconomicsRecordsChains.getCreditsDiff (Runtime class dictionary)
- gui.battle_results.reusable.personal.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.personal.EconomicsRecordsChains.getCrystalDetails (Runtime class dictionary)
- gui.battle_results.reusable.personal.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.personal.EconomicsRecordsChains.getCrystalRecords (Runtime class dictionary)
- gui.battle_results.reusable.personal.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.personal.EconomicsRecordsChains.getMoneyRecords (Runtime class dictionary)
- gui.battle_results.reusable.personal.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.personal.EconomicsRecordsChains.getPremiumCreditsRecords (Runtime class dictionary)
- gui.battle_results.reusable.personal.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.personal.EconomicsRecordsChains.getPremiumXPAddRecords (Runtime class dictionary)
- gui.battle_results.reusable.personal.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.personal.EconomicsRecordsChains.getPremiumXPRecords (Runtime class dictionary)
- gui.battle_results.reusable.personal.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.personal.EconomicsRecordsChains.getTmenXPRecords (Runtime class dictionary)
- gui.battle_results.reusable.personal.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.personal.EconomicsRecordsChains.getXPDiff (Runtime class dictionary)
- gui.battle_results.reusable.personal.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.personal.EconomicsRecordsChains.getXPRecords (Runtime class dictionary)
- gui.battle_results.reusable.personal.EconomicsRecordsChains — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.clear (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.fini (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getActions (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getCompensation (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getEvents (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getGroups (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getItemAction (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getQuests (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getRentAction (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.init (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.start (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.stop (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IEventsCache.update (Runtime class dictionary)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_PROPERTY → gui.battle_results.reusable.personal.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_PROPERTY → gui.battle_results.reusable.personal.IEventsCache.isStarted (Runtime property descriptor)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_PROPERTY → gui.battle_results.reusable.personal.IEventsCache.prefetcher (Runtime property descriptor)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_PROPERTY → gui.battle_results.reusable.personal.IEventsCache.questsProgress (Runtime property descriptor)
- gui.battle_results.reusable.personal.IEventsCache — DECLARES_PROPERTY → gui.battle_results.reusable.personal.IEventsCache.waitForSync (Runtime property descriptor)
- gui.battle_results.reusable.personal.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.personal.IItemsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IItemsCache.fini (Runtime class dictionary)
- gui.battle_results.reusable.personal.IItemsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IItemsCache.init (Runtime class dictionary)
- gui.battle_results.reusable.personal.IItemsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_results.reusable.personal.IItemsCache — DECLARES_METHOD → gui.battle_results.reusable.personal.IItemsCache.update (Runtime class dictionary)
- gui.battle_results.reusable.personal.IItemsCache — DECLARES_PROPERTY → gui.battle_results.reusable.personal.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_results.reusable.personal.IItemsCache — DECLARES_PROPERTY → gui.battle_results.reusable.personal.IItemsCache.items (Runtime property descriptor)
- gui.battle_results.reusable.personal.IItemsCache — DECLARES_PROPERTY → gui.battle_results.reusable.personal.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_results.reusable.personal.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_results.reusable.personal.PREMIUM_TYPE — DECLARES_METHOD → gui.battle_results.reusable.personal.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.battle_results.reusable.personal.PREMIUM_TYPE — DECLARES_METHOD → gui.battle_results.reusable.personal.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalAvatarInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalAvatarInfo.getPenaltyDetails (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalAvatarInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalAvatarInfo.getPersonalSquadFlags (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalAvatarInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalAvatarInfo.hasPenalties (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalAvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.personal.PersonalAvatarInfo.accountDBID (Runtime property descriptor)
- gui.battle_results.reusable.personal.PersonalAvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.personal.PersonalAvatarInfo.clanDBID (Runtime property descriptor)
- gui.battle_results.reusable.personal.PersonalAvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.personal.PersonalAvatarInfo.commendationsReceived (Runtime property descriptor)
- gui.battle_results.reusable.personal.PersonalAvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.personal.PersonalAvatarInfo.eligibleForCrystalRewards (Runtime property descriptor)
- gui.battle_results.reusable.personal.PersonalAvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.personal.PersonalAvatarInfo.extensionInfo (Runtime property descriptor)
- gui.battle_results.reusable.personal.PersonalAvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.personal.PersonalAvatarInfo.isPrematureLeave (Runtime property descriptor)
- gui.battle_results.reusable.personal.PersonalAvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.personal.PersonalAvatarInfo.playerSatisfactionRating (Runtime property descriptor)
- gui.battle_results.reusable.personal.PersonalAvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.personal.PersonalAvatarInfo.team (Runtime property descriptor)
- gui.battle_results.reusable.personal.PersonalAvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.personal.PersonalAvatarInfo.winnerIfDraw (Runtime property descriptor)
- gui.battle_results.reusable.personal.PersonalAvatarInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo._PersonalInfo__collectRequiredData (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getAchievements (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getBaseCreditsRecords (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getBaseXPRecords (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getC11nProgress (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getCreditsDiff (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getCrystalDetailsRecords (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getCrystalRecords (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getDogTagsProgress (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getGoldBankGain (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getLifeTimeInfo (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getMoneyRecords (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getPM2Progress (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getPremiumCreditsRecords (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getPremiumXPAddRecords (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getPremiumXPRecords (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getPrestigeResults (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getProgressiveReward (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getQuestTokensConvertion (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getQuestTokensCount (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getQuestsProgress (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getRankInfo (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getTmenXPRecords (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getVehicleCDsIterator (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getVehicleItemsIterator (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getXPDiff (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.getXPRecords (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PersonalInfo.updateXPEarnings (Runtime class dictionary)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_PROPERTY → gui.battle_results.reusable.personal.PersonalInfo.avatar (Runtime property descriptor)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_PROPERTY → gui.battle_results.reusable.personal.PersonalInfo.hasAnyPremium (Runtime property descriptor)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_PROPERTY → gui.battle_results.reusable.personal.PersonalInfo.isAddXPBonusApplied (Runtime property descriptor)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_PROPERTY → gui.battle_results.reusable.personal.PersonalInfo.isObserver (Runtime property descriptor)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_PROPERTY → gui.battle_results.reusable.personal.PersonalInfo.isPremium (Runtime property descriptor)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_PROPERTY → gui.battle_results.reusable.personal.PersonalInfo.isPremiumPlus (Runtime property descriptor)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_PROPERTY → gui.battle_results.reusable.personal.PersonalInfo.isPremiumVIP (Runtime property descriptor)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_PROPERTY → gui.battle_results.reusable.personal.PersonalInfo.isTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_PROPERTY → gui.battle_results.reusable.personal.PersonalInfo.isWotPlus (Runtime property descriptor)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_PROPERTY → gui.battle_results.reusable.personal.PersonalInfo.wotPlusTier (Runtime property descriptor)
- gui.battle_results.reusable.personal.PersonalInfo — DECLARES_PROPERTY → gui.battle_results.reusable.personal.PersonalInfo.xpProgress (Runtime property descriptor)
- gui.battle_results.reusable.personal.PersonalInfo — INHERITS → gui.battle_results.reusable.shared.UnpackedInfo (Runtime class __bases__)
- gui.battle_results.reusable.personal.PlayerSatisfactionRating — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.battle_results.reusable.personal.PostBattleRankInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.PostBattleRankInfo.fromDict (Runtime class dictionary)
- gui.battle_results.reusable.personal.PostBattleRankInfo — DECLARES_PROPERTY → gui.battle_results.reusable.personal.PostBattleRankInfo.shieldHP (Runtime property descriptor)
- gui.battle_results.reusable.personal.PostBattleRankInfo — DECLARES_PROPERTY → gui.battle_results.reusable.personal.PostBattleRankInfo.shieldState (Runtime property descriptor)
- gui.battle_results.reusable.personal.PostBattleRankInfo — INHERITS → gui.ranked_battles.ranked_models.PostBattleRankInfo (Runtime class __bases__)
- gui.battle_results.reusable.personal.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.personal.ReusableInfoFactory._ReusableInfoFactory__getForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.personal.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.personal.ReusableInfoFactory.addForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.personal.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.personal.ReusableInfoFactory.avatarInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.personal.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.personal.ReusableInfoFactory.avatarsInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.personal.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.personal.ReusableInfoFactory.commonInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.personal.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.personal.ReusableInfoFactory.fairplayViolationForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.personal.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.personal.ReusableInfoFactory.personalInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.personal.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.personal.ReusableInfoFactory.playerInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.personal.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.personal.ReusableInfoFactory.playersInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.personal.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.personal.ReusableInfoFactory.setDefaults (Runtime class dictionary)
- gui.battle_results.reusable.personal.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.personal.ReusableInfoFactory.squadBonusInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.personal.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.personal.ReusableInfoFactory.teamBasesInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.personal.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.personal.ReusableInfoFactory.vehicleDetailedInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.personal.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.personal.ReusableInfoFactory.vehicleSummarizeInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.personal.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.personal.ReusableInfoFactory.vehiclesInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.personal.ReusableInfoFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.personal.SquadBonusInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.SquadBonusInfo.getSquadFlags (Runtime class dictionary)
- gui.battle_results.reusable.personal.SquadBonusInfo — DECLARES_METHOD → gui.battle_results.reusable.personal.SquadBonusInfo.getVehiclesLevelsDistance (Runtime class dictionary)
- gui.battle_results.reusable.personal.SquadBonusInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.personal._LifeTimeInfo — DECLARES_METHOD → gui.battle_results.reusable.personal._LifeTimeInfo._asdict (Runtime class dictionary)
- gui.battle_results.reusable.personal._LifeTimeInfo — DECLARES_METHOD → gui.battle_results.reusable.personal._LifeTimeInfo._make (Runtime class dictionary)
- gui.battle_results.reusable.personal._LifeTimeInfo — DECLARES_METHOD → gui.battle_results.reusable.personal._LifeTimeInfo._replace (Runtime class dictionary)
- gui.battle_results.reusable.personal._LifeTimeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.personal._LifeTimeInfo.isKilled (Runtime property descriptor)
- gui.battle_results.reusable.personal._LifeTimeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.personal._LifeTimeInfo.lifeTime (Runtime property descriptor)
- gui.battle_results.reusable.personal._LifeTimeInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.reusable.personal._RECORD — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.personal — IMPORTS → gui.battle_results.reusable.records (Runtime module namespace reference)
- gui.battle_results.reusable.personal — IMPORTS → gui.battle_results.reusable.shared (Runtime module namespace reference)
- gui.battle_results.reusable.personal — IMPORTS → gui.battle_results.reusable.sort_keys (Runtime module namespace reference)
- gui.battle_results.reusable.personal — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_results.reusable.personal — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:28Z | runtime_introspection | Read-only REPL inventory: 178 symbols and 180 relationships.
