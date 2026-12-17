# holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot runtime API

- Module: holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:54:57Z
- Symbols: 86
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_INDICES", 
    "HONotification", 
    "HOSackRareLoot", 
    "HoSackRareLootModel", 
    "ICustomizationService", 
    "IItemsCache", 
    "absolute_import", 
    "dependency"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.GUI_ITEM_TYPE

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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_HONotification__friendController", 
    "_HONotification__hangarSwitchController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canShowStyle", 
    "_finalize", 
    "_gfNotificationController", 
    "_hoController", 
    "_navigateToNy", 
    "_onLoading", 
    "_showStylePreview", 
    "_update", 
    "currentHangarAcceptable"
  ], 
  "bases": [
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification._canShowStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_notification.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_notification.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification._navigateToNy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "objectName", 
      "executeBeforeSwitch"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_notification.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_notification.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification._showStylePreview

- Kind: method
- Signature: (self, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "style"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_notification.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_notification.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification.currentHangarAcceptable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_HOSackRareLoot__c11n", 
    "_HOSackRareLoot__getCustomizationItem", 
    "_HOSackRareLoot__getItemTypeID", 
    "_HOSackRareLoot__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot._HOSackRareLoot__getCustomizationItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_sack_rare_loot.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot._HOSackRareLoot__getItemTypeID

- Kind: method
- Signature: (itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemTypeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_sack_rare_loot.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_sack_rare_loot.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_sack_rare_loot.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getAmount", 
    "getIconName", 
    "getItemType", 
    "getRarity", 
    "getUserName", 
    "setAmount", 
    "setIconName", 
    "setItemType", 
    "setRarity", 
    "setUserName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_sack_rare_loot_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.getAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_sack_rare_loot_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_sack_rare_loot_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.getItemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_sack_rare_loot_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.getRarity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_sack_rare_loot_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_sack_rare_loot_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.setAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_sack_rare_loot_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.setIconName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_sack_rare_loot_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.setItemType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_sack_rare_loot_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.setRarity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_sack_rare_loot_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_sack_rare_loot_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService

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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache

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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification._canShowStyle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification._navigateToNy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification._showStylePreview (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification.currentHangarAcceptable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HONotification — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot._HOSackRareLoot__getCustomizationItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot._HOSackRareLoot__getItemTypeID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HOSackRareLoot — INHERITS → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.getAmount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.getIconName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.getItemType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.getRarity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.getUserName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.setAmount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.setIconName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.setItemType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.setRarity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel.setUserName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.HoSackRareLootModel — INHERITS → gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.buyItems (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.closeCustomization (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.createCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.destroyCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getAnchorParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getCamouflages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getHightlighter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getItemByCD (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getItemByID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getItems (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getPaints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getSelectionMode (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getStyles (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.highlightRegions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.isRegionSelected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.resetHighlighting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.selectRegions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.sellItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.setDOFenabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.setDOFparams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.showCustomization (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.startHighlighter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.stopHighlighter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.isOver3dScene (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_sack_rare_loot — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:54:57Z | runtime_introspection | Read-only REPL inventory: 86 symbols and 87 relationships.
