# one_time_gift.gui.state_machine.states runtime API

- Module: one_time_gift.gui.state_machine.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:09:24Z
- Symbols: 86
- Resources: 0

## Runtime symbols

### one_time_gift.gui.state_machine.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "AdditionalRewardsState", 
    "BranchListType", 
    "BranchSelectionBaseState", 
    "BranchSelectionRootState", 
    "CollectorsCompensationRewardState", 
    "ConditionTransition", 
    "EnteredState", 
    "ErrorState", 
    "FullBranchRewardState", 
    "FullBranchSelectionState", 
    "InfoState", 
    "IntroBaseState", 
    "IntroState", 
    "NewbieBranchRewardState", 
    "NewbieBranchSelectionEmptyState", 
    "NewbieBranchSelectionState", 
    "OTGEvent", 
    "OTGStateID", 
    "RootState", 
    "RouterState", 
    "State", 
    "StateEvent", 
    "StateFlags", 
    "StringEvent", 
    "StringEventTransition", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "helpers", 
    "logging", 
    "otg_event_dispatcher", 
    "otg_processors", 
    "partial", 
    "pushOTGErrorNotificationFromCode", 
    "typing"
  ]
}

### one_time_gift.gui.state_machine.states.AdditionalRewardsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_AdditionalRewardsState__onRewardsReceived", 
    "_AdditionalRewardsState__showFullAdditionalRewards", 
    "_Node__counter", 
    "_onEntered"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### one_time_gift.gui.state_machine.states.AdditionalRewardsState._AdditionalRewardsState__onRewardsReceived

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.AdditionalRewardsState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/state_machine/states.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.AdditionalRewardsState._AdditionalRewardsState__showFullAdditionalRewards

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.AdditionalRewardsState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewards"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/state_machine/states.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.AdditionalRewardsState._onEntered

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.AdditionalRewardsState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### one_time_gift.gui.state_machine.states.BranchListType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "NEWBIE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### one_time_gift.gui.state_machine.states.BranchSelectionBaseState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_onEntered", 
    "allVehiclesPurchased", 
    "branchListType", 
    "configure", 
    "stateID"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### one_time_gift.gui.state_machine.states.BranchSelectionBaseState._onEntered

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.BranchSelectionBaseState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/state_machine/states.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.BranchSelectionBaseState.configure

- Kind: method
- Signature: (self, onInfoClickTarget, onConfirmTarget, onCancelTarget)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.BranchSelectionBaseState", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "onInfoClickTarget", 
      "onConfirmTarget", 
      "onCancelTarget"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/state_machine/states.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.BranchSelectionRootState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Node__counter", 
    "configure", 
    "full", 
    "history"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### one_time_gift.gui.state_machine.states.BranchSelectionRootState.configure

- Kind: method
- Signature: (self, infoState, rewardBranchNewbie, rewardBranchFull, rewardAdditional)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.BranchSelectionRootState", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "infoState", 
      "rewardBranchNewbie", 
      "rewardBranchFull", 
      "rewardAdditional"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/state_machine/states.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.BranchSelectionRootState.full

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.state_machine.states.BranchSelectionRootState"
}

### one_time_gift.gui.state_machine.states.BranchSelectionRootState.history

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.state_machine.states.BranchSelectionRootState"
}

### one_time_gift.gui.state_machine.states.CollectorsCompensationRewardState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Node__counter", 
    "_onEntered"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### one_time_gift.gui.state_machine.states.CollectorsCompensationRewardState._onEntered

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.CollectorsCompensationRewardState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### one_time_gift.gui.state_machine.states.ConditionTransition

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

### one_time_gift.gui.state_machine.states.ConditionTransition.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.ConditionTransition", 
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

### one_time_gift.gui.state_machine.states.ConditionTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.ConditionTransition", 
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

### one_time_gift.gui.state_machine.states.EnteredState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter", 
    "configure", 
    "error", 
    "intro", 
    "rewardAdditional"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### one_time_gift.gui.state_machine.states.EnteredState.configure

- Kind: method
- Signature: (self, root)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.EnteredState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "root"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/state_machine/states.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.EnteredState.error

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.state_machine.states.EnteredState"
}

### one_time_gift.gui.state_machine.states.EnteredState.intro

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.state_machine.states.EnteredState"
}

### one_time_gift.gui.state_machine.states.EnteredState.rewardAdditional

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.state_machine.states.EnteredState"
}

### one_time_gift.gui.state_machine.states.ErrorState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Node__counter", 
    "_onEntered"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### one_time_gift.gui.state_machine.states.ErrorState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.ErrorState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/state_machine/states.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.FullBranchRewardState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Node__counter", 
    "_onEntered"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### one_time_gift.gui.state_machine.states.FullBranchRewardState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.FullBranchRewardState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/state_machine/states.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.FullBranchSelectionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Node__counter", 
    "branchListType", 
    "stateID"
  ], 
  "bases": [
    "one_time_gift.gui.state_machine.states.BranchSelectionBaseState"
  ]
}

### one_time_gift.gui.state_machine.states.InfoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Node__counter", 
    "stateID"
  ], 
  "bases": [
    "one_time_gift.gui.state_machine.states.IntroBaseState"
  ]
}

### one_time_gift.gui.state_machine.states.IntroBaseState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_onEntered", 
    "showAnimation", 
    "stateID"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### one_time_gift.gui.state_machine.states.IntroBaseState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.IntroBaseState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/state_machine/states.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.IntroState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Node__counter", 
    "showAnimation", 
    "stateID"
  ], 
  "bases": [
    "one_time_gift.gui.state_machine.states.IntroBaseState"
  ]
}

### one_time_gift.gui.state_machine.states.NewbieBranchRewardState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Node__counter", 
    "_onEntered"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### one_time_gift.gui.state_machine.states.NewbieBranchRewardState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.NewbieBranchRewardState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/state_machine/states.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.NewbieBranchSelectionEmptyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Node__counter", 
    "allVehiclesPurchased", 
    "branchListType", 
    "stateID"
  ], 
  "bases": [
    "one_time_gift.gui.state_machine.states.BranchSelectionBaseState"
  ]
}

### one_time_gift.gui.state_machine.states.NewbieBranchSelectionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Node__counter", 
    "branchListType", 
    "stateID"
  ], 
  "bases": [
    "one_time_gift.gui.state_machine.states.BranchSelectionBaseState"
  ]
}

### one_time_gift.gui.state_machine.states.OTGEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CONFIRM", 
    "ENTRY_POINT_CLICK", 
    "ERROR", 
    "INFO_CLICK", 
    "INTRO_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.state_machine.states.OTGStateID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ENTERED", 
    "ENTERED_INITIAL", 
    "ERROR", 
    "FINAL", 
    "INFO", 
    "INTRO", 
    "REWARD_ADDITIONAL", 
    "REWARD_BRANCH_FULL", 
    "REWARD_BRANCH_NEWBIE", 
    "REWARD_COLLECTOR", 
    "ROOT", 
    "ROOT_START", 
    "ROOT_WAIT", 
    "SELECTION", 
    "SELECTION_EMPTY", 
    "SELECTION_FULL", 
    "SELECTION_HISTORY", 
    "SELECTION_INITIAL", 
    "SELECTION_NEWBIE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.state_machine.states.RootState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Node__counter", 
    "_onEntered", 
    "configure", 
    "wait"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### one_time_gift.gui.state_machine.states.RootState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.RootState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/state_machine/states.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.RootState.configure

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.RootState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/state_machine/states.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.RootState.wait

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.state_machine.states.RootState"
}

### one_time_gift.gui.state_machine.states.RouterState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Node__counter", 
    "_onEntered"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### one_time_gift.gui.state_machine.states.RouterState._onEntered

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.RouterState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/state_machine/states.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_Node__counter", 
    "_State__descendantsCache", 
    "_State__flags", 
    "_State__isEntered", 
    "_State__stateID", 
    "_onEntered", 
    "_onExited", 
    "addChild", 
    "addChildState", 
    "addTransition", 
    "clear", 
    "configure", 
    "enter", 
    "exit", 
    "getChildrenStates", 
    "getEnteredChildrenStates", 
    "getFlags", 
    "getHistoryStates", 
    "getInitial", 
    "getMachine", 
    "getRecursiveChildrenStates", 
    "getStateID", 
    "getTransitions", 
    "isAtomic", 
    "isCompound", 
    "isEntered", 
    "isFinal", 
    "isHistory", 
    "isInitial", 
    "isMachine", 
    "isParallel", 
    "isSingular", 
    "removeChild", 
    "removeChildState", 
    "removeTransition"
  ], 
  "bases": [
    "frameworks_common.state_machine.node.Node"
  ]
}

### one_time_gift.gui.state_machine.states.State._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.addChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.addChildState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.addTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transition", 
      "target"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.configure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### one_time_gift.gui.state_machine.states.State.enter

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.exit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.getChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.getEnteredChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.getHistoryStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.getInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.getRecursiveChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.getTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.isAtomic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.isEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.isFinal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.isHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.isInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.isMachine

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.isParallel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.isSingular

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.removeChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.removeChildState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.State.removeTransition

- Kind: method
- Signature: (self, transition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.State", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "transition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.StateEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_StateEvent__arguments", 
    "getArgument"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.state_machine.states.StateEvent.getArgument

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.StateEvent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/events.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.StateFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.state_machine.states.StringEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_StringEvent__token", 
    "token"
  ], 
  "bases": [
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

### one_time_gift.gui.state_machine.states.StringEvent.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.state_machine.states.StringEvent"
}

### one_time_gift.gui.state_machine.states.StringEventTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Node__counter", 
    "_StringEventTransition__token", 
    "execute"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.BaseTransition"
  ]
}

### one_time_gift.gui.state_machine.states.StringEventTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.states.StringEventTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/transitions.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### one_time_gift.gui.state_machine.states.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.state_machine.states.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.state_machine.states.pushOTGErrorNotificationFromCode

- Kind: function
- Signature: (errStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "errStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/messages.py", 
    "first_line": 13, 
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

- one_time_gift.gui.state_machine.states.AdditionalRewardsState — DECLARES_METHOD → one_time_gift.gui.state_machine.states.AdditionalRewardsState._AdditionalRewardsState__onRewardsReceived (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.AdditionalRewardsState — DECLARES_METHOD → one_time_gift.gui.state_machine.states.AdditionalRewardsState._AdditionalRewardsState__showFullAdditionalRewards (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.AdditionalRewardsState — DECLARES_METHOD → one_time_gift.gui.state_machine.states.AdditionalRewardsState._onEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.AdditionalRewardsState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.BranchListType — INHERITS → enum.Enum (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.BranchSelectionBaseState — DECLARES_METHOD → one_time_gift.gui.state_machine.states.BranchSelectionBaseState._onEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.BranchSelectionBaseState — DECLARES_METHOD → one_time_gift.gui.state_machine.states.BranchSelectionBaseState.configure (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.BranchSelectionBaseState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.BranchSelectionRootState — DECLARES_METHOD → one_time_gift.gui.state_machine.states.BranchSelectionRootState.configure (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.BranchSelectionRootState — DECLARES_PROPERTY → one_time_gift.gui.state_machine.states.BranchSelectionRootState.full (Runtime property descriptor)
- one_time_gift.gui.state_machine.states.BranchSelectionRootState — DECLARES_PROPERTY → one_time_gift.gui.state_machine.states.BranchSelectionRootState.history (Runtime property descriptor)
- one_time_gift.gui.state_machine.states.BranchSelectionRootState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.CollectorsCompensationRewardState — DECLARES_METHOD → one_time_gift.gui.state_machine.states.CollectorsCompensationRewardState._onEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.CollectorsCompensationRewardState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.ConditionTransition — DECLARES_METHOD → one_time_gift.gui.state_machine.states.ConditionTransition.clear (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.ConditionTransition — DECLARES_METHOD → one_time_gift.gui.state_machine.states.ConditionTransition.execute (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.ConditionTransition — INHERITS → frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.EnteredState — DECLARES_METHOD → one_time_gift.gui.state_machine.states.EnteredState.configure (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.EnteredState — DECLARES_PROPERTY → one_time_gift.gui.state_machine.states.EnteredState.error (Runtime property descriptor)
- one_time_gift.gui.state_machine.states.EnteredState — DECLARES_PROPERTY → one_time_gift.gui.state_machine.states.EnteredState.intro (Runtime property descriptor)
- one_time_gift.gui.state_machine.states.EnteredState — DECLARES_PROPERTY → one_time_gift.gui.state_machine.states.EnteredState.rewardAdditional (Runtime property descriptor)
- one_time_gift.gui.state_machine.states.EnteredState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.ErrorState — DECLARES_METHOD → one_time_gift.gui.state_machine.states.ErrorState._onEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.ErrorState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.FullBranchRewardState — DECLARES_METHOD → one_time_gift.gui.state_machine.states.FullBranchRewardState._onEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.FullBranchRewardState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.FullBranchSelectionState — INHERITS → one_time_gift.gui.state_machine.states.BranchSelectionBaseState (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.InfoState — INHERITS → one_time_gift.gui.state_machine.states.IntroBaseState (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.IntroBaseState — DECLARES_METHOD → one_time_gift.gui.state_machine.states.IntroBaseState._onEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.IntroBaseState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.IntroState — INHERITS → one_time_gift.gui.state_machine.states.IntroBaseState (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.NewbieBranchRewardState — DECLARES_METHOD → one_time_gift.gui.state_machine.states.NewbieBranchRewardState._onEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.NewbieBranchRewardState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.NewbieBranchSelectionEmptyState — INHERITS → one_time_gift.gui.state_machine.states.BranchSelectionBaseState (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.NewbieBranchSelectionState — INHERITS → one_time_gift.gui.state_machine.states.BranchSelectionBaseState (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.OTGEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.OTGStateID — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.RootState — DECLARES_METHOD → one_time_gift.gui.state_machine.states.RootState._onEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.RootState — DECLARES_METHOD → one_time_gift.gui.state_machine.states.RootState.configure (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.RootState — DECLARES_PROPERTY → one_time_gift.gui.state_machine.states.RootState.wait (Runtime property descriptor)
- one_time_gift.gui.state_machine.states.RootState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.RouterState — DECLARES_METHOD → one_time_gift.gui.state_machine.states.RouterState._onEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.RouterState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.StateEvent — DECLARES_METHOD → one_time_gift.gui.state_machine.states.StateEvent.getArgument (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.StateEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State._onEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State._onExited (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.addChild (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.addChildState (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.addTransition (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.clear (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.configure (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.enter (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.exit (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.getChildrenStates (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.getEnteredChildrenStates (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.getFlags (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.getHistoryStates (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.getInitial (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.getMachine (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.getRecursiveChildrenStates (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.getStateID (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.getTransitions (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.isAtomic (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.isCompound (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.isEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.isFinal (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.isHistory (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.isInitial (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.isMachine (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.isParallel (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.isSingular (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.removeChild (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.removeChildState (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — DECLARES_METHOD → one_time_gift.gui.state_machine.states.State.removeTransition (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.State — INHERITS → frameworks_common.state_machine.node.Node (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.StringEventTransition — DECLARES_METHOD → one_time_gift.gui.state_machine.states.StringEventTransition.execute (Runtime class dictionary)
- one_time_gift.gui.state_machine.states.StringEventTransition — INHERITS → frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.StringEvent — DECLARES_PROPERTY → one_time_gift.gui.state_machine.states.StringEvent.token (Runtime property descriptor)
- one_time_gift.gui.state_machine.states.StringEvent — INHERITS → frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- one_time_gift.gui.state_machine.states.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.state_machine.states — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- one_time_gift.gui.state_machine.states — IMPORTS → logging (Runtime module namespace reference)
- one_time_gift.gui.state_machine.states — IMPORTS → one_time_gift.gui.shared.event_dispatcher (Runtime module namespace reference)
- one_time_gift.gui.state_machine.states — IMPORTS → one_time_gift.gui.shared.processors (Runtime module namespace reference)
- one_time_gift.gui.state_machine.states — IMPORTS → one_time_gift.gui.state_machine.state_helpers (Runtime module namespace reference)
- one_time_gift.gui.state_machine.states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:09:24Z | runtime_introspection | Read-only REPL inventory: 86 symbols and 88 relationships.
