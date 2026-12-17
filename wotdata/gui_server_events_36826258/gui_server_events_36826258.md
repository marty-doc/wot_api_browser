# gui.server_events runtime API

- Module: gui.server_events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:43:44Z
- Symbols: 194
- Resources: 0

## Runtime symbols

### gui.server_events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "EventsCache", 
    "IBattleMattersController", 
    "IEventsCache", 
    "_EventsCache", 
    "anniversary_helper", 
    "awards", 
    "awards_formatters", 
    "battle_royale_formatters", 
    "bonuses", 
    "bonuses_wot_plus", 
    "caches", 
    "cond_formatters", 
    "conditions", 
    "daily_quests", 
    "event_items", 
    "events_constants", 
    "events_dispatcher", 
    "events_helpers", 
    "finders", 
    "formatters", 
    "getBattleMattersController", 
    "getServerEventsConfig", 
    "modifiers", 
    "parsers", 
    "personal_missions_cache", 
    "personal_missions_navigation", 
    "personal_progress", 
    "pm_constants", 
    "prefetcher", 
    "recruit_helper", 
    "settings", 
    "weekly_quests"
  ]
}

### gui.server_events.IBattleMattersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "fini", 
    "getBattleMattersQuests", 
    "getCompensationBattleMattersQuests", 
    "getCompletedBattleMattersQuests", 
    "getCompletedBattleMattersQuestsCount", 
    "getCountBattleMattersQuests", 
    "getCurrentQuest", 
    "getDelayedRewardCurrencyToken", 
    "getDelayedRewardToken", 
    "getFinalQuest", 
    "getIntermediateQuests", 
    "getNotCompletedBattleMattersQuests", 
    "getQuestByIdx", 
    "getQuestProgress", 
    "getQuestsWithDelayedReward", 
    "getRegularBattleMattersQuests", 
    "getSelectedVehicle", 
    "hasAccessToken", 
    "hasDelayedRewards", 
    "hasDelayedRewardsInQuest", 
    "hasLinkedIntermediateQuest", 
    "init", 
    "isActive", 
    "isBattleMattersQuest", 
    "isBattleMattersQuestID", 
    "isCompensationBattleMattersQuest", 
    "isCompensationBattleMattersQuestID", 
    "isEnabled", 
    "isFinalQuest", 
    "isFinished", 
    "isIntermediateBattleMattersQuest", 
    "isIntermediateBattleMattersQuestID", 
    "isPaused", 
    "isRegularBattleMattersQuest", 
    "isRegularBattleMattersQuestID", 
    "onFinish", 
    "onStateChanged", 
    "progressWatcher", 
    "showAwardView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.IBattleMattersController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.getBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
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
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.getCompensationBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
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
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.getCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.getCountBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.getDelayedRewardCurrencyToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.getDelayedRewardToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.getFinalQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.getIntermediateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.getNotCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.getQuestByIdx

- Kind: method
- Signature: (self, questIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.getQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.getQuestsWithDelayedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.getRegularBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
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
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.hasDelayedRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.hasDelayedRewardsInQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.hasLinkedIntermediateQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.isBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.isBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.isCompensationBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.isCompensationBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.isFinalQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.isIntermediateBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.isIntermediateBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.isRegularBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.isRegularBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IBattleMattersController.progressWatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.showAwardView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questsData", 
      "clientCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.IEventsCache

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

### gui.server_events.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache", 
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

### gui.server_events.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events._EventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 102, 
  "attribute_names": [
    "USER_QUESTS", 
    "_EventsCache__battleRoyaleController", 
    "_EventsCache__clearCache", 
    "_EventsCache__clearInvalidateCallback", 
    "_EventsCache__clearQuestsItemsCache", 
    "_EventsCache__convertQuests2actions", 
    "_EventsCache__epicController", 
    "_EventsCache__getActionsData", 
    "_EventsCache__getActionsEntitiesData", 
    "_EventsCache__getAnnouncedActions", 
    "_EventsCache__getCommonQuestsIterator", 
    "_EventsCache__getDailyQuestsData", 
    "_EventsCache__getDailyQuestsIterator", 
    "_EventsCache__getEventsData", 
    "_EventsCache__getPersonalMissionsHiddenQuests", 
    "_EventsCache__getPersonalQuestsData", 
    "_EventsCache__getQuestsData", 
    "_EventsCache__getUnitData", 
    "_EventsCache__getUnitRestrictions", 
    "_EventsCache__getUnitXpFactors", 
    "_EventsCache__getWeeklyQuestsData", 
    "_EventsCache__getWeeklyQuestsIterator", 
    "_EventsCache__invalidateCompensations", 
    "_EventsCache__invalidateData", 
    "_EventsCache__loadInvalidateCallback", 
    "_EventsCache__onDailyQuestsInfoChange", 
    "_EventsCache__onInvalidateNearestQuests", 
    "_EventsCache__onLockedQuestsChanged", 
    "_EventsCache__onServerSettingsChange", 
    "_EventsCache__onWeeklyQuestsInfoChange", 
    "_EventsCache__syncActionsWithQuests", 
    "_getActions", 
    "_getActionsGroups", 
    "_getCachedQuest", 
    "_getDailyQuests", 
    "_getQuests", 
    "_getQuestsGroups", 
    "_makeAction", 
    "_makeQuest", 
    "_makeQuestsRelations", 
    "battle_matters", 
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
    "lobbyContext", 
    "prefetcher", 
    "questsProgress", 
    "rankedController", 
    "rareAchievesCache", 
    "requestQuestProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync", 
    "weeklyQuests"
  ], 
  "bases": [
    "skeletons.gui.server_events.IEventsCache"
  ]
}

### gui.server_events._EventsCache._EventsCache__clearCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__clearInvalidateCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__clearQuestsItemsCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__convertQuests2actions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1069, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__getActionsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__getActionsEntitiesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__getCommonQuestsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__getDailyQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1090, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__getDailyQuestsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__getEventsData

- Kind: method
- Signature: (cls, eventsTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventsTypeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__getPersonalMissionsHiddenQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__getPersonalQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__getQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1084, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__getUnitData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__getUnitRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__getUnitXpFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__getWeeklyQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__getWeeklyQuestsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__invalidateCompensations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__invalidateData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 946, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__loadInvalidateCallback

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "duration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__onDailyQuestsInfoChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__onInvalidateNearestQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__onLockedQuestsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__onServerSettingsChange

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events._EventsCache._EventsCache__onWeeklyQuestsInfoChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._EventsCache__syncActionsWithQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 1050, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._getActionsGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 864, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._getCachedQuest

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 880, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 726, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "makeRelations", 
      "specialQuestsGroup"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._getQuestsGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 818, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._makeAction

- Kind: method
- Signature: (self, aID, aData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "aID", 
      "aData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 901, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache._makeQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "qID", 
      "qData", 
      "maker"
    ], 
    "code_flags": 75, 
    "defaults": [
      "<default:gui.server_events.EventsCache.DefaultQuestMaker>"
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 889, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.server_events._EventsCache._makeQuestsRelations

- Kind: method
- Signature: (cls, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "quests"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 916, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 3, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 3, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 3, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 710, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 707, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.requestQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/EventsCache.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events._EventsCache.update

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events._EventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.weeklyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events.getBattleMattersController

- Kind: function
- Signature: (manager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "manager"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/__init__.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.getServerEventsConfig

- Kind: function
- Signature: (manager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "manager"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/__init__.py", 
    "first_line": 12, 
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

- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.fini (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.init (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isActive (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_PROPERTY → gui.server_events.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.server_events.IBattleMattersController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.init (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.start (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.update (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_PROPERTY → gui.server_events.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.IEventsCache — DECLARES_PROPERTY → gui.server_events.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.IEventsCache — DECLARES_PROPERTY → gui.server_events.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.IEventsCache — DECLARES_PROPERTY → gui.server_events.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.IEventsCache — DECLARES_PROPERTY → gui.server_events.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__clearCache (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__clearInvalidateCallback (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__clearQuestsItemsCache (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__convertQuests2actions (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getActionsData (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getActionsEntitiesData (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getAnnouncedActions (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getCommonQuestsIterator (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getDailyQuestsData (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getDailyQuestsIterator (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getEventsData (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getPersonalMissionsHiddenQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getPersonalQuestsData (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getQuestsData (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getUnitData (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getUnitRestrictions (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getUnitXpFactors (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getWeeklyQuestsData (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getWeeklyQuestsIterator (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__invalidateCompensations (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__invalidateData (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__loadInvalidateCallback (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__onDailyQuestsInfoChange (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__onInvalidateNearestQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__onLockedQuestsChanged (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__onServerSettingsChange (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__onWeeklyQuestsInfoChange (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__syncActionsWithQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._getActions (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._getActionsGroups (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._getCachedQuest (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._getDailyQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._getQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._getQuestsGroups (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._makeAction (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._makeQuest (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._makeQuestsRelations (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.clear (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.fini (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getActions (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getCompensation (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getEvents (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getGroups (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getItemAction (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getRentAction (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.init (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.requestQuestProgress (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.start (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.stop (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.update (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_PROPERTY → gui.server_events._EventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events._EventsCache — DECLARES_PROPERTY → gui.server_events._EventsCache.isStarted (Runtime property descriptor)
- gui.server_events._EventsCache — DECLARES_PROPERTY → gui.server_events._EventsCache.prefetcher (Runtime property descriptor)
- gui.server_events._EventsCache — DECLARES_PROPERTY → gui.server_events._EventsCache.questsProgress (Runtime property descriptor)
- gui.server_events._EventsCache — DECLARES_PROPERTY → gui.server_events._EventsCache.waitForSync (Runtime property descriptor)
- gui.server_events._EventsCache — DECLARES_PROPERTY → gui.server_events._EventsCache.weeklyQuests (Runtime property descriptor)
- gui.server_events._EventsCache — INHERITS → skeletons.gui.server_events.IEventsCache (Runtime class __bases__)
- gui.server_events — IMPORTS → gui.server_events.EventsCache (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.anniversary_helper (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.awards (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.awards_formatters (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.battle_royale_formatters (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.bonuses (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.bonuses_wot_plus (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.caches (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.cond_formatters (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.conditions (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.daily_quests (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.event_items (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.events_constants (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.events_dispatcher (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.events_helpers (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.finders (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.formatters (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.modifiers (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.parsers (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.personal_missions_cache (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.personal_missions_navigation (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.personal_progress (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.pm_constants (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.prefetcher (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.recruit_helper (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.settings (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.weekly_quests (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:43:44Z | runtime_introspection | Read-only REPL inventory: 194 symbols and 218 relationships.
