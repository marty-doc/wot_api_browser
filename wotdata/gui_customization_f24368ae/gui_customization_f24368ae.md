# gui.customization runtime API

- Module: gui.customization
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:45:09Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### gui.customization

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ICustomizationService", 
    "constants", 
    "getCustomizationServiceConfig", 
    "service", 
    "shared"
  ]
}

### gui.customization.ICustomizationService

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

### gui.customization.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.ICustomizationService"
}

### gui.customization.getCustomizationServiceConfig

- Kind: function
- Signature: (manager)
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

- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.buyItems (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.createCtx (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.fini (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.getCtx (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.getItems (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.getPaints (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.getStyles (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.init (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.sellItem (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_METHOD → gui.customization.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.customization.ICustomizationService — DECLARES_PROPERTY → gui.customization.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.customization.ICustomizationService — DECLARES_PROPERTY → gui.customization.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.customization.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.customization — IMPORTS → gui.customization.constants (Runtime module namespace reference)
- gui.customization — IMPORTS → gui.customization.service (Runtime module namespace reference)
- gui.customization — IMPORTS → gui.customization.shared (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:09Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 53 relationships.
