# gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers runtime API

- Module: gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:50Z
- Symbols: 99
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "CMLabel", 
    "ConfirmC11nSellMeta", 
    "ContextMenu", 
    "CustomizationCMHandler", 
    "DialogsInterface", 
    "EventSystemEntity", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IItemsCache", 
    "SequenceIDGenerator", 
    "absolute_import", 
    "adisp_process", 
    "customizationPreview", 
    "dependency", 
    "getAvailableForSellCustomizationCount", 
    "isCustomizationAvailableForSell", 
    "math", 
    "option"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CMLabel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ACTIVATE", 
    "ADD_TO_COMPARE", 
    "BUY", 
    "BUY_MORE", 
    "CONVERT_BLUEPRINT", 
    "CONVERT_BLUEPRINT_MAX", 
    "DECONSTRUCT", 
    "EXCHANGE", 
    "GO_TO_COLLECTION", 
    "INFORMATION", 
    "NATION_CHANGE", 
    "PREVIEW", 
    "PREVIEW_CUSTOMIZATION", 
    "REMOVE", 
    "RESTORE", 
    "SALE_OPTION", 
    "SELL", 
    "SHOW_BLUEPRINT", 
    "SHOW_IN_HANGAR", 
    "STATS", 
    "UPGRADE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "getActionVO", 
    "getActualPrices", 
    "getDefaultPrices", 
    "getDefaultValue", 
    "getEventType", 
    "getMaxAvailableItemsCount", 
    "getStepFactor", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.confirm_customization_item_dialog_meta.ConfirmC11nBuyMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getActionVO

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getActualPrices

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getDefaultPrices

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getDefaultValue

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getMaxAvailableItemsCount

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getStepFactor

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.submit

- Kind: method
- Signature: (self, item, count, _, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_generateOptions", 
    "_getOptionCustomData", 
    "_initFlashValues", 
    "_isVisible", 
    "_makeOption"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu._generateOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu._getOptionCustomData

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu._isVisible

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu._makeOption

- Kind: method
- Signature: (self, label, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_CustomizationCMHandler__itemsCache", 
    "_CustomizationCMHandler__sellItem", 
    "_CustomizationCMHandler__service", 
    "_CustomizationCMHandler__sqGen", 
    "_getOptionCustomData", 
    "_initFlashValues", 
    "preview", 
    "sell"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu", 
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler._CustomizationCMHandler__sellItem

- Kind: method
- Signature: (self, itemCD, count, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler._getOptionCustomData

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler.preview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler.sell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "addListener", 
    "addRestriction", 
    "fireEvent", 
    "removeListener", 
    "removeRestriction"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity.addListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity.addRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity.fireEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity.removeListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity.removeRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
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

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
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

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.customizationPreview

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.getAvailableForSellCustomizationCount

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.isCustomizationAvailableForSell

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.option

- Kind: function
- Signature: (order, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CMLabel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getActionVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getActualPrices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getDefaultPrices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getDefaultValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getEventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getMaxAvailableItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.getStepFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ConfirmC11nSellMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.confirm_customization_item_dialog_meta.ConfirmC11nBuyMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu._makeOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ContextMenu — INHERITS → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler._CustomizationCMHandler__sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler.preview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler.sell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler — INHERITS → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.CustomizationCMHandler — INHERITS → gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity.addListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity.addRestriction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity.fireEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity.removeListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity.removeRestriction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.EventSystemEntity — INHERITS → gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator.max (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers — IMPORTS → gui.DialogsInterface (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.customization.customization_cm_handlers — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:50Z | runtime_introspection | Read-only REPL inventory: 99 symbols and 97 relationships.
