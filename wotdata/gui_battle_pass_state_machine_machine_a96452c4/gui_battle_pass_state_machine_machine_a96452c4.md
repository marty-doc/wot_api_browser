# gui.battle_pass.state_machine.machine runtime API

- Module: gui.battle_pass.state_machine.machine
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:01Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### gui.battle_pass.state_machine.machine

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BattlePassStateMachine", 
    "ConditionTransition", 
    "StateMachine", 
    "_logger", 
    "absolute_import", 
    "isProgressionComplete", 
    "lockNotificationManager", 
    "logging", 
    "packToken", 
    "states", 
    "typing"
  ]
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_BattlePassStateMachine__chapterStyle", 
    "_BattlePassStateMachine__data", 
    "_BattlePassStateMachine__hasAnyReward", 
    "_BattlePassStateMachine__hasChoiceOption", 
    "_BattlePassStateMachine__hasStyleReward", 
    "_BattlePassStateMachine__hasVideo", 
    "_BattlePassStateMachine__manualFlow", 
    "_BattlePassStateMachine__packageRewards", 
    "_BattlePassStateMachine__rewards", 
    "_BattlePassStateMachine__rewardsToChoose", 
    "_BattlePassStateMachine__starterPack", 
    "_Node__counter", 
    "choice", 
    "clearChapterStyle", 
    "clearManualFlow", 
    "clearSelf", 
    "configure", 
    "extendRewards", 
    "getChosenStyleChapter", 
    "getLeftRewardsCount", 
    "getRewardsData", 
    "getRewardsToChoose", 
    "hasActiveFlow", 
    "hasRewardToChoose", 
    "lobby", 
    "post", 
    "removeRewardToChoose", 
    "reward", 
    "saveRewards", 
    "setChapterForStyle", 
    "setManualFlow", 
    "stop", 
    "video"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine"
  ]
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine._BattlePassStateMachine__hasAnyReward

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/machine.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine._BattlePassStateMachine__hasChoiceOption

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/machine.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine._BattlePassStateMachine__hasStyleReward

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/machine.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine._BattlePassStateMachine__hasVideo

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/machine.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.choice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.clearChapterStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/machine.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.clearManualFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/machine.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.clearSelf

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/machine.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.configure

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/machine.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.extendRewards

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/machine.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.getChosenStyleChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/machine.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.getLeftRewardsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/machine.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.getRewardsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/machine.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.getRewardsToChoose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/machine.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.hasActiveFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/machine.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.hasRewardToChoose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/machine.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.lobby

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.post

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/machine.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.removeRewardToChoose

- Kind: method
- Signature: (self, tokenID, isTaken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenID", 
      "isTaken"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/machine.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.reward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.saveRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "data", 
      "defaultRewards", 
      "chapterStyle", 
      "packageRewards", 
      "starterPack", 
      "rewardsToChoose"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_pass/state_machine/machine.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.setChapterForStyle

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/machine.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.setManualFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/machine.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/machine.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.BattlePassStateMachine.video

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.machine.BattlePassStateMachine"
}

### gui.battle_pass.state_machine.machine.ConditionTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ConditionTransition__condition", 
    "_ConditionTransition__invert", 
    "_Node__counter", 
    "clear", 
    "execute"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.BaseTransition"
  ]
}

### gui.battle_pass.state_machine.machine.ConditionTransition.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.ConditionTransition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/transitions.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.ConditionTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.ConditionTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/transitions.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.StateMachine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_StateMachine__acollect", 
    "_StateMachine__collect", 
    "_StateMachine__dcollect", 
    "_StateMachine__enter", 
    "_StateMachine__execute", 
    "_StateMachine__exit", 
    "_StateMachine__history", 
    "_StateMachine__isRunning", 
    "_StateMachine__notify", 
    "_StateMachine__observers", 
    "_StateMachine__pcollect", 
    "_StateMachine__restore", 
    "_StateMachine__select", 
    "_StateMachine__tick", 
    "_entered", 
    "_process", 
    "addState", 
    "connect", 
    "disconnect", 
    "getStateByID", 
    "isMachine", 
    "isRunning", 
    "isStateEntered", 
    "post", 
    "removeState", 
    "start", 
    "stop"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gui.battle_pass.state_machine.machine.StateMachine._StateMachine__acollect

- Kind: method
- Signature: (self, state, root, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "root", 
      "accumulation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.StateMachine._StateMachine__collect

- Kind: method
- Signature: (self, transition, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transition", 
      "accumulation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.StateMachine._StateMachine__dcollect

- Kind: method
- Signature: (self, state, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "accumulation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.StateMachine._StateMachine__enter

- Kind: method
- Signature: (self, transitions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transitions", 
      "event"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.StateMachine._StateMachine__execute

- Kind: method
- Signature: (self, states, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "states", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.StateMachine._StateMachine__exit

- Kind: method
- Signature: (self, transitions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "transitions"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.StateMachine._StateMachine__notify

- Kind: method
- Signature: (self, states, flag, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "states", 
      "flag", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.StateMachine._StateMachine__pcollect

- Kind: method
- Signature: (self, state, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "accumulation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.StateMachine._StateMachine__restore

- Kind: method
- Signature: (self, history, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "history", 
      "accumulation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.StateMachine._StateMachine__select

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.StateMachine._StateMachine__tick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.StateMachine._process

- Kind: method
- Signature: (self, transitions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transitions", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.StateMachine.addState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.StateMachine.connect

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.StateMachine.disconnect

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.StateMachine.getStateByID

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.StateMachine.isMachine

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.StateMachine.isRunning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.StateMachine.isStateEntered

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.StateMachine.post

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.StateMachine.removeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.StateMachine.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "doValidate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine.StateMachine.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.machine._logger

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

### gui.battle_pass.state_machine.machine.isProgressionComplete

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_pass.state_machine.machine.lockNotificationManager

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_pass.state_machine.machine.packToken

- Kind: function
- Signature: (tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/state_machine_helpers.py", 
    "first_line": 145, 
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

- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.BattlePassStateMachine._BattlePassStateMachine__hasAnyReward (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.BattlePassStateMachine._BattlePassStateMachine__hasChoiceOption (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.BattlePassStateMachine._BattlePassStateMachine__hasStyleReward (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.BattlePassStateMachine._BattlePassStateMachine__hasVideo (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.BattlePassStateMachine.clearChapterStyle (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.BattlePassStateMachine.clearManualFlow (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.BattlePassStateMachine.clearSelf (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.BattlePassStateMachine.configure (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.BattlePassStateMachine.extendRewards (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.BattlePassStateMachine.getChosenStyleChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.BattlePassStateMachine.getLeftRewardsCount (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.BattlePassStateMachine.getRewardsData (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.BattlePassStateMachine.getRewardsToChoose (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.BattlePassStateMachine.hasActiveFlow (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.BattlePassStateMachine.hasRewardToChoose (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.BattlePassStateMachine.post (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.BattlePassStateMachine.removeRewardToChoose (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.BattlePassStateMachine.saveRewards (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.BattlePassStateMachine.setChapterForStyle (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.BattlePassStateMachine.setManualFlow (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.BattlePassStateMachine.stop (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_PROPERTY → gui.battle_pass.state_machine.machine.BattlePassStateMachine.choice (Runtime property descriptor)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_PROPERTY → gui.battle_pass.state_machine.machine.BattlePassStateMachine.lobby (Runtime property descriptor)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_PROPERTY → gui.battle_pass.state_machine.machine.BattlePassStateMachine.reward (Runtime property descriptor)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — DECLARES_PROPERTY → gui.battle_pass.state_machine.machine.BattlePassStateMachine.video (Runtime property descriptor)
- gui.battle_pass.state_machine.machine.BattlePassStateMachine — INHERITS → frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- gui.battle_pass.state_machine.machine.ConditionTransition — DECLARES_METHOD → gui.battle_pass.state_machine.machine.ConditionTransition.clear (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.ConditionTransition — DECLARES_METHOD → gui.battle_pass.state_machine.machine.ConditionTransition.execute (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.ConditionTransition — INHERITS → frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- gui.battle_pass.state_machine.machine.StateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.StateMachine._StateMachine__acollect (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.StateMachine._StateMachine__collect (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.StateMachine._StateMachine__dcollect (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.StateMachine._StateMachine__enter (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.StateMachine._StateMachine__execute (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.StateMachine._StateMachine__exit (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.StateMachine._StateMachine__notify (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.StateMachine._StateMachine__pcollect (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.StateMachine._StateMachine__restore (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.StateMachine._StateMachine__select (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.StateMachine._StateMachine__tick (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.StateMachine._process (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.StateMachine.addState (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.StateMachine.connect (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.StateMachine.disconnect (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.StateMachine.getStateByID (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.StateMachine.isMachine (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.StateMachine.isRunning (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.StateMachine.isStateEntered (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.StateMachine.post (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.StateMachine.removeState (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.StateMachine.start (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine — DECLARES_METHOD → gui.battle_pass.state_machine.machine.StateMachine.stop (Runtime class dictionary)
- gui.battle_pass.state_machine.machine.StateMachine — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.battle_pass.state_machine.machine — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_pass.state_machine.machine — IMPORTS → gui.battle_pass.state_machine.states (Runtime module namespace reference)
- gui.battle_pass.state_machine.machine — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_pass.state_machine.machine — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:01Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 57 relationships.
