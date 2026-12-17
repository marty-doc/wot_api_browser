# comp7.gui.impl.lobby.meta_view.pages.shop_page runtime API

- Module: comp7.gui.impl.lobby.meta_view.pages.shop_page
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:30Z
- Symbols: 386
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.meta_view.pages.shop_page

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 69, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "CACHE_SYNC_REASON", 
    "CachedBlur", 
    "CameraRelatedEvents", 
    "Comp7Cameras", 
    "CustomizationModes", 
    "CustomizationTabs", 
    "FifthRankTooltip", 
    "GUI_ITEM_TYPE", 
    "GeneralRankTooltip", 
    "IAppLoader", 
    "IComp7Controller", 
    "IComp7ShopController", 
    "ICustomizationService", 
    "IGuiItemsFactory", 
    "IHangarSpace", 
    "IItemsCache", 
    "IVehicleComparisonBasket", 
    "MetaRootViews", 
    "OptionalBlocks", 
    "PageSubModelPresenter", 
    "ProductState", 
    "ProductTypes", 
    "R", 
    "Rank", 
    "RankDiscountModel", 
    "RotatableViewHelper", 
    "STORAGE_CONSTANTS", 
    "ShopControllerStatus", 
    "ShopModel", 
    "ShopPage", 
    "ShopState", 
    "SixthRankTooltip", 
    "TOOLTIPS_CONSTANTS", 
    "TooltipData", 
    "VEH_COMPARE", 
    "VehicleRolesTooltipView", 
    "Waiting", 
    "_PRODUCT_TYPE_ORDER", 
    "_SHOP_BACKGROUND_ALPHA", 
    "_logger", 
    "_onCustomizationLoadedCallback", 
    "absolute_import", 
    "addSeenProduct", 
    "args2params", 
    "comp7_events", 
    "comp7_model_helpers", 
    "comp7_shared", 
    "customizations", 
    "dependency", 
    "fillViewModelsArray", 
    "findFirst", 
    "first", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventBus", 
    "getItemType", 
    "getLobbyStateMachine", 
    "getRankDivisions", 
    "getVehicleCDAndStyle", 
    "logging", 
    "packProduct", 
    "partial", 
    "resolveStateTooltip", 
    "setDivisionData", 
    "setRankData", 
    "showStorage", 
    "typing", 
    "viewitems"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CachedBlur__updateRects", 
    "addRect", 
    "changeRect", 
    "config", 
    "disable", 
    "enable", 
    "enabled", 
    "fini", 
    "removeRect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur._CachedBlur__updateRects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur.addRect

- Kind: method
- Signature: (self, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "blurRect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur.changeRect

- Kind: method
- Signature: (self, rectId, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rectId", 
      "blurRect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur.removeRect

- Kind: method
- Signature: (self, rectId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rectId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.CameraRelatedEvents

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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.Comp7Cameras

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "PRE_FLYBY", 
    "PURCHASE", 
    "SHOP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.CustomizationModes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "BASE", 
    "BASE_STYLES", 
    "CUSTOM", 
    "STYLES", 
    "STYLE_2D", 
    "STYLE_2D_EDITABLE", 
    "STYLE_3D"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.CustomizationTabs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ALL", 
    "ALWAYS_ENABLED", 
    "ATTACHMENTS", 
    "CAMOUFLAGES", 
    "DEFAULT", 
    "EMBLEMS", 
    "INSCRIPTIONS", 
    "ITEM_TYPES", 
    "MODES", 
    "MODIFICATIONS", 
    "PAINTS", 
    "PROJECTION_DECALS", 
    "REGIONS", 
    "SLOT_TYPES", 
    "STAT_TRACKERS", 
    "STYLES", 
    "STYLES_2D", 
    "STYLES_3D", 
    "TABS_WITH_RARITY", 
    "TAB_NAMES", 
    "TAB_TO_MODE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.FifthRankTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_FifthRankTooltip__comp7Controller", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.FifthRankTooltip._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.FifthRankTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/fifth_rank_tooltip.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.FifthRankTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.FifthRankTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.GUI_ITEM_TYPE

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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.GeneralRankTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_GeneralRankTooltip__params", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.GeneralRankTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.GeneralRankTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/general_rank_tooltip.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.GeneralRankTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.GeneralRankTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 73, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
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
    "first_line": 4226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "retryTimes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "buyProduct", 
    "getProducts", 
    "hasNewDiscounts", 
    "hasNewProducts", 
    "isShopEnabled", 
    "onDataUpdated", 
    "onShopStateChanged", 
    "validateCachedProducts"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController.buyProduct

- Kind: method
- Signature: (self, productCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "productCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/skeletons/gui/game_control.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController.getProducts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/skeletons/gui/game_control.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController.hasNewDiscounts

- Kind: method
- Signature: (self, newRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newRank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/skeletons/gui/game_control.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController.hasNewProducts

- Kind: method
- Signature: (self, rank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/skeletons/gui/game_control.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController.isShopEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController.validateCachedProducts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/skeletons/gui/game_control.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService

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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossier", 
      "playerDBID", 
      "rated7x7Seasons"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "descriptor", 
      "proxy", 
      "extraData", 
      "receivedBadges"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "isBoughtForCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createGuiItem

- Kind: method
- Signature: (self, itemTypeIdx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemTypeIdx"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createGuiItemFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createGuiItemsOfSameType

- Kind: method
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeIdx", 
      "compactDecrs", 
      "proxy"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createLootBox

- Kind: method
- Signature: (self, lootBoxID, lootBoxConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "lootBoxID", 
      "lootBoxConfig", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createModuleMechanicItem

- Kind: method
- Signature: (self, mechanic, itemType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "itemType"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "count", 
      "proxy", 
      "isBoughtForCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "inventoryID", 
      "vehicle", 
      "dismissedAt", 
      "proxy", 
      "vehicleSlotIdx", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1", 
      "", 
      "", 
      "", 
      "-1", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createTankmanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "tmanDescr", 
      "tankmanDossierDescr", 
      "extDossier", 
      "playerDBID", 
      "currentVehicleItem"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createVehPostProgression

- Kind: method
- Signature: (self, vehIntCD, state, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "state", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "inventoryID", 
      "typeCompDescr", 
      "proxy", 
      "extData", 
      "invData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "-1", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createVehicleChassis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossier", 
      "vehTypeCompDescr", 
      "playerDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createVehicleEngine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createVehicleFuelTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createVehicleGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createVehicleMechanicItem

- Kind: method
- Signature: (self, mechanic, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createVehicleRadio

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createVehicleTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache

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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.addVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCompactDesr", 
      "initParameters"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.addVehicles

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.applyNewParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "index", 
      "vehicle", 
      "crewLvl", 
      "crewSkills", 
      "selectedShellIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.cloneVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.getVehicleAt

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.getVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.getVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "getter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.isFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.isReadyToAdd

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 996, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.maxVehiclesToCompare

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.removeAllVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.removeVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.revertVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.writeCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.MetaRootViews

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LEADERBOARD", 
    "PROGRESSION", 
    "RANKREWARDS", 
    "SHOP", 
    "WEEKLYQUESTS", 
    "YEARLYREWARDS", 
    "YEARLYSTATISTICS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.OptionalBlocks

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "BUYING_PANEL", 
    "CLOSE_BUTTON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.PageSubModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "pageId"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.PageSubModelPresenter.pageId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.PageSubModelPresenter"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ProductState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "INPROGRESS", 
    "LOCKED", 
    "PURCHASED", 
    "READYTOPURCHASE", 
    "READYTORESTORE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ProductTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BASE", 
    "REWARD", 
    "STYLE3D", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.Rank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "FIFTH", 
    "FIRST", 
    "FOURTH", 
    "SECOND", 
    "SIXTH", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.RankDiscountModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getValue", 
    "getWasUnlocked", 
    "setValue", 
    "setWasUnlocked"
  ], 
  "bases": [
    "comp7.gui.impl.gen.view_models.views.lobby.progression_item_base_model.ProgressionItemBaseModel"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.RankDiscountModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.RankDiscountModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/rank_discount_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.RankDiscountModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.RankDiscountModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/rank_discount_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.RankDiscountModel.getWasUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.RankDiscountModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/rank_discount_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.RankDiscountModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.RankDiscountModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/rank_discount_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.RankDiscountModel.setWasUnlocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.RankDiscountModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/rank_discount_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_RotatableViewHelper__hangarSpace", 
    "_RotatableViewHelper__onMouseOver3dScene", 
    "_RotatableViewHelper__onMoveSpace", 
    "getCameraEvents", 
    "getCameraManager", 
    "resetCamera", 
    "switchCamera"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper._RotatableViewHelper__onMouseOver3dScene

- Kind: method
- Signature: (args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/rotatable_view_helper.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper._RotatableViewHelper__onMoveSpace

- Kind: method
- Signature: (args=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/rotatable_view_helper.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper.getCameraEvents

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/rotatable_view_helper.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper.getCameraManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/rotatable_view_helper.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper.resetCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "duration"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/rotatable_view_helper.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper.switchCamera

- Kind: method
- Signature: (self, cameraName, instantly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cameraName", 
      "instantly"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/rotatable_view_helper.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.STORAGE_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BLUEPRINTS", 
    "BLUEPRINTS_VIEW", 
    "CUSTOMIZATION", 
    "CUSTOMIZATION_VIEW", 
    "FOR_SELL", 
    "FOR_SELL_VIEW", 
    "INVENTORY_TAB_ALL", 
    "INVENTORY_TAB_CONSUMABLE", 
    "INVENTORY_TAB_CREW_BOOKS", 
    "INVENTORY_TAB_EQUIPMENT", 
    "INVENTORY_TAB_MODULES", 
    "INVENTORY_TAB_SHELLS", 
    "IN_HANGAR", 
    "IN_HANGAR_ALL_VEHICLES_TAB", 
    "IN_HANGAR_RENT_VEHICLES_TAB", 
    "IN_HANGAR_RESTORE_VEHICLES_TAB", 
    "IN_HANGAR_VIEW", 
    "OFFERS", 
    "OFFERS_VIEW", 
    "PERSONAL_RESERVES", 
    "PERSONAL_RESERVES_VIEW", 
    "SESSION_TIMEOUT", 
    "STORAGE", 
    "STORAGE_CONSUMABLES_TAB", 
    "STORAGE_CREW_BOOKS_TAB", 
    "STORAGE_DEVICES_TAB", 
    "STORAGE_MODULES_TAB", 
    "STORAGE_REGULAR_ITEMS_TAB", 
    "STORAGE_SHELLS_TAB", 
    "STORAGE_VIEW", 
    "VEHICLES_TAB_ALL", 
    "VEHICLES_TAB_RENT", 
    "VEHICLES_TAB_RESTORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopControllerStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DATA_READY", 
    "ERROR", 
    "IDLE", 
    "PENDING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_initialize", 
    "getCurrentRank", 
    "getIsVehiclesCompareEnabled", 
    "getMaxAchievedRank", 
    "getProducts", 
    "getProductsType", 
    "getRankDiscounts", 
    "getRankDiscountsType", 
    "getSelectedProductId", 
    "getShopState", 
    "getVehicleCompareTooltipId", 
    "onAddToVehicleCompare", 
    "onGoToCustomization", 
    "onGoToHangar", 
    "onGoToPreview", 
    "onMouseOver3dScene", 
    "onMoveSpace", 
    "onProductPurchase", 
    "onProductRestore", 
    "onProductSeen", 
    "onProductSelect", 
    "setCurrentRank", 
    "setIsVehiclesCompareEnabled", 
    "setMaxAchievedRank", 
    "setProducts", 
    "setRankDiscounts", 
    "setSelectedProductId", 
    "setShopState", 
    "setVehicleCompareTooltipId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.getIsVehiclesCompareEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.getMaxAchievedRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.getProducts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.getProductsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.getRankDiscounts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.getRankDiscountsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.getSelectedProductId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.getShopState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.getVehicleCompareTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.setCurrentRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.setIsVehiclesCompareEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.setMaxAchievedRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.setProducts

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.setRankDiscounts

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.setSelectedProductId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.setShopState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.setVehicleCompareTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 65, 
  "attribute_names": [
    "_ShopPage__BLUR_INTENSITY", 
    "_ShopPage__DEFAULT_PRODUCT_SELECTOR_NAME", 
    "_ShopPage__appLoader", 
    "_ShopPage__blur", 
    "_ShopPage__c11nService", 
    "_ShopPage__checkComparisonBasketState", 
    "_ShopPage__comp7Controller", 
    "_ShopPage__comp7ShopController", 
    "_ShopPage__comparisonBasket", 
    "_ShopPage__currentItemCD", 
    "_ShopPage__currentPreviewStyle", 
    "_ShopPage__currentPreviewVehicle", 
    "_ShopPage__disableBackgroundAlpha", 
    "_ShopPage__getFirstNotPurchasedProduct", 
    "_ShopPage__getStartProductCD", 
    "_ShopPage__goToPreview", 
    "_ShopPage__goToStyle", 
    "_ShopPage__goToVehicle", 
    "_ShopPage__guiItemsFactory", 
    "_ShopPage__hangarSpace", 
    "_ShopPage__hangarVehId", 
    "_ShopPage__hideWaiting", 
    "_ShopPage__isRefferalStateLoaded", 
    "_ShopPage__itemsCache", 
    "_ShopPage__onAddToVehicleCompare", 
    "_ShopPage__onDataUpdated", 
    "_ShopPage__onHeroStateChanged", 
    "_ShopPage__onProductSeen", 
    "_ShopPage__onProductSelect", 
    "_ShopPage__onShopStateChanged", 
    "_ShopPage__onSyncCompleted", 
    "_ShopPage__openPurchaseView", 
    "_ShopPage__openRestoreView", 
    "_ShopPage__processData", 
    "_ShopPage__productCdToCode", 
    "_ShopPage__productItems", 
    "_ShopPage__productSelectorMethods", 
    "_ShopPage__productSetterMethods", 
    "_ShopPage__products", 
    "_ShopPage__requestStatus", 
    "_ShopPage__rotationHelper", 
    "_ShopPage__selectEquipment", 
    "_ShopPage__selectInitialItem", 
    "_ShopPage__selectProduct", 
    "_ShopPage__selectStyle", 
    "_ShopPage__selectVehicle", 
    "_ShopPage__showWaiting", 
    "_ShopPage__sortingKey", 
    "_ShopPage__switchCameraToDefault", 
    "_ShopPage__switchComparisonBasketState", 
    "_ShopPage__switchToErrorState", 
    "_ShopPage__switchToSuccessState", 
    "_ShopPage__switchVehicleToDefault", 
    "_ShopPage__updateData", 
    "_ShopPage__updateProductDiscounts", 
    "_ShopPage__updateProductsData", 
    "_getEvents", 
    "createToolTip", 
    "createToolTipContent", 
    "currentItemCD", 
    "finalize", 
    "initialize", 
    "pageId", 
    "ranksConfig", 
    "viewModel"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__checkComparisonBasketState

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__disableBackgroundAlpha

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__getFirstNotPurchasedProduct

- Kind: method
- Signature: (self, products)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "products"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__getStartProductCD

- Kind: method
- Signature: (self, products)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "products"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__goToPreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__goToStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__goToVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__hideWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__isRefferalStateLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__onAddToVehicleCompare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__onDataUpdated

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__onHeroStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__onProductSeen

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__onProductSelect

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__onShopStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__onSyncCompleted

- Kind: method
- Signature: (self, reason, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__openPurchaseView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__openRestoreView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__processData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__selectEquipment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__selectInitialItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__selectProduct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__selectStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__selectVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__showWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__sortingKey

- Kind: method
- Signature: (self, product)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "product"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__switchComparisonBasketState

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__switchToErrorState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__switchToSuccessState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__updateData

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__updateProductDiscounts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__updateProductsData

- Kind: method
- Signature: (self, shopModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shopModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage.currentItemCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage.initialize

- Kind: method
- Signature: (self, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/pages/shop_page.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage.pageId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage.ranksConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ERROR", 
    "INITIAL", 
    "SUCCESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.SixthRankTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.SixthRankTooltip._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.SixthRankTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/sixth_rank_tooltip.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.SixthRankTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.SixthRankTooltip"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData", 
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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.VEH_COMPARE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 188, 
  "attribute_names": [
    "ADDVEHPOPOVER_BTNADD", 
    "ADDVEHPOPOVER_BTNCANCEL", 
    "ADDVEHPOPOVER_HEADER", 
    "ADDVEHPOPOVER_SHOWONLYMYVAHICLES", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPARE", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPAREDISABLED", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPAREDISABLED_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPAREDISABLED_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_INHANGAR", 
    "ADDVEHPOPOVER_TOOLTIPS_INHANGAR_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_INHANGAR_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_LEVEL", 
    "ADDVEHPOPOVER_TOOLTIPS_LEVEL_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_LEVEL_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_NATION", 
    "ADDVEHPOPOVER_TOOLTIPS_NATION_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_NATION_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_SELECTVEHICLE", 
    "ADDVEHPOPOVER_TOOLTIPS_SELECTVEHICLE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_SELECTVEHICLE_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_TITLE", 
    "ADDVEHPOPOVER_TOOLTIPS_TITLE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_TITLE_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_TYPE", 
    "ADDVEHPOPOVER_TOOLTIPS_TYPE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_TYPE_HEADER", 
    "ADDVEHPOPOVER_VEHICLENAME", 
    "CARTPOPOVER_CONFIGURATIONTYPE_BASIC", 
    "CARTPOPOVER_CONFIGURATIONTYPE_CURRENT", 
    "CARTPOPOVER_CONFIGURATIONTYPE_CUSTOM", 
    "CARTPOPOVER_CONFIGURATIONTYPE_ENUM", 
    "CARTPOPOVER_CONFIGURATIONTYPE_PREMIUM", 
    "CARTPOPOVER_FULLBASKETCMPBTN_TOOLTIP", 
    "CARTPOPOVER_FULLBASKETCMPBTN_TOOLTIP_ATTENTION", 
    "CARTPOPOVER_FULLBASKETCMPBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_GOTOCOMPAREBTN_LABEL", 
    "CARTPOPOVER_OPENCMPBTN_TOOLTIP", 
    "CARTPOPOVER_OPENCMPBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_OPENCMPBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVEALLBTN_LABEL", 
    "CARTPOPOVER_REMOVEALLBTN_TOOLTIP", 
    "CARTPOPOVER_REMOVEALLBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVEALLBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVEBTNLOCKED_TOOLTIP", 
    "CARTPOPOVER_REMOVEBTNLOCKED_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVEBTNLOCKED_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVEBTN_TOOLTIP", 
    "CARTPOPOVER_REMOVEBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVEBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVELOCKEDBTN_TOOLTIP", 
    "CARTPOPOVER_REMOVELOCKEDBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVELOCKEDBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_SORTING_NATION", 
    "CARTPOPOVER_SORTING_NATION_BODY", 
    "CARTPOPOVER_SORTING_NATION_HEADER", 
    "CARTPOPOVER_SORTING_VEHLVL", 
    "CARTPOPOVER_SORTING_VEHLVL_BODY", 
    "CARTPOPOVER_SORTING_VEHLVL_HEADER", 
    "CARTPOPOVER_SORTING_VEHNAME", 
    "CARTPOPOVER_SORTING_VEHNAME_TOOLTIP", 
    "CARTPOPOVER_SORTING_VEHNAME_TOOLTIP_BODY", 
    "CARTPOPOVER_SORTING_VEHNAME_TOOLTIP_HEADER", 
    "CARTPOPOVER_SORTING_VEHTYPE", 
    "CARTPOPOVER_SORTING_VEHTYPE_BODY", 
    "CARTPOPOVER_SORTING_VEHTYPE_HEADER", 
    "CARTPOPOVER_TITLE", 
    "COMPAREVEHICLEBTN_TOOLTIPS_DISABLEDONSERVER_ATTENTION", 
    "HEADER_CLOSEBTN_LABEL", 
    "MENU_CLONEFORCOMPARE", 
    "MODULESVIEW_CLOSEBTNLABEL", 
    "MODULESVIEW_CLOSEBTNLABEL_TOOLTIP", 
    "MODULESVIEW_CLOSEBTNLABEL_TOOLTIP_BODY", 
    "MODULESVIEW_CLOSEBTNLABEL_TOOLTIP_HEADER", 
    "MODULESVIEW_COMPAREBTNLABEL", 
    "MODULESVIEW_COMPAREBTNLABEL_TOOLTIP", 
    "MODULESVIEW_COMPAREBTNLABEL_TOOLTIP_BODY", 
    "MODULESVIEW_COMPAREBTNLABEL_TOOLTIP_HEADER", 
    "MODULESVIEW_RESETBTNLABEL", 
    "MODULESVIEW_RESETBTNLABEL_TOOLTIP", 
    "MODULESVIEW_RESETBTNLABEL_TOOLTIP_BODY", 
    "MODULESVIEW_RESETBTNLABEL_TOOLTIP_HEADER", 
    "MODULESVIEW_TITLE", 
    "MODULESVIEW_VEHICLESTATUS_INHANGAR", 
    "MODULESVIEW_VEHICLESTATUS_READYTOBUY", 
    "MODULESVIEW_VEHICLESTATUS_READYTORESEARCH", 
    "SKILLSCONF_EMPTY", 
    "SKILLSCONF_EMPTYTOOLTIP_BODY", 
    "SKILLSCONF_EMPTYTOOLTIP_HEADER", 
    "SKILLSCONF_HEADER", 
    "SKILLSELECT_BONUSSKILLS", 
    "SKILLSELECT_BUTTON_ADDTOCOMPARE", 
    "SKILLSELECT_BUTTON_CANCEL", 
    "SKILLSELECT_BUTTON_RESTORE", 
    "SKILLSELECT_MAJORSKILLS", 
    "SKILLSELECT_TOOLTIPHINT", 
    "SKILLSELECT_TOOLTIP_ADDITIONALROLES", 
    "SKILLSELECT_TOOLTIP_GENERALPRINCIPLE", 
    "SKILLSELECT_TOOLTIP_GENERALPRINCIPLEDESCRIPTION", 
    "SKILLSELECT_TOOLTIP_HEADING", 
    "SKILLSELECT_TOOLTIP_ROLES", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE_BODY", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE_HEADER", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED_BODY", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED_HEADER", 
    "TECHTREE_TOOLTIPS_ADDTOCOMPARE", 
    "TECHTREE_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "TECHTREE_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "VEHCONF_APPLYBTNLABEL", 
    "VEHCONF_BTNCLEANUP", 
    "VEHCONF_CANCELBTNLABEL", 
    "VEHCONF_CANCELBTNLABEL_TOOLTIP", 
    "VEHCONF_CANCELBTNLABEL_TOOLTIP_BODY", 
    "VEHCONF_CANCELBTNLABEL_TOOLTIP_HEADER", 
    "VEHCONF_COMPAREBTNLABEL_TOOLTIP", 
    "VEHCONF_COMPAREBTNLABEL_TOOLTIP_BODY", 
    "VEHCONF_COMPAREBTNLABEL_TOOLTIP_HEADER", 
    "VEHCONF_CONFAVAILABLE", 
    "VEHCONF_DOESNTAFFECT", 
    "VEHCONF_EQUIPMENT", 
    "VEHCONF_HEADER", 
    "VEHCONF_MODIFICATIONS_CHOOSE", 
    "VEHCONF_MODIFICATIONS_TITLE", 
    "VEHCONF_MODULES", 
    "VEHCONF_RESETBTNLABEL", 
    "VEHCONF_RESETBTNLABEL_TOOLTIP", 
    "VEHCONF_RESETBTNLABEL_TOOLTIP_BODY", 
    "VEHCONF_RESETBTNLABEL_TOOLTIP_HEADER", 
    "VEHCONF_TOOLTIPS_BTNCLEANUP", 
    "VEHCONF_TOOLTIPS_BTNCLEANUP_BODY", 
    "VEHCONF_TOOLTIPS_BTNCLEANUP_HEADER", 
    "VEHCONF_TOOLTIPS_CAMOINFO", 
    "VEHCONF_TOOLTIPS_CAMOINFODISABLED_BODY", 
    "VEHCONF_TOOLTIPS_CAMOINFODISABLED_HEADER", 
    "VEHCONF_TOOLTIPS_CAMOTITLE", 
    "VEHCONF_TOOLTIPS_DEFCAMOINFO", 
    "VEHCONF_TOOLTIPS_DEVICENOTAFFECTEDTTC", 
    "VEHCONF_TOOLTIPS_MODIFICATIONS_DESCRIPTION", 
    "VEHCONF_TOOLTIPS_MODIFICATIONS_REMOVE", 
    "VEHCONF_TOOLTIPS_MODIFICATIONS_TITLE", 
    "VEHCONF_TOOLTIPS_REVERTBTN_BODY", 
    "VEHCONF_TOOLTIPS_REVERTBTN_HEADER", 
    "VEHCONF_TOOLTIPS_TOPMODULESLABEL_BODY", 
    "VEHCONF_TOOLTIPS_TOPMODULESLABEL_HEADER", 
    "VEHCONF_TOOLTIPS_TOPMODULESOFF_BODY", 
    "VEHCONF_TOOLTIPS_TOPMODULESOFF_HEADER", 
    "VEHCONF_TOOLTIPS_TOPMODULESON_BODY", 
    "VEHCONF_TOOLTIPS_TOPMODULESON_HEADER", 
    "VEHCONF_TOPMODULESBTNLABEL", 
    "VEHCONF_TOPMODULESLABEL", 
    "VEHICLECOMPAREVIEW_BTNADDVEHICLES", 
    "VEHICLECOMPAREVIEW_CONFIGURATIONTYPE_BASIC", 
    "VEHICLECOMPAREVIEW_CONFIGURATIONTYPE_CURRENT", 
    "VEHICLECOMPAREVIEW_CONFIGURATIONTYPE_CUSTOM", 
    "VEHICLECOMPAREVIEW_CONFIGURE", 
    "VEHICLECOMPAREVIEW_TOHANGAR", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_ADDVEHICLES_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_ADDVEHICLES_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_CONFIGURE_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_CONFIGURE_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEALLVEHICLES_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEALLVEHICLES_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEFROMCOMPARE_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEFROMCOMPARE_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOHANGAR_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOHANGAR_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOPREVIEW_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOPREVIEW_HEADER", 
    "VEHICLECOMPAREVIEW_TOPPANEL_NOVEHICLE", 
    "VEHICLECOMPAREVIEW_TOPPANEL_PREMIUM", 
    "VEHICLECOMPAREVIEW_TOPPANEL_VEHICLESCOUNT", 
    "VEHICLECOMPAREVIEW_TOPREVIEW", 
    "VEHPREVIEW_COMPAREINFO_ADDTOCOMPARE", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE", 
    "VEH

### comp7.gui.impl.lobby.meta_view.pages.shop_page.VEH_COMPARE.cartpopover_configurationtype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.VEH_COMPARE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/VEH_COMPARE.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.VehicleRolesTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_VehicleRolesTooltipView__itemsCache", 
    "_VehicleRolesTooltipView__rankedController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.VehicleRolesTooltipView._onLoading

- Kind: method
- Signature: (self, vehicleCD, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.VehicleRolesTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/vehicle_role_descr_view.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "overlapsUI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "cls", 
      "message", 
      "isSingle", 
      "interruptCallback", 
      "overlapsUI", 
      "isAlwaysOnTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page._SHOP_BACKGROUND_ALPHA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page._logger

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

### comp7.gui.impl.lobby.meta_view.pages.shop_page._onCustomizationLoadedCallback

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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.addSeenProduct

- Kind: function
- Signature: (product)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "product"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/products_helper.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.fillViewModelsArray

- Kind: function
- Signature: (viewModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "viewModels", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.g_currentVehicle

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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.getItemType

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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.getLobbyStateMachine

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
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.getRankDivisions

- Kind: function
- Signature: (rank, ranksConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rank", 
      "ranksConfig"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_view_helper.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.getVehicleCDAndStyle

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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.packProduct

- Kind: function
- Signature: (productData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "productData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/products_helper.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.partial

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

### comp7.gui.impl.lobby.meta_view.pages.shop_page.resolveStateTooltip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "comparisonBasket", 
      "vehicle", 
      "enabledTooltip", 
      "fullTooltip", 
      "invalidTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "#veh_compare:vehPreview/compareVehicleBtn/tooltips/canNotAddToCompare"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/formatters.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.setDivisionData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "itemModel", 
      "divisions", 
      "rating"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_view_helper.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.setRankData

- Kind: function
- Signature: (itemModel, rank, ranksConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "itemModel", 
      "rank", 
      "ranksConfig"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_view_helper.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.showStorage

- Kind: function
- Signature: (defaultSection=for_sell, tabId=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defaultSection", 
      "tabId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "for_sell", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.shop_page.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.impl.lobby.meta_view.pages.shop_page.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur.addRect (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur.changeRect (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur.disable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur.enable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur.removeRect (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur.config (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur.enabled (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.CachedBlur — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.CameraRelatedEvents — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.Comp7Cameras — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.CustomizationModes — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.CustomizationTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.FifthRankTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.FifthRankTooltip._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.FifthRankTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.FifthRankTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.FifthRankTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.GeneralRankTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.GeneralRankTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.GeneralRankTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.GeneralRankTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.GeneralRankTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.attachCursor (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.changeSpace (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.createBattle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.createLobby (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.destroyBattle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.destroyLobby (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.detachCursor (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.getApp (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.getAppStateID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.getDefBattleApp (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.getSpaceID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.getWaitingWorker (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.handleKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.init (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.showLobby (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.switchAccountEntity (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader.syncCursor (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController.buyProduct (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController.getProducts (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController.hasNewDiscounts (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController.hasNewProducts (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController.validateCachedProducts (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController.isShopEnabled (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IComp7ShopController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.buyItems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.closeCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.createCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.destroyCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getAnchorParams (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getCamouflages (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getHightlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getItemByCD (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getItemByID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getItems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getPaints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getSelectionMode (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getStyles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.highlightRegions (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.init (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.isRegionSelected (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.resetHighlighting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.selectRegions (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.sellItem (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.setDOFenabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.setDOFparams (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.showCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.startHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.stopHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.isOver3dScene (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createBadge (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createShell (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createTankman (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IGuiItemsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.destroy (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.getAnchorParams (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.init (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.refreshSpace (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.removeVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.spaceLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.updateVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.inited (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.isModelLoaded (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.isPremium (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.space (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.spaceID (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.spaceInited (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.spacePath (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.videoCameraController (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace.visibilityMask (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache.items (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.IVehicleComparisonBasket — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.MetaRootViews — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.OptionalBlocks — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.PageSubModelPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.PageSubModelPresenter.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.PageSubModelPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ProductState — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ProductTypes — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.RankDiscountModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.RankDiscountModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.RankDiscountModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.RankDiscountModel.getValue (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.RankDiscountModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.RankDiscountModel.getWasUnlocked (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.RankDiscountModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.RankDiscountModel.setValue (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.RankDiscountModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.RankDiscountModel.setWasUnlocked (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.RankDiscountModel — INHERITS → comp7.gui.impl.gen.view_models.views.lobby.progression_item_base_model.ProgressionItemBaseModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.Rank — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper._RotatableViewHelper__onMouseOver3dScene (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper._RotatableViewHelper__onMoveSpace (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper.getCameraEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper.getCameraManager (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper.resetCamera (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper.switchCamera (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.RotatableViewHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.STORAGE_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopControllerStatus — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.getCurrentRank (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.getIsVehiclesCompareEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.getMaxAchievedRank (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.getProducts (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.getProductsType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.getRankDiscounts (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.getRankDiscountsType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.getSelectedProductId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.getShopState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.getVehicleCompareTooltipId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.setCurrentRank (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.setIsVehiclesCompareEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.setMaxAchievedRank (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.setProducts (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.setRankDiscounts (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.setSelectedProductId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.setShopState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel.setVehicleCompareTooltipId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__checkComparisonBasketState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__disableBackgroundAlpha (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__getFirstNotPurchasedProduct (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__getStartProductCD (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__goToPreview (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__goToStyle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__goToVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__hideWaiting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__isRefferalStateLoaded (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__onAddToVehicleCompare (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__onDataUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__onHeroStateChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__onProductSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__onProductSelect (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__onShopStateChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__onSyncCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__openPurchaseView (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__openRestoreView (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__processData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__selectEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__selectInitialItem (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__selectProduct (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__selectStyle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__selectVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__showWaiting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__sortingKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__switchComparisonBasketState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__switchToErrorState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__switchToSuccessState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__updateProductDiscounts (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._ShopPage__updateProductsData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage.currentItemCD (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage.ranksConfig (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopPage — INHERITS → comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.ShopState — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.SixthRankTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.SixthRankTooltip._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.SixthRankTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.SixthRankTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.SixthRankTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData._asdict (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData._make (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData._replace (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData.isSpecial (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData.isWulfTooltip (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData.specialAlias (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData.specialArgs (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData.tooltip (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.VEH_COMPARE — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.VEH_COMPARE.cartpopover_configurationtype (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.VEH_COMPARE — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.VehicleRolesTooltipView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.VehicleRolesTooltipView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.VehicleRolesTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.VehicleRolesTooltipView — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting._Waiting__getWaiting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.cancelCallback (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.close (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.getSuspendedWaiting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.getWaiting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.getWaitingView (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.hide (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.isOpened (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.isResumeLocked (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.isSuspended (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.isVisible (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.resume (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.rollback (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.show (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.snapshort (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting.suspend (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.shop_page — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.meta_view.pages.shop_page — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- comp7.gui.impl.lobby.meta_view.pages.shop_page — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- comp7.gui.impl.lobby.meta_view.pages.shop_page — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_model_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.shop_page — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_shared (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.shop_page — IMPORTS → comp7.gui.shared.event_dispatcher (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.shop_page — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.shop_page — IMPORTS → items.customizations (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.shop_page — IMPORTS → logging (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages.shop_page — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:30Z | runtime_introspection | Read-only REPL inventory: 386 symbols and 377 relationships.
