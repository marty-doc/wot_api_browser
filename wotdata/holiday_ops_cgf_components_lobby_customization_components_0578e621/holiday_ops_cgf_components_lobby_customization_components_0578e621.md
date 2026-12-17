# holiday_ops.cgf_components.lobby_customization_components runtime API

- Module: holiday_ops.cgf_components.lobby_customization_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:51:33Z
- Symbols: 130
- Resources: 0

## Runtime symbols

### holiday_ops.cgf_components.lobby_customization_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "AnimatorComponent", 
    "AppearanceDelayComponent", 
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "ComponentProperty", 
    "GraphicsPreference", 
    "GraphicsPreferenceComponent", 
    "HangEffectsOwner", 
    "IHolidayOpsController", 
    "INVALID_TOY_ID", 
    "IS_EDITOR", 
    "LobbyCustomizableObjectsSystem", 
    "Math", 
    "NewYearTagComponent", 
    "NySlotComponent", 
    "NyToyInfoComponent", 
    "NyToyInfoHandlerComponent", 
    "_CacheItem", 
    "_logger", 
    "absolute_import", 
    "collectibles", 
    "dependency", 
    "holiday_ops", 
    "logging", 
    "registerComponent", 
    "typing"
  ]
}

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "addEventReaction", 
    "getDuration", 
    "getDurationByName", 
    "getStateNodeName", 
    "isPlaying", 
    "isPlayingByName", 
    "removeEventReaction", 
    "reset", 
    "setBoolParam", 
    "setFloatParam", 
    "setIntParam", 
    "setTrigger", 
    "start", 
    "startLayer", 
    "startLayerByIndex", 
    "startLayerByName", 
    "startTime", 
    "stop", 
    "stopLayer", 
    "stopLayerByIndex", 
    "stopLayerByName"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.addEventReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addEventReaction(self: GenericComponents.AnimatorComponent, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addEventReaction(self: GenericComponents.AnimatorComponent, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.getDuration

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDuration(self: GenericComponents.AnimatorComponent, index: int = 0) -> float


Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getDuration(self: GenericComponents.AnimatorComponent, index: int = 0) -> float\n", 
    "kind": "native_callable"
  }
}

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.getDurationByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDurationByName(self: GenericComponents.AnimatorComponent, arg0: unicode) -> float


Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getDurationByName(self: GenericComponents.AnimatorComponent, arg0: unicode) -> float\n", 
    "kind": "native_callable"
  }
}

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.getStateNodeName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getStateNodeName(self: GenericComponents.AnimatorComponent, arg0: int) -> unicode


Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getStateNodeName(self: GenericComponents.AnimatorComponent, arg0: int) -> unicode\n", 
    "kind": "native_callable"
  }
}

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.isPlaying

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isPlaying(self: GenericComponents.AnimatorComponent) -> bool


Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isPlaying(self: GenericComponents.AnimatorComponent) -> bool\n", 
    "kind": "native_callable"
  }
}

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.isPlayingByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isPlayingByName(self: GenericComponents.AnimatorComponent, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isPlayingByName(self: GenericComponents.AnimatorComponent, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.removeEventReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeEventReaction(self: GenericComponents.AnimatorComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeEventReaction(self: GenericComponents.AnimatorComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reset(self: GenericComponents.AnimatorComponent, time: float = 0.0) -> None


Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reset(self: GenericComponents.AnimatorComponent, time: float = 0.0) -> None\n", 
    "kind": "native_callable"
  }
}

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.setBoolParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setBoolParam(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: bool, layer: int = 18446744073709551615L) -> None


Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setBoolParam(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: bool, layer: int = 18446744073709551615L) -> None\n", 
    "kind": "native_callable"
  }
}

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.setFloatParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setFloatParam(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: float, layer: int = 18446744073709551615L) -> None


Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setFloatParam(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: float, layer: int = 18446744073709551615L) -> None\n", 
    "kind": "native_callable"
  }
}

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.setIntParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIntParam(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: int, layer: int = 18446744073709551615L) -> None


Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIntParam(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: int, layer: int = 18446744073709551615L) -> None\n", 
    "kind": "native_callable"
  }
}

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.setTrigger

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTrigger(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: bool = True, layer: int = 18446744073709551615L) -> None


Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTrigger(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: bool = True, layer: int = 18446744073709551615L) -> None\n", 
    "kind": "native_callable"
  }
}

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

start(self: GenericComponents.AnimatorComponent, startTime: float = 0.0) -> None


Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "start(self: GenericComponents.AnimatorComponent, startTime: float = 0.0) -> None\n", 
    "kind": "native_callable"
  }
}

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.startLayer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

startLayer(self: GenericComponents.AnimatorComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "startLayer(self: GenericComponents.AnimatorComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.startLayerByIndex

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

startLayerByIndex(self: GenericComponents.AnimatorComponent, index: int, time: float = 0.0) -> None


Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "startLayerByIndex(self: GenericComponents.AnimatorComponent, index: int, time: float = 0.0) -> None\n", 
    "kind": "native_callable"
  }
}

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.startLayerByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

startLayerByName(self: GenericComponents.AnimatorComponent, name: unicode, time: float = 0.0) -> None


Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "startLayerByName(self: GenericComponents.AnimatorComponent, name: unicode, time: float = 0.0) -> None\n", 
    "kind": "native_callable"
  }
}

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.startTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent"
}

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: GenericComponents.AnimatorComponent) -> None


Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stop(self: GenericComponents.AnimatorComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.stopLayer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stopLayer(self: GenericComponents.AnimatorComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stopLayer(self: GenericComponents.AnimatorComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.stopLayerByIndex

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stopLayerByIndex(self: GenericComponents.AnimatorComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stopLayerByIndex(self: GenericComponents.AnimatorComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.stopLayerByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stopLayerByName(self: GenericComponents.AnimatorComponent, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stopLayerByName(self: GenericComponents.AnimatorComponent, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### holiday_ops.cgf_components.lobby_customization_components.AppearanceDelayComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "delay", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.cgf_components.lobby_customization_components.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.ComponentProperty"
}

### holiday_ops.cgf_components.lobby_customization_components.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.ComponentProperty"
}

### holiday_ops.cgf_components.lobby_customization_components.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.ComponentProperty"
}

### holiday_ops.cgf_components.lobby_customization_components.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.ComponentProperty"
}

### holiday_ops.cgf_components.lobby_customization_components.GraphicsPreference

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "DEFERRED", 
    "FORWARD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.cgf_components.lobby_customization_components.GraphicsPreferenceComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "editorTitle", 
    "graphicsPreset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.cgf_components.lobby_customization_components.HangEffectsOwner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "category", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "objectType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "choiceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "initialResourceID", 
      "receivedResourceID", 
      "initialValue", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "toyID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isTriggered"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisited"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "menuName", 
      "tabName", 
      "isReset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "amount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

### holiday_ops.cgf_components.lobby_customization_components.INVALID_TOY_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops.cgf_components.lobby_customization_components.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "DelayActivated", 
    "DelayDeactivated", 
    "GunEffectsActivated", 
    "PreferencesActivated", 
    "Reactions", 
    "SlotActivated", 
    "SlotComponentAccess", 
    "SlotDeactivated", 
    "ToyInfoActivated", 
    "ToyInfoHandlerAccess", 
    "_LobbyCustomizableObjectsSystem__clearToys", 
    "_LobbyCustomizableObjectsSystem__isUnderNoEffectNode", 
    "_LobbyCustomizableObjectsSystem__loadToys", 
    "_LobbyCustomizableObjectsSystem__removeToys", 
    "_hoController", 
    "onAppearanceDelayAdded", 
    "onAppearanceDelayRemoved", 
    "onCustomizableSlotAdded", 
    "onCustomizableSlotRemoved", 
    "onGraphicsPreferenceAdded", 
    "onHangEffectsOwnerAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onToyInfoAdded", 
    "update", 
    "updateSlot", 
    "updateSlotHighlight", 
    "updateSlots"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__clearToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__isUnderNoEffectNode

- Kind: method
- Signature: (self, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__loadToys

- Kind: method
- Signature: (self, slotId, nodeId, toyDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "nodeId", 
      "toyDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__removeToys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "nodeId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onAppearanceDelayAdded

- Kind: method
- Signature: (self, go, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "go", 
      "delay"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onAppearanceDelayRemoved

- Kind: method
- Signature: (self, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onCustomizableSlotAdded

- Kind: method
- Signature: (self, slotComponent, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotComponent", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onCustomizableSlotRemoved

- Kind: method
- Signature: (self, slotComponent, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotComponent", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onGraphicsPreferenceAdded

- Kind: method
- Signature: (self, go, graphicsPreference)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "go", 
      "graphicsPreference"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onHangEffectsOwnerAdded

- Kind: method
- Signature: (self, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onToyInfoAdded

- Kind: method
- Signature: (self, toyInfo, go, toyInfoHandlerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "toyInfo", 
      "go", 
      "toyInfoHandlerAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.updateSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "slotId", 
      "toyId", 
      "slotComponentAccess", 
      "playEffect"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.updateSlotHighlight

- Kind: method
- Signature: (self, slotId, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "isEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.updateSlots

- Kind: method
- Signature: (self, slotsInfoList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotsInfoList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.cgf_components.lobby_customization_components.NewYearTagComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "editorTitle", 
    "tag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.cgf_components.lobby_customization_components.NySlotComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "category", 
    "defaultToy", 
    "editorTitle", 
    "hoverEffect", 
    "id", 
    "toyType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.cgf_components.lobby_customization_components.NyToyInfoComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "editorTitle", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.cgf_components.lobby_customization_components.NyToyInfoHandlerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "editorTitle", 
    "showHighlight", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.cgf_components.lobby_customization_components._CacheItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CacheItem(gameObject, nodes)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "gameObject", 
    "nodes"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### holiday_ops.cgf_components.lobby_customization_components._CacheItem._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components._CacheItem", 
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

### holiday_ops.cgf_components.lobby_customization_components._CacheItem._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CacheItem object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components._CacheItem", 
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

### holiday_ops.cgf_components.lobby_customization_components._CacheItem._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CacheItem object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components._CacheItem", 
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

### holiday_ops.cgf_components.lobby_customization_components._CacheItem.gameObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components._CacheItem"
}

### holiday_ops.cgf_components.lobby_customization_components._CacheItem.nodes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components._CacheItem"
}

### holiday_ops.cgf_components.lobby_customization_components._logger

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

### holiday_ops.cgf_components.lobby_customization_components.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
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

- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.addEventReaction (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.getDuration (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.getDurationByName (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.getStateNodeName (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.isPlaying (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.isPlayingByName (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.removeEventReaction (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.reset (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.setBoolParam (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.setFloatParam (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.setIntParam (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.setTrigger (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.start (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.startLayer (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.startLayerByIndex (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.startLayerByName (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.stop (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.stopLayer (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.stopLayerByIndex (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.stopLayerByName (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent — DECLARES_PROPERTY → holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.startTime (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components.AppearanceDelayComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer.delayCallback (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer.destroy (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer.stopCallback (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components.ComponentProperty — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.ComponentProperty.applyIndex (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.ComponentProperty — DECLARES_PROPERTY → holiday_ops.cgf_components.lobby_customization_components.ComponentProperty.index (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components.ComponentProperty — DECLARES_PROPERTY → holiday_ops.cgf_components.lobby_customization_components.ComponentProperty.metadata (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components.ComponentProperty — DECLARES_PROPERTY → holiday_ops.cgf_components.lobby_customization_components.ComponentProperty.name (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components.ComponentProperty — DECLARES_PROPERTY → holiday_ops.cgf_components.lobby_customization_components.ComponentProperty.ownerName (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components.GraphicsPreferenceComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components.GraphicsPreference — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components.HangEffectsOwner — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__clearToys (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__isUnderNoEffectNode (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__loadToys (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__removeToys (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onAppearanceDelayAdded (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onAppearanceDelayRemoved (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onCustomizableSlotAdded (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onCustomizableSlotRemoved (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onGraphicsPreferenceAdded (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onHangEffectsOwnerAdded (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onMappingLoaded (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onMappingUnloaded (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onToyInfoAdded (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.update (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.updateSlot (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.updateSlotHighlight (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.updateSlots (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem — INHERITS → CGF.System (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components.NewYearTagComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components.NySlotComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components.NyToyInfoComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components.NyToyInfoHandlerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components._CacheItem — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components._CacheItem._asdict (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components._CacheItem — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components._CacheItem._make (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components._CacheItem — DECLARES_METHOD → holiday_ops.cgf_components.lobby_customization_components._CacheItem._replace (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components._CacheItem — DECLARES_PROPERTY → holiday_ops.cgf_components.lobby_customization_components._CacheItem.gameObject (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components._CacheItem — DECLARES_PROPERTY → holiday_ops.cgf_components.lobby_customization_components._CacheItem.nodes (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components._CacheItem — INHERITS → __builtin__.tuple (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.cgf_components.lobby_customization_components — IMPORTS → BigWorld (Runtime module namespace reference)
- holiday_ops.cgf_components.lobby_customization_components — IMPORTS → CGF (Runtime module namespace reference)
- holiday_ops.cgf_components.lobby_customization_components — IMPORTS → Math (Runtime module namespace reference)
- holiday_ops.cgf_components.lobby_customization_components — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.cgf_components.lobby_customization_components — IMPORTS → holiday_ops_common.items.collectibles (Runtime module namespace reference)
- holiday_ops.cgf_components.lobby_customization_components — IMPORTS → holiday_ops_common.items.holiday_ops (Runtime module namespace reference)
- holiday_ops.cgf_components.lobby_customization_components — IMPORTS → logging (Runtime module namespace reference)
- holiday_ops.cgf_components.lobby_customization_components — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:51:33Z | runtime_introspection | Read-only REPL inventory: 130 symbols and 134 relationships.
