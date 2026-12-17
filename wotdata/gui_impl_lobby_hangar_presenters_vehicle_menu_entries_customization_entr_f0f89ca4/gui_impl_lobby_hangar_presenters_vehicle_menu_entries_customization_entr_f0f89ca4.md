# gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter runtime API

- Module: gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:30Z
- Symbols: 180
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BaseMenuEntrySubPresenter", 
    "CustomizationEntrySubPresenter", 
    "EVENT_BUS_SCOPE", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IItemsCache", 
    "ILobbyContext", 
    "IPlatoonController", 
    "IPrbListener", 
    "ItemTags", 
    "REQ_CRITERIA", 
    "VehicleMenuModel", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_currentVehicle", 
    "isVehicleUnavailable", 
    "server_settings"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BaseMenuEntrySubPresenter__hangarSpace", 
    "_cameraController", 
    "_getMenuEntryState", 
    "_getState", 
    "onNavigate", 
    "packEntry"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/base_menu_entry_sub_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter._getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/base_menu_entry_sub_presenter.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/base_menu_entry_sub_presenter.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/base_menu_entry_sub_presenter.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_CustomizationEntrySubPresenter__customizationService", 
    "_CustomizationEntrySubPresenter__itemsCache", 
    "_CustomizationEntrySubPresenter__lobbyContext", 
    "_CustomizationEntrySubPresenter__onCameraEnabledChange", 
    "_CustomizationEntrySubPresenter__onPlatoonMembersUpdate", 
    "_CustomizationEntrySubPresenter__onPrbEntitySwitched", 
    "_CustomizationEntrySubPresenter__onServerSettingChanged", 
    "_CustomizationEntrySubPresenter__platoonCtrl", 
    "_getEvents", 
    "_getListeners", 
    "_getState", 
    "onNavigate"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._CustomizationEntrySubPresenter__onCameraEnabledChange

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/customization_entry_sub_presenter.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._CustomizationEntrySubPresenter__onPlatoonMembersUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/customization_entry_sub_presenter.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._CustomizationEntrySubPresenter__onPrbEntitySwitched

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/customization_entry_sub_presenter.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._CustomizationEntrySubPresenter__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/customization_entry_sub_presenter.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/customization_entry_sub_presenter.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/customization_entry_sub_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter.onNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/customization_entry_sub_presenter.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "season", 
      "modeId", 
      "tabId", 
      "source", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "areaId", 
      "slotId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "outfit", 
      "style", 
      "vehCD", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback", 
      "season", 
      "modeId", 
      "tabId", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startAutoSearchOnUnitJoin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hideOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toggleUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isExit", 
      "ignoreConfirmation", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slots"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "mapID", 
      "entity", 
      "currentVehicle", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "platoonTank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xPopoverOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skipAmmocheck", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener.startPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener.stopPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ItemTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ADD_NATIONAL_EMBLEM", 
    "BATTLE_EFFECT", 
    "DIM", 
    "DISABLE_VERTICAL_MIRROR", 
    "FULL_RGB", 
    "HIDDEN_IN_UI", 
    "HIDE_IF_INCOMPATIBLE", 
    "IGR", 
    "IS_3D", 
    "LOCKED_ON_VEHICLE", 
    "NATIONAL_EMBLEM", 
    "ONLY_VERTICAL_MIRROR", 
    "PREMIUM_IGR", 
    "PROGRESSION_REQUIRED", 
    "PROGRESSION_REWIND_ENABLED", 
    "QUESTS_PROGRESSION", 
    "RARE", 
    "SHOW_DISABLED", 
    "STYLE_ONLY", 
    "STYLE_PROGRESSION", 
    "STYLE_SERIAL_NUMBER", 
    "VEHICLE_BOUND"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BATTLE_NEEDED", 
    "CREW_MEMBERS_RETIRED", 
    "CRITICAL", 
    "DISABLED", 
    "ENABLED", 
    "PRO_BOOST_TOOLTIP_ACTIVE", 
    "PRO_BOOST_TOOLTIP_INCOMPATIBLE_MODE", 
    "PRO_BOOST_TOOLTIP_INCOMPATIBLE_VEHICLE", 
    "PRO_BOOST_TOOLTIP_LOCKED", 
    "PRO_BOOST_TOOLTIP_LOCKED_ACTIVE", 
    "UNAVAILABLE", 
    "WARNING", 
    "_initialize", 
    "getMenuEntries", 
    "getMenuEntriesType", 
    "onNavigate", 
    "setMenuEntries"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel.getMenuEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel.setMenuEntries

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/vehicle_menu_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.isVehicleUnavailable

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
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/__init__.py", 
    "first_line": 6, 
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

- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.BaseMenuEntrySubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._CustomizationEntrySubPresenter__onCameraEnabledChange (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._CustomizationEntrySubPresenter__onPlatoonMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._CustomizationEntrySubPresenter__onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._CustomizationEntrySubPresenter__onServerSettingChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter — INHERITS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.CustomizationEntrySubPresenter — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener.prbEntity (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.IPrbListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.ItemTags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel.getMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel.setMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter.VehicleMenuModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter — IMPORTS → helpers.server_settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:30Z | runtime_introspection | Read-only REPL inventory: 180 symbols and 182 relationships.
