# gui.game_loading.state_machine.states.base runtime API

- Module: gui.game_loading.state_machine.states.base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:46:16Z
- Symbols: 83
- Resources: 0

## Runtime symbols

### gui.game_loading.state_machine.states.base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BaseGroupTickingStates", 
    "BaseState", 
    "BaseTickingState", 
    "BaseViewResourcesTickingState", 
    "CallbackDelayer", 
    "State", 
    "StateEvent", 
    "StateFlags", 
    "TickingMode", 
    "_StateWaiting", 
    "_logger", 
    "loggers", 
    "time", 
    "typing", 
    "wg_async"
  ]
}

### gui.game_loading.state_machine.states.base.BaseGroupTickingStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "manualTick"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseState"
  ]
}

### gui.game_loading.state_machine.states.base.BaseGroupTickingStates.manualTick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseGroupTickingStates"
}

### gui.game_loading.state_machine.states.base.BaseState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_onEntered", 
    "_onExited", 
    "_releaseWaiting", 
    "_resetWaiting", 
    "_waiting", 
    "clear", 
    "initWaiting", 
    "wait"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gui.game_loading.state_machine.states.base.BaseState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseState"
}

### gui.game_loading.state_machine.states.base.BaseState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseState"
}

### gui.game_loading.state_machine.states.base.BaseState._releaseWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseState"
}

### gui.game_loading.state_machine.states.base.BaseState._resetWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseState"
}

### gui.game_loading.state_machine.states.base.BaseState.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseState"
}

### gui.game_loading.state_machine.states.base.BaseState.initWaiting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseState"
}

### gui.game_loading.state_machine.states.base.BaseState.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseState"
}

### gui.game_loading.state_machine.states.base.BaseTickingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_isSelfTicking", 
    "_nextTickTime", 
    "_onCompleteEvent", 
    "_onEntered", 
    "_onExited", 
    "_runSelfTick", 
    "_runTick", 
    "_start", 
    "_startTicker", 
    "_stepNumber", 
    "_stop", 
    "_stopTicker", 
    "_stopped", 
    "_task", 
    "_ticker", 
    "_tickingMode", 
    "clear", 
    "manualTick", 
    "timeLeft"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseState"
  ]
}

### gui.game_loading.state_machine.states.base.BaseTickingState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseTickingState"
}

### gui.game_loading.state_machine.states.base.BaseTickingState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseTickingState"
}

### gui.game_loading.state_machine.states.base.BaseTickingState._runSelfTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseTickingState"
}

### gui.game_loading.state_machine.states.base.BaseTickingState._runTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseTickingState"
}

### gui.game_loading.state_machine.states.base.BaseTickingState._start

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseTickingState"
}

### gui.game_loading.state_machine.states.base.BaseTickingState._startTicker

- Kind: method
- Signature: (self, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseTickingState"
}

### gui.game_loading.state_machine.states.base.BaseTickingState._stop

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseTickingState"
}

### gui.game_loading.state_machine.states.base.BaseTickingState._stopTicker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseTickingState"
}

### gui.game_loading.state_machine.states.base.BaseTickingState._task

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseTickingState"
}

### gui.game_loading.state_machine.states.base.BaseTickingState.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseTickingState"
}

### gui.game_loading.state_machine.states.base.BaseTickingState.manualTick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseTickingState"
}

### gui.game_loading.state_machine.states.base.BaseTickingState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.base.BaseTickingState"
}

### gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_beforeView", 
    "_minDurationEventTime", 
    "_onMinDurationTimeReached", 
    "_overriddenViewTime", 
    "_resources", 
    "_selectResource", 
    "_stop", 
    "_task", 
    "_view"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseTickingState"
  ]
}

### gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState._beforeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState"
}

### gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState._onMinDurationTimeReached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState"
}

### gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState._selectResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState"
}

### gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState"
}

### gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState._task

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState"
}

### gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState._view

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState"
}

### gui.game_loading.state_machine.states.base.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### gui.game_loading.state_machine.states.base.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.CallbackDelayer"
}

### gui.game_loading.state_machine.states.base.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.CallbackDelayer"
}

### gui.game_loading.state_machine.states.base.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.CallbackDelayer"
}

### gui.game_loading.state_machine.states.base.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.CallbackDelayer"
}

### gui.game_loading.state_machine.states.base.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.CallbackDelayer"
}

### gui.game_loading.state_machine.states.base.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.CallbackDelayer"
}

### gui.game_loading.state_machine.states.base.State

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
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

### gui.game_loading.state_machine.states.base.State._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.addChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.addChildState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.addTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.configure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.enter

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.exit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.getChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.getEnteredChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.getHistoryStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.getInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.getRecursiveChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.getTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.isAtomic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.isEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.isFinal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.isHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.isInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.isMachine

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.isParallel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.isSingular

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.removeChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.removeChildState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.State.removeTransition

- Kind: method
- Signature: (self, transition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.State"
}

### gui.game_loading.state_machine.states.base.StateEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_StateEvent__arguments", 
    "getArgument"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.state_machine.states.base.StateEvent.getArgument

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base.StateEvent"
}

### gui.game_loading.state_machine.states.base.StateFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### gui.game_loading.state_machine.states.base.TickingMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BOTH", 
    "MANUAL", 
    "SELF_TICKING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.game_loading.state_machine.states.base._StateWaiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_destroyOnStateClear", 
    "_event", 
    "_releaseOnStateExit", 
    "_resetOnStateEnter", 
    "_states", 
    "getEvent", 
    "getStateName", 
    "onStateClear", 
    "onStateEnter", 
    "onStateExit", 
    "release", 
    "reset", 
    "wait"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.state_machine.states.base._StateWaiting.getEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base._StateWaiting"
}

### gui.game_loading.state_machine.states.base._StateWaiting.getStateName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base._StateWaiting"
}

### gui.game_loading.state_machine.states.base._StateWaiting.onStateClear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base._StateWaiting"
}

### gui.game_loading.state_machine.states.base._StateWaiting.onStateEnter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base._StateWaiting"
}

### gui.game_loading.state_machine.states.base._StateWaiting.onStateExit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base._StateWaiting"
}

### gui.game_loading.state_machine.states.base._StateWaiting.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base._StateWaiting"
}

### gui.game_loading.state_machine.states.base._StateWaiting.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base._StateWaiting"
}

### gui.game_loading.state_machine.states.base._StateWaiting.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.base._StateWaiting"
}

### gui.game_loading.state_machine.states.base._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_loading.state_machine.states.base.BaseGroupTickingStates — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseGroupTickingStates.manualTick (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseGroupTickingStates — INHERITS → gui.game_loading.state_machine.states.base.BaseState (Runtime class __bases__)
- gui.game_loading.state_machine.states.base.BaseState — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseState — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseState._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseState — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseState._releaseWaiting (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseState — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseState._resetWaiting (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseState — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseState.clear (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseState — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseState.initWaiting (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseState — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseState.wait (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.game_loading.state_machine.states.base.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseTickingState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseTickingState._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseTickingState._runSelfTick (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseTickingState._runTick (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseTickingState._start (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseTickingState._startTicker (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseTickingState._stop (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseTickingState._stopTicker (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseTickingState._task (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseTickingState.clear (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseTickingState.manualTick (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseTickingState — DECLARES_PROPERTY → gui.game_loading.state_machine.states.base.BaseTickingState.timeLeft (Runtime property descriptor)
- gui.game_loading.state_machine.states.base.BaseTickingState — INHERITS → gui.game_loading.state_machine.states.base.BaseState (Runtime class __bases__)
- gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState._beforeView (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState._onMinDurationTimeReached (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState._selectResource (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState._stop (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState._task (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState._view (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState — INHERITS → gui.game_loading.state_machine.states.base.BaseTickingState (Runtime class __bases__)
- gui.game_loading.state_machine.states.base.CallbackDelayer — DECLARES_METHOD → gui.game_loading.state_machine.states.base.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.CallbackDelayer — DECLARES_METHOD → gui.game_loading.state_machine.states.base.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.CallbackDelayer — DECLARES_METHOD → gui.game_loading.state_machine.states.base.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.CallbackDelayer — DECLARES_METHOD → gui.game_loading.state_machine.states.base.CallbackDelayer.destroy (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.CallbackDelayer — DECLARES_METHOD → gui.game_loading.state_machine.states.base.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.CallbackDelayer — DECLARES_METHOD → gui.game_loading.state_machine.states.base.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.game_loading.state_machine.states.base.StateEvent — DECLARES_METHOD → gui.game_loading.state_machine.states.base.StateEvent.getArgument (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.StateEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.base.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.addChild (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.addChildState (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.addTransition (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.clear (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.configure (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.enter (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.exit (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.getChildrenStates (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.getEnteredChildrenStates (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.getFlags (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.getHistoryStates (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.getInitial (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.getMachine (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.getRecursiveChildrenStates (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.getStateID (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.getTransitions (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.isAtomic (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.isCompound (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.isEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.isFinal (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.isHistory (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.isInitial (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.isMachine (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.isParallel (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.isSingular (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.removeChild (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.removeChildState (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — DECLARES_METHOD → gui.game_loading.state_machine.states.base.State.removeTransition (Runtime class dictionary)
- gui.game_loading.state_machine.states.base.State — INHERITS → frameworks_common.state_machine.node.Node (Runtime class __bases__)
- gui.game_loading.state_machine.states.base.TickingMode — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.game_loading.state_machine.states.base._StateWaiting — DECLARES_METHOD → gui.game_loading.state_machine.states.base._StateWaiting.getEvent (Runtime class dictionary)
- gui.game_loading.state_machine.states.base._StateWaiting — DECLARES_METHOD → gui.game_loading.state_machine.states.base._StateWaiting.getStateName (Runtime class dictionary)
- gui.game_loading.state_machine.states.base._StateWaiting — DECLARES_METHOD → gui.game_loading.state_machine.states.base._StateWaiting.onStateClear (Runtime class dictionary)
- gui.game_loading.state_machine.states.base._StateWaiting — DECLARES_METHOD → gui.game_loading.state_machine.states.base._StateWaiting.onStateEnter (Runtime class dictionary)
- gui.game_loading.state_machine.states.base._StateWaiting — DECLARES_METHOD → gui.game_loading.state_machine.states.base._StateWaiting.onStateExit (Runtime class dictionary)
- gui.game_loading.state_machine.states.base._StateWaiting — DECLARES_METHOD → gui.game_loading.state_machine.states.base._StateWaiting.release (Runtime class dictionary)
- gui.game_loading.state_machine.states.base._StateWaiting — DECLARES_METHOD → gui.game_loading.state_machine.states.base._StateWaiting.reset (Runtime class dictionary)
- gui.game_loading.state_machine.states.base._StateWaiting — DECLARES_METHOD → gui.game_loading.state_machine.states.base._StateWaiting.wait (Runtime class dictionary)
- gui.game_loading.state_machine.states.base._StateWaiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.base — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.state_machine.states.base — IMPORTS → gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.state_machine.states.base — IMPORTS → time (Runtime module namespace reference)
- gui.game_loading.state_machine.states.base — IMPORTS → typing (Runtime module namespace reference)
- gui.game_loading.state_machine.states.base — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:46:16Z | runtime_introspection | Read-only REPL inventory: 83 symbols and 86 relationships.
