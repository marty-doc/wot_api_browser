# last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview runtime API

- Module: last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:02:22Z
- Symbols: 71
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "CameraMovementStates", 
    "CameraRelatedEvents", 
    "HANGAR_SOUND_SETTINGS", 
    "HeroTank", 
    "IGlobalListener", 
    "LAST_STAND_HANGAR_ALIASES", 
    "LSVehiclePreview", 
    "LS_PREVIEW_ENTER", 
    "LS_PREVIEW_EXIT", 
    "R", 
    "VehiclePreview", 
    "absolute_import", 
    "backport", 
    "playSound", 
    "showHangar", 
    "showHeroTankPreview", 
    "showVehPostProgressionView"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.CameraMovementStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FROM_OBJECT", 
    "MOVING_TO_OBJECT", 
    "ON_OBJECT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.CameraRelatedEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HANGAR_SOUND_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_HeroTank__c11nService", 
    "_HeroTank__getVehicleDescriptorByIntCD", 
    "_HeroTank__isInPreview", 
    "_HeroTank__limitedUIController", 
    "_HeroTank__updateHeroTankVisibility", 
    "_createAppearance", 
    "_hangarSpace", 
    "_heroTankCtrl", 
    "_onVehicleDestroy", 
    "_onVehicleLoaded", 
    "_updateHeroTank", 
    "_updateInteractive", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "recreateVehicle", 
    "removeModelFromScene"
  ], 
  "bases": [
    "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._HeroTank__getVehicleDescriptorByIntCD

- Kind: method
- Signature: (vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HeroTank.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._HeroTank__isInPreview

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HeroTank.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._HeroTank__updateHeroTankVisibility

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/HeroTank.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._createAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HeroTank.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._onVehicleDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HeroTank.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._onVehicleLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HeroTank.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._updateHeroTank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HeroTank.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._updateInteractive

- Kind: method
- Signature: (self, interactive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "interactive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HeroTank.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HeroTank.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HeroTank.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HeroTank.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.recreateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "typeDescriptor", 
      "state", 
      "callback", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "undamaged", 
      "", 
      ""
    ], 
    "filename": "scripts/client/HeroTank.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.removeModelFromScene

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HeroTank.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener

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

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener", 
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

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener", 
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

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener", 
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

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener", 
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

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LAST_STAND_HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "LS_BROWSER", 
    "LS_ENTRY_POINT", 
    "LS_HANGAR", 
    "LS_HERO_PREVIEW", 
    "LS_MODULE_INFO", 
    "LS_REWARD_PATH", 
    "LS_VEHICLE_PREVIEW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_dispose", 
    "_populate", 
    "_processBackClick", 
    "closeView", 
    "handleSelectedEntityUpdated", 
    "onGoToPostProgressionClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview._processBackClick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview.handleSelectedEntityUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview.onGoToPostProgressionClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LS_PREVIEW_ENTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LS_PREVIEW_EXIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_VehiclePreview__comparisonBasket", 
    "_VehiclePreview__fullUpdate", 
    "_VehiclePreview__getInfoPanelListDescription", 
    "_VehiclePreview__guiLoader", 
    "_VehiclePreview__handleWindowClose", 
    "_VehiclePreview__heroTanksControl", 
    "_VehiclePreview__onCompareBasketChanged", 
    "_VehiclePreview__onHangarCreateOrRefresh", 
    "_VehiclePreview__onOfferChanged", 
    "_VehiclePreview__onVehicleChanged", 
    "_VehiclePreview__onVehicleLoading", 
    "_VehiclePreview__onViewLoaded", 
    "_VehiclePreview__prepareItems", 
    "_VehiclePreview__settingsCore", 
    "_VehiclePreview__updateCrewTabLabel", 
    "_VehiclePreview__updateHeaderData", 
    "_VehiclePreview__updateModuleBullet", 
    "_VehiclePreview__updateTabsData", 
    "_createSelectableLogic", 
    "_dispose", 
    "_fade3DEntityAndHideTT", 
    "_getData", 
    "_getPrbEntityType", 
    "_hangarSpace", 
    "_highlight3DEntityAndShowTT", 
    "_itemsCache", 
    "_onInventoryChanged", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "_processBackClick", 
    "_resetPostProgressionBullet", 
    "closeView", 
    "handleSelectedEntityUpdated", 
    "onBackClick", 
    "onCompareClick", 
    "onGoToPostProgressionClick", 
    "onOpenInfoTab", 
    "setBottomPanel", 
    "setTopPanel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView", 
    "gui.Scaleform.daapi.view.meta.VehiclePreviewMeta.VehiclePreviewMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__fullUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__getInfoPanelListDescription

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__handleWindowClose

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onCompareBasketChanged

- Kind: method
- Signature: (self, changedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "changedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onHangarCreateOrRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onOfferChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onVehicleChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onVehicleLoading

- Kind: method
- Signature: (self, ctxEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctxEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onViewLoaded

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__prepareItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__updateCrewTabLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__updateHeaderData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__updateModuleBullet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__updateTabsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._createSelectableLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._fade3DEntityAndHideTT

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._highlight3DEntityAndShowTT

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._onInventoryChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._processBackClick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._resetPostProgressionBullet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 642, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.handleSelectedEntityUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.onBackClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.onCompareClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.onGoToPostProgressionClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.onOpenInfoTab

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.setBottomPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.setTopPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.playSound

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/__init__.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.showHangar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/shared/event_dispatcher.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.showHeroTankPreview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "vehTypeCompDescr", 
      "previewAlias", 
      "previousBackAlias", 
      "previewBackCb", 
      "hangarVehicleCD", 
      "backOutfit", 
      "backBtnLabel", 
      "isHiddenMenu", 
      "isKingReward"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "hangar", 
      "", 
      "", 
      "", 
      "", 
      "", 
      "True", 
      "False"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/shared/event_dispatcher.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.showVehPostProgressionView

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.CameraMovementStates — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.CameraRelatedEvents — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._HeroTank__getVehicleDescriptorByIntCD (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._HeroTank__isInPreview (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._HeroTank__updateHeroTankVisibility (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._createAppearance (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._onVehicleDestroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._onVehicleLoaded (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._updateHeroTank (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank._updateInteractive (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.onEnterWorld (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.onLeaveWorld (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.onMouseClick (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.recreateVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank.removeModelFromScene (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.HeroTank — INHERITS → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LAST_STAND_HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview._processBackClick (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview.closeView (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview.handleSelectedEntityUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview.onGoToPostProgressionClick (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.LSVehiclePreview — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__fullUpdate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__getInfoPanelListDescription (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__handleWindowClose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onCompareBasketChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onHangarCreateOrRefresh (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onOfferChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onVehicleChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onVehicleLoading (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__onViewLoaded (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__prepareItems (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__updateCrewTabLabel (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__updateHeaderData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__updateModuleBullet (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._VehiclePreview__updateTabsData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._createSelectableLogic (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._fade3DEntityAndHideTT (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._getData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._getPrbEntityType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._highlight3DEntityAndShowTT (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._onInventoryChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._onRegisterFlashComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._processBackClick (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview._resetPostProgressionBullet (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.closeView (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.handleSelectedEntityUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.onBackClick (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.onCompareClick (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.onGoToPostProgressionClick (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.onOpenInfoTab (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.setBottomPanel (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview.setTopPanel (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — INHERITS → gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview — INHERITS → gui.Scaleform.daapi.view.meta.VehiclePreviewMeta.VehiclePreviewMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:02:22Z | runtime_introspection | Read-only REPL inventory: 71 symbols and 72 relationships.
