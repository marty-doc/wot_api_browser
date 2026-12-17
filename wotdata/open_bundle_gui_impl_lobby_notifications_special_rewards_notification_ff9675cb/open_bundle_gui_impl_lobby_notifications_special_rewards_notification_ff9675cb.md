# open_bundle.gui.impl.lobby.notifications.special_rewards_notification runtime API

- Module: open_bundle.gui.impl.lobby.notifications.special_rewards_notification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:10:30Z
- Symbols: 124
- Resources: 0

## Runtime symbols

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ATTACHMENTS_TOKEN_NAME", 
    "CustomizationModeSource", 
    "CustomizationModes", 
    "CustomizationTabs", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IItemsCache", 
    "IOpenBundleController", 
    "NotificationBase", 
    "SpecialRewardsNotification", 
    "SpecialRewardsNotificationModel", 
    "absolute_import", 
    "args2params", 
    "composeBonuses", 
    "dependency", 
    "findVehicleCD", 
    "getVehicleCDForStyle", 
    "isC11nEnabled", 
    "packBonusModelAndTooltipData", 
    "partial", 
    "replaceNoneKwargsModel", 
    "selectVehicleInHangar", 
    "showHangar", 
    "showStylePreview", 
    "sortBonuses"
  ]
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ATTACHMENTS_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.CustomizationModeSource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BOTTOM_PANEL", 
    "CAROUSEL", 
    "CONTEXT_MENU", 
    "NOTIFICATION", 
    "PROPERTIES_SHEET", 
    "REWARD_WINDOW", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.CustomizationModes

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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.CustomizationTabs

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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.GUI_ITEM_TYPE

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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService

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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService"
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache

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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache"
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache"
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache"
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "bundleIDs", 
    "config", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onSettingsChanged", 
    "onStatusChanged", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.bundleIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController"
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController"
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.getBonusPriority

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.getBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.getBundleTimeLeft

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.getCellBonusInfo

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.getReceivedCells

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isAllBundleCellsReceived

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isBonusVisible

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isBundleActive

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isEnabled

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isRandomPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isRareCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isUnicNotificationCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_NotificationBase__updatePrebattleControls", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_closeNotificationCenter", 
    "_finalize", 
    "_getEvents", 
    "_getPayload", 
    "_isPopUp", 
    "_linkageData", 
    "_onLoading", 
    "_update", 
    "linkageData"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._NotificationBase__updatePrebattleControls

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._closeNotificationCenter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._getPayload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase.linkageData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase"
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_SpecialRewardsNotification__c11nService", 
    "_SpecialRewardsNotification__fillBonuses", 
    "_SpecialRewardsNotification__getAllRewards", 
    "_SpecialRewardsNotification__itemsCache", 
    "_SpecialRewardsNotification__onInventoryUpdate", 
    "_SpecialRewardsNotification__onShowReward", 
    "_SpecialRewardsNotification__openBundle", 
    "_SpecialRewardsNotification__selectVehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_getCallbacks", 
    "_getEvents", 
    "_update", 
    "bundleID", 
    "cellRewards", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
  ]
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._SpecialRewardsNotification__fillBonuses

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._SpecialRewardsNotification__getAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/notifications/special_rewards_notification.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._SpecialRewardsNotification__onInventoryUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/notifications/special_rewards_notification.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._SpecialRewardsNotification__onShowReward

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification", 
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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._SpecialRewardsNotification__selectVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/notifications/special_rewards_notification.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/notifications/special_rewards_notification.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/notifications/special_rewards_notification.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/notifications/special_rewards_notification.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/notifications/special_rewards_notification.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification.bundleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification"
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification.cellRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification"
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification"
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getBonuses", 
    "getBonusesType", 
    "getBundleType", 
    "getIsButtonDisabled", 
    "onShowReward", 
    "setBonuses", 
    "setBundleType", 
    "setIsButtonDisabled"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/notifications/special_rewards_notification_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/notifications/special_rewards_notification_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.getBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/notifications/special_rewards_notification_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.getBundleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/notifications/special_rewards_notification_model.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.getIsButtonDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/notifications/special_rewards_notification_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.setBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/notifications/special_rewards_notification_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.setBundleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/notifications/special_rewards_notification_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.setIsButtonDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/notifications/special_rewards_notification_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.args2params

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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.composeBonuses

- Kind: function
- Signature: (rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.findVehicleCD

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.getVehicleCDForStyle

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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.isC11nEnabled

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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "bonuses", 
      "bonusModelsList", 
      "tooltipData", 
      "packer", 
      "showAttachmentsSets"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.partial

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

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.selectVehicleInHangar

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemCD", 
      "loadHangar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1032, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.showHangar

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
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.showStylePreview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehCD", 
      "style", 
      "descr", 
      "backCallback"
    ], 
    "code_flags": 16463, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1547, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### open_bundle.gui.impl.lobby.notifications.special_rewards_notification.sortBonuses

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.CustomizationModeSource — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.CustomizationModes — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.CustomizationTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.buyItems (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.closeCustomization (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.createCtx (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.destroyCtx (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.fini (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getAnchorParams (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getCamouflages (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getCtx (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getHightlighter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getItemByCD (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getItemByID (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getItems (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getPaints (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getSelectionMode (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getStyles (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.highlightRegions (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.init (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.isRegionSelected (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.resetHighlighting (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.selectRegions (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.sellItem (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.setDOFenabled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.setDOFparams (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.showCustomization (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.startHighlighter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.stopHighlighter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.isOver3dScene (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.fini (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.init (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.onDisconnected (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.update (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.items (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache.waitForSync (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.IOpenBundleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._NotificationBase__updatePrebattleControls (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._canNavigate (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._closeNotificationCenter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._finalize (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._getEvents (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._getPayload (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._onLoading (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase._update (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase.linkageData (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.NotificationBase — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel._initialize (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.getBonuses (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.getBonusesType (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.getBundleType (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.getIsButtonDisabled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.setBonuses (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.setBundleType (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel.setIsButtonDisabled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotificationModel — INHERITS → gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._SpecialRewardsNotification__fillBonuses (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._SpecialRewardsNotification__getAllRewards (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._SpecialRewardsNotification__onInventoryUpdate (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._SpecialRewardsNotification__onShowReward (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._SpecialRewardsNotification__selectVehicle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._canNavigate (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._getCallbacks (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._getEvents (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification._update (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification.bundleID (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification.cellRewards (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification.viewModel (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.SpecialRewardsNotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.special_rewards_notification — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:10:30Z | runtime_introspection | Read-only REPL inventory: 124 symbols and 113 relationships.
