# gui.impl.lobby.customization.progressive_items_view.progressive_items_view runtime API

- Module: gui.impl.lobby.customization.progressive_items_view.progressive_items_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:20Z
- Symbols: 277
- Resources: 0

## Runtime symbols

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "BigWorld", 
    "CachedBlur", 
    "CustomizationTooltipContext", 
    "CustomizationType", 
    "GUI_SETTINGS", 
    "IAppLoader", 
    "ICustomizationService", 
    "IGuiLoader", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISettingsCore", 
    "ItemLevelInfoModel", 
    "ItemModel", 
    "ProgressiveItemsView", 
    "ProgressiveItemsViewModel", 
    "ProjectionDecalFormTags", 
    "R", 
    "URLMacros", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_PREVIEW_ICON_INNER_SIZE", 
    "_PREVIEW_ICON_INNER_SIZE_DEFAULT", 
    "_PREVIEW_ICON_SIZE", 
    "_logger", 
    "_ms", 
    "adisp_process", 
    "createTooltipData", 
    "dependency", 
    "g_currentVehicle", 
    "getProgressionItemStatusText", 
    "int2roman", 
    "isRendererPipelineDeferred", 
    "logging", 
    "showProgressiveItemsBrowserView", 
    "sound_web_api", 
    "ui_web_api", 
    "vehicles", 
    "webApiCollection"
  ]
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.BackportTooltipWindow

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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur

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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur._CachedBlur__updateRects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.addRect

- Kind: method
- Signature: (self, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.changeRect

- Kind: method
- Signature: (self, rectId, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.removeRect

- Kind: method
- Signature: (self, rectId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CustomizationTooltipContext(itemCD, vehicleIntCD, showInventoryBlock, level, showOnlyProgressBlock, skipQuestValidation, context)

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "context", 
    "itemCD", 
    "level", 
    "showInventoryBlock", 
    "showOnlyProgressBlock", 
    "skipQuestValidation", 
    "vehicleIntCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CustomizationTooltipContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CustomizationTooltipContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.itemCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.showInventoryBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.showOnlyProgressBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.skipQuestValidation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.vehicleIntCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader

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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService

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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache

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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext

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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getInProgress", 
    "getLevel", 
    "getLevelText", 
    "getProgressBlockType", 
    "getSelected", 
    "getTooltipId", 
    "getUnlocked", 
    "progressBlock", 
    "setIcon", 
    "setInProgress", 
    "setLevel", 
    "setLevelText", 
    "setSelected", 
    "setTooltipId", 
    "setUnlocked"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_level_info_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_level_info_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getInProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_level_info_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_level_info_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getLevelText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_level_info_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getProgressBlockType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_level_info_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_level_info_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_level_info_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_level_info_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.progressBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_level_info_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setInProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_level_info_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_level_info_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setLevelText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_level_info_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setSelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_level_info_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_level_info_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setUnlocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_level_info_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "eachLevelInfo", 
    "getCurrentLevel", 
    "getEachLevelInfoType", 
    "getItemId", 
    "getItemType", 
    "getItemUserString", 
    "getMaxLevel", 
    "getScaleFactor", 
    "setCurrentLevel", 
    "setItemId", 
    "setItemType", 
    "setItemUserString", 
    "setMaxLevel", 
    "setScaleFactor"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.eachLevelInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getEachLevelInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getItemId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getItemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getItemUserString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getScaleFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.setCurrentLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.setItemId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.setItemType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.setItemUserString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.setMaxLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.setScaleFactor

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/item_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_ProgressiveItemsView__appLoader", 
    "_ProgressiveItemsView__blur", 
    "_ProgressiveItemsView__c11nView", 
    "_ProgressiveItemsView__customizationService", 
    "_ProgressiveItemsView__getTooltipData", 
    "_ProgressiveItemsView__guiLoader", 
    "_ProgressiveItemsView__guiSettings", 
    "_ProgressiveItemsView__itemsCache", 
    "_ProgressiveItemsView__layoutID", 
    "_ProgressiveItemsView__lobbyContext", 
    "_ProgressiveItemsView__setEachLevelInfo", 
    "_ProgressiveItemsView__setItems", 
    "_ProgressiveItemsView__settingsCore", 
    "_ProgressiveItemsView__showVideo", 
    "_ProgressiveItemsView__urlMacros", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPossibleItemsForVehicle", 
    "_initialize", 
    "_itemsProgressData", 
    "_onLoaded", 
    "_onLoading", 
    "_onSelectItem", 
    "_possibleItems", 
    "_showVideoPage", 
    "_vehicle", 
    "createToolTip", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._ProgressiveItemsView__getTooltipData

- Kind: method
- Signature: (intCD, tooltip, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "intCD", 
      "tooltip", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/customization/progressive_items_view/progressive_items_view.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._ProgressiveItemsView__setEachLevelInfo

- Kind: method
- Signature: (self, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/customization/progressive_items_view/progressive_items_view.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._ProgressiveItemsView__setItems

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/customization/progressive_items_view/progressive_items_view.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._ProgressiveItemsView__showVideo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/customization/progressive_items_view/progressive_items_view.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._getPossibleItemsForVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/customization/progressive_items_view/progressive_items_view.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/customization/progressive_items_view/progressive_items_view.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/customization/progressive_items_view/progressive_items_view.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/customization/progressive_items_view/progressive_items_view.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._onSelectItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/customization/progressive_items_view/progressive_items_view.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._showVideoPage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/customization/progressive_items_view/progressive_items_view.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/customization/progressive_items_view/progressive_items_view.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/customization/progressive_items_view/progressive_items_view.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getIsRendererPipelineDeferred", 
    "getItemToScroll", 
    "getProgressiveItemsType", 
    "getTankLevel", 
    "getTankName", 
    "getTankType", 
    "getTutorialType", 
    "onSelectItem", 
    "progressiveItems", 
    "setIsRendererPipelineDeferred", 
    "setItemToScroll", 
    "setTankLevel", 
    "setTankName", 
    "setTankType", 
    "tutorial"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/progressive_items_view_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getIsRendererPipelineDeferred

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/progressive_items_view_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getItemToScroll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/progressive_items_view_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getProgressiveItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/progressive_items_view_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getTankLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/progressive_items_view_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getTankName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/progressive_items_view_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getTankType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/progressive_items_view_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getTutorialType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/progressive_items_view_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.progressiveItems

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.setIsRendererPipelineDeferred

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/progressive_items_view_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.setItemToScroll

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/progressive_items_view_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.setTankLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/progressive_items_view_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.setTankName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/progressive_items_view_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.setTankType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/progressive_items_view_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProjectionDecalFormTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "PREFIX", 
    "RECT1X2", 
    "RECT1X3", 
    "RECT1X4", 
    "RECT1X6", 
    "SQUARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros._getUserMacrosName

- Kind: method
- Signature: (self, macros)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "macros"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros._replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros.hasMarcos

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros.parse

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros", 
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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings"
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view._logger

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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "key"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/i18n.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.adisp_process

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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "tooltip", 
      "isSpecial", 
      "specialAlias", 
      "specialArgs", 
      "isWulfTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.g_currentVehicle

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

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.getProgressionItemStatusText

- Kind: function
- Signature: (level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/shared.py", 
    "first_line": 858, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.isRendererPipelineDeferred

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.showProgressiveItemsBrowserView

- Kind: function
- Signature: (ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_dispatcher.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.customization.progressive_items_view.progressive_items_view.webApiCollection

- Kind: function
- Signature: (*apiProviders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.addRect (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.changeRect (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.disable (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.enable (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.fini (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.removeRect (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.config (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur.enabled (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CachedBlur — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext._asdict (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext._make (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext._replace (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.context (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.level (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationTooltipContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.CustomizationType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel._initialize (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getInProgress (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getLevelText (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getProgressBlockType (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getSelected (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getTooltipId (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.getUnlocked (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setInProgress (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setLevelText (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setSelected (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setTooltipId (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.setUnlocked (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel.progressBlock (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemLevelInfoModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getEachLevelInfoType (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getItemId (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getItemType (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getItemUserString (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getMaxLevel (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.getScaleFactor (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.setCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.setItemId (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.setItemType (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.setItemUserString (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.setMaxLevel (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.setScaleFactor (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel.eachLevelInfo (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getIsRendererPipelineDeferred (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getItemToScroll (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getProgressiveItemsType (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getTankLevel (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getTankName (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getTankType (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.getTutorialType (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.setIsRendererPipelineDeferred (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.setItemToScroll (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.setTankLevel (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.setTankName (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.setTankType (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.progressiveItems (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel.tutorial (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._ProgressiveItemsView__getTooltipData (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._ProgressiveItemsView__setEachLevelInfo (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._ProgressiveItemsView__setItems (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._ProgressiveItemsView__showVideo (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._finalize (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._getPossibleItemsForVehicle (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._initialize (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._onLoading (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._onSelectItem (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView._showVideoPage (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView.update (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView.viewModel (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProgressiveItemsView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ProjectionDecalFormTags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros._replace (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros.clear (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros.hasMarcos (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros.parse (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.URLMacros — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view — IMPORTS → web.web_client_api.sound (Runtime module namespace reference)
- gui.impl.lobby.customization.progressive_items_view.progressive_items_view — IMPORTS → web.web_client_api.ui (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:20Z | runtime_introspection | Read-only REPL inventory: 277 symbols and 276 relationships.
