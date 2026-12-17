# gui.prb_control.entities.listener runtime API

- Module: gui.prb_control.entities.listener
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:22Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.listener

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "IGlobalListener", 
    "ILegacyListener", 
    "IPrbListener", 
    "IPreQueueListener", 
    "IStrongholdListener", 
    "IUnitListener"
  ]
}

### gui.prb_control.entities.listener.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.prb_control.entities.listener.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.ILegacyListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "onPlayerAdded", 
    "onPlayerRemoved", 
    "onPlayerRosterChanged", 
    "onPlayerStateChanged", 
    "onPlayerTeamNumberChanged", 
    "onPropertyUpdated", 
    "onRostersChanged", 
    "onSettingUpdated", 
    "onTeamStatesReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener"
  ]
}

### gui.prb_control.entities.listener.ILegacyListener.onPlayerAdded

- Kind: method
- Signature: (self, entity, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "playerInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.ILegacyListener.onPlayerRemoved

- Kind: method
- Signature: (self, entity, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "playerInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.ILegacyListener.onPlayerRosterChanged

- Kind: method
- Signature: (self, entity, actorInfo, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "actorInfo", 
      "playerInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.ILegacyListener.onPlayerStateChanged

- Kind: method
- Signature: (self, entity, roster, accountInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "roster", 
      "accountInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.ILegacyListener.onPlayerTeamNumberChanged

- Kind: method
- Signature: (self, entity, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "team"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.ILegacyListener.onPropertyUpdated

- Kind: method
- Signature: (self, entity, propertyName, propertyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "propertyName", 
      "propertyValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.ILegacyListener.onRostersChanged

- Kind: method
- Signature: (self, entity, rosters, full)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "rosters", 
      "full"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.ILegacyListener.onSettingUpdated

- Kind: method
- Signature: (self, entity, settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "settingName", 
      "settingValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.ILegacyListener.onTeamStatesReceived

- Kind: method
- Signature: (self, entity, team1State, team2State)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.ILegacyListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "team1State", 
      "team2State"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IPrbListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.listener.IPrbListener.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.listener.IPrbListener"
}

### gui.prb_control.entities.listener.IPrbListener.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.listener.IPrbListener"
}

### gui.prb_control.entities.listener.IPrbListener.startPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IPrbListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/listener.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IPrbListener.stopPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IPrbListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/listener.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IPreQueueListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "onPreQueueSettingsChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.prb_control.entities.listener.IPreQueueListener.onArenaJoinFailure

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IPreQueueListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/listener.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IPreQueueListener.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IPreQueueListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/listener.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IPreQueueListener.onEnqueueError

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IPreQueueListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/listener.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IPreQueueListener.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IPreQueueListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/listener.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IPreQueueListener.onKickedFromArena

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IPreQueueListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/listener.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IPreQueueListener.onKickedFromQueue

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IPreQueueListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/listener.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IPreQueueListener.onPreQueueSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IPreQueueListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/listener.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IStrongholdListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "onCommanderIsReady", 
    "onEventFrozenVehiclesChanged", 
    "onPlayersMatching", 
    "onSlotVehileFiltersChanged", 
    "onStrongholdDataChanged", 
    "onStrongholdDoBattleQueue", 
    "onStrongholdMaintenance", 
    "onStrongholdOnReadyStateChanged", 
    "onUpdateHeader", 
    "onUpdateReserve", 
    "onUpdateState", 
    "onUpdateTimer"
  ], 
  "bases": [
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.prb_control.entities.listener.IStrongholdListener.onCommanderIsReady

- Kind: method
- Signature: (self, isReady)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isReady"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IStrongholdListener.onEventFrozenVehiclesChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IStrongholdListener.onPlayersMatching

- Kind: method
- Signature: (self, isPlayersMatchingInProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPlayersMatchingInProgress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IStrongholdListener.onSlotVehileFiltersChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IStrongholdListener.onStrongholdDataChanged

- Kind: method
- Signature: (self, header, isFirstBattle, reserve, reserveOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "header", 
      "isFirstBattle", 
      "reserve", 
      "reserveOrder"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IStrongholdListener.onStrongholdDoBattleQueue

- Kind: method
- Signature: (self, isFirstBattle, readyButtonEnabled, reserveOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isFirstBattle", 
      "readyButtonEnabled", 
      "reserveOrder"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IStrongholdListener.onStrongholdMaintenance

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IStrongholdListener.onStrongholdOnReadyStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IStrongholdListener.onUpdateHeader

- Kind: method
- Signature: (self, header, isFirstBattle, isUnitFreezed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "header", 
      "isFirstBattle", 
      "isUnitFreezed"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IStrongholdListener.onUpdateReserve

- Kind: method
- Signature: (self, reserve, reserveOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reserve", 
      "reserveOrder"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IStrongholdListener.onUpdateState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IStrongholdListener.onUpdateTimer

- Kind: method
- Signature: (self, timer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IStrongholdListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IUnitListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "onUnitCurfewChanged", 
    "onUnitErrorReceived", 
    "onUnitExtraChanged", 
    "onUnitFlagsChanged", 
    "onUnitMembersListChanged", 
    "onUnitPlayerAdded", 
    "onUnitPlayerBecomeCreator", 
    "onUnitPlayerEnterOrLeaveArena", 
    "onUnitPlayerInfoChanged", 
    "onUnitPlayerNoLongerCreator", 
    "onUnitPlayerOnlineStatusChanged", 
    "onUnitPlayerProfileVehicleChanged", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerRolesChanged", 
    "onUnitPlayerStateChanged", 
    "onUnitPlayerVehDictChanged", 
    "onUnitPlayersListChanged", 
    "onUnitRejoin", 
    "onUnitRosterChanged", 
    "onUnitSearchFlagsChanged", 
    "onUnitSettingChanged", 
    "onUnitSizeChanged", 
    "onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.listener.IUnitIntroListener"
  ]
}

### gui.prb_control.entities.listener.IUnitListener.onUnitCurfewChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IUnitListener.onUnitErrorReceived

- Kind: method
- Signature: (self, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorCode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IUnitListener.onUnitExtraChanged

- Kind: method
- Signature: (self, extra)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extra"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IUnitListener.onUnitFlagsChanged

- Kind: method
- Signature: (self, flags, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "flags", 
      "timeLeft"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IUnitListener.onUnitMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerAdded

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerBecomeCreator

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerEnterOrLeaveArena

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerInfoChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerNoLongerCreator

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerOnlineStatusChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerProfileVehicleChanged

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDBID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerRemoved

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerRolesChanged

- Kind: method
- Signature: (self, pInfo, pPermissions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pInfo", 
      "pPermissions"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerStateChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayerVehDictChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IUnitListener.onUnitPlayersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IUnitListener.onUnitRejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IUnitListener.onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IUnitListener.onUnitSearchFlagsChanged

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IUnitListener.onUnitSettingChanged

- Kind: method
- Signature: (self, opCode, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "opCode", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IUnitListener.onUnitSizeChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.listener.IUnitListener.onUnitVehiclesChanged

- Kind: method
- Signature: (self, dbID, vInfos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.listener.IUnitListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "vInfos"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 173, 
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

- gui.prb_control.entities.listener.IGlobalListener — DECLARES_METHOD → gui.prb_control.entities.listener.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.prb_control.entities.listener.IGlobalListener — DECLARES_METHOD → gui.prb_control.entities.listener.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.prb_control.entities.listener.IGlobalListener — DECLARES_METHOD → gui.prb_control.entities.listener.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.prb_control.entities.listener.IGlobalListener — DECLARES_METHOD → gui.prb_control.entities.listener.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.prb_control.entities.listener.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.prb_control.entities.listener.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.prb_control.entities.listener.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.prb_control.entities.listener.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.prb_control.entities.listener.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.prb_control.entities.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.listener.ILegacyListener.onPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.listener.ILegacyListener.onPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.listener.ILegacyListener.onPlayerRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.listener.ILegacyListener.onPlayerStateChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.listener.ILegacyListener.onPlayerTeamNumberChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.listener.ILegacyListener.onPropertyUpdated (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.listener.ILegacyListener.onRostersChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.listener.ILegacyListener.onSettingUpdated (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.listener.ILegacyListener.onTeamStatesReceived (Runtime class dictionary)
- gui.prb_control.entities.listener.ILegacyListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener (Runtime class __bases__)
- gui.prb_control.entities.listener.IPrbListener — DECLARES_METHOD → gui.prb_control.entities.listener.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.prb_control.entities.listener.IPrbListener — DECLARES_METHOD → gui.prb_control.entities.listener.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.prb_control.entities.listener.IPrbListener — DECLARES_PROPERTY → gui.prb_control.entities.listener.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.prb_control.entities.listener.IPrbListener — DECLARES_PROPERTY → gui.prb_control.entities.listener.IPrbListener.prbEntity (Runtime property descriptor)
- gui.prb_control.entities.listener.IPrbListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.listener.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.listener.IPreQueueListener.onArenaJoinFailure (Runtime class dictionary)
- gui.prb_control.entities.listener.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.listener.IPreQueueListener.onDequeued (Runtime class dictionary)
- gui.prb_control.entities.listener.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.listener.IPreQueueListener.onEnqueueError (Runtime class dictionary)
- gui.prb_control.entities.listener.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.listener.IPreQueueListener.onEnqueued (Runtime class dictionary)
- gui.prb_control.entities.listener.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.listener.IPreQueueListener.onKickedFromArena (Runtime class dictionary)
- gui.prb_control.entities.listener.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.listener.IPreQueueListener.onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.listener.IPreQueueListener — DECLARES_METHOD → gui.prb_control.entities.listener.IPreQueueListener.onPreQueueSettingsChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IPreQueueListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.prb_control.entities.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.listener.IStrongholdListener.onCommanderIsReady (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.listener.IStrongholdListener.onEventFrozenVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.listener.IStrongholdListener.onPlayersMatching (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.listener.IStrongholdListener.onSlotVehileFiltersChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.listener.IStrongholdListener.onStrongholdDataChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.listener.IStrongholdListener.onStrongholdDoBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.listener.IStrongholdListener.onStrongholdMaintenance (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.listener.IStrongholdListener.onStrongholdOnReadyStateChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.listener.IStrongholdListener.onUpdateHeader (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.listener.IStrongholdListener.onUpdateReserve (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.listener.IStrongholdListener.onUpdateState (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener — DECLARES_METHOD → gui.prb_control.entities.listener.IStrongholdListener.onUpdateTimer (Runtime class dictionary)
- gui.prb_control.entities.listener.IStrongholdListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitCurfewChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitErrorReceived (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitExtraChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitMembersListChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitPlayerBecomeCreator (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitPlayerEnterOrLeaveArena (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitPlayerNoLongerCreator (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitPlayerOnlineStatusChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitPlayerRolesChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitPlayersListChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitRejoin (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitSearchFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitSettingChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitSizeChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — DECLARES_METHOD → gui.prb_control.entities.listener.IUnitListener.onUnitVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.listener.IUnitListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitIntroListener (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:22Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 69 relationships.
