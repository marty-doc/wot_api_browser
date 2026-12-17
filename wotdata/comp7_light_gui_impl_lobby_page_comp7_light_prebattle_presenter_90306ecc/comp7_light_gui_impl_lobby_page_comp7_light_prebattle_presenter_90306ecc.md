# comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter runtime API

- Module: comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:14Z
- Symbols: 60
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Comp7LightPrebattlePresenter", 
    "IComp7LightController", 
    "IItemsCache", 
    "PrebattlePresenter", 
    "absolute_import", 
    "dependency"
  ]
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.Comp7LightPrebattlePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_Comp7LightPrebattlePresenter__comp7LightController", 
    "_Comp7LightPrebattlePresenter__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_update"
  ], 
  "bases": [
    "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
  ]
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.Comp7LightPrebattlePresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.Comp7LightPrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/page/comp7_light_prebattle_presenter.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.Comp7LightPrebattlePresenter._update

- Kind: method
- Signature: (self, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.Comp7LightPrebattlePresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/page/comp7_light_prebattle_presenter.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache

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

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache", 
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

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache", 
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

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache", 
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

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache", 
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

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_PrebattlePresenter__connectionMgr", 
    "_PrebattlePresenter__getBattleStatus", 
    "_PrebattlePresenter__lobbyContext", 
    "_PrebattlePresenter__onControlsDisable", 
    "_PrebattlePresenter__onControlsEnable", 
    "_PrebattlePresenter__onSetPrebattleCoolDown", 
    "_PrebattlePresenter__onUpdatePrbControls", 
    "_PrebattlePresenter__platoonCtrl", 
    "_PrebattlePresenter__processMMActiveTestConfirm", 
    "_PrebattlePresenter__setBattleButtonAlwaysOn", 
    "_PrebattlePresenter__setStates", 
    "_PrebattlePresenter__setVehicleInfo", 
    "_PrebattlePresenter__startBattleHandler", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onAction", 
    "_onArenaCreated", 
    "_onLoading", 
    "_onPlatoonMembersUpdate", 
    "_onPrebattleUpdate", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__getBattleStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onControlsDisable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onControlsEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onSetPrebattleCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onUpdatePrbControls

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__processMMActiveTestConfirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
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

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__setBattleButtonAlwaysOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__setStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__setVehicleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__startBattleHandler

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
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

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._onAction

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._onArenaCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._onPlatoonMembersUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._onPrebattleUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onArenaJoinFailure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onDequeued

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onEnqueueError

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onEnqueued

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onKickedFromArena

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onKickedFromQueue

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/prebattle_presenter.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.Comp7LightPrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.Comp7LightPrebattlePresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.Comp7LightPrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.Comp7LightPrebattlePresenter._update (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.Comp7LightPrebattlePresenter — INHERITS → gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.fini (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.update (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.items (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__getBattleStatus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onControlsDisable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onControlsEnable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onSetPrebattleCoolDown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onUpdatePrbControls (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__processMMActiveTestConfirm (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__setBattleButtonAlwaysOn (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__setStates (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__setVehicleInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__startBattleHandler (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._getListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._onAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._onArenaCreated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._onPlatoonMembersUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._onPrebattleUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onArenaJoinFailure (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onDequeued (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onEnqueueError (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onEnqueued (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onKickedFromArena (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onKickedFromQueue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onPrbEntitySwitched (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:14Z | runtime_introspection | Read-only REPL inventory: 60 symbols and 63 relationships.
