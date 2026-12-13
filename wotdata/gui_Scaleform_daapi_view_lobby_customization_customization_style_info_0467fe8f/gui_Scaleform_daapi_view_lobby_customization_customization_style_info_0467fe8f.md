# gui.Scaleform.daapi.view.lobby.customization.customization_style_info runtime API

- Module: gui.Scaleform.daapi.view.lobby.customization.customization_style_info
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:53Z
- Symbols: 153
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "Area", 
    "BACKGROUND_ALPHA_DEFERRED", 
    "BACKGROUND_ALPHA_FORWARD", 
    "ButtonVO", 
    "C11nId", 
    "CachedBlur", 
    "CallbackDelayer", 
    "CustomizationStyleInfo", 
    "CustomizationStyleInfoMeta", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IItemsCache", 
    "ITEM_PRICE_EMPTY", 
    "ParamVO", 
    "R", 
    "STYLE_INFO_BLUR_DELAY", 
    "SeasonType", 
    "StyleInfoVO", 
    "_INSERTION_CLOSE_TAG", 
    "_INSERTION_OPEN_TAG", 
    "_INSERTION_OPEN_TAG_BIG", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_currentVehicle", 
    "getSuitableText", 
    "getTotalPurchaseInfo", 
    "isRendererPipelineDeferred", 
    "makeHtmlString", 
    "namedtuple", 
    "round_py2_style", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.Area

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "MISC", 
    "TANK_PARTS"
  ], 
  "bases": [
    "vehicle_systems.tankStructure.TankPartIndexes"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.BACKGROUND_ALPHA_DEFERRED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.BACKGROUND_ALPHA_FORWARD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ButtonVO(enabled, label, disabledTooltip, visible)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "disabledTooltip", 
    "enabled", 
    "label", 
    "visible"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ButtonVO object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ButtonVO object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO.disabledTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO.visible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

C11nId(areaId, slotType, regionIdx)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "areaId", 
    "regionIdx", 
    "slotType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new C11nId object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new C11nId object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId.areaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId.regionIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId.slotType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur._CachedBlur__updateRects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.addRect

- Kind: method
- Signature: (self, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.changeRect

- Kind: method
- Signature: (self, rectId, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.removeRect

- Kind: method
- Signature: (self, rectId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_CustomizationStyleInfo__enableBlur", 
    "_CustomizationStyleInfo__installStyle", 
    "_CustomizationStyleInfo__makeButtonVO", 
    "_CustomizationStyleInfo__makeParamsVO", 
    "_CustomizationStyleInfo__makeVO", 
    "_CustomizationStyleInfo__onCustomizationHelperRecreated", 
    "_CustomizationStyleInfo__onUpdateStyleInfoDOF", 
    "_CustomizationStyleInfo__onVehicleChangeStarted", 
    "_CustomizationStyleInfo__setBackgroundAlpha", 
    "_dispose", 
    "_populate", 
    "disableBlur", 
    "hide", 
    "itemsCache", 
    "onApply", 
    "onClose", 
    "onWidthUpdated", 
    "service", 
    "show", 
    "updateButton", 
    "visible"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.CustomizationStyleInfoMeta.CustomizationStyleInfoMeta", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__enableBlur

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__installStyle

- Kind: method
- Signature: (self, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__makeButtonVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__makeParamsVO

- Kind: method
- Signature: (self, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__makeVO

- Kind: method
- Signature: (self, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__onCustomizationHelperRecreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__onUpdateStyleInfoDOF

- Kind: method
- Signature: (self, paramsDOF)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__onVehicleChangeStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__setBackgroundAlpha

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.disableBlur

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.onApply

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.onWidthUpdated

- Kind: method
- Signature: (self, x, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.updateButton

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.visible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "as_buttonUpdateS", 
    "as_hideS", 
    "as_setBackgroundAlphaS", 
    "as_setDataS", 
    "as_showS", 
    "onApply", 
    "onClose", 
    "onWidthUpdated"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.as_buttonUpdateS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.as_hideS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.as_setBackgroundAlphaS

- Kind: method
- Signature: (self, alpha)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.as_showS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.onApply

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.onWidthUpdated

- Kind: method
- Signature: (self, x, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService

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

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ParamVO(iconSrc, paramText)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "iconSrc", 
    "paramText"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ParamVO object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ParamVO object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO.iconSrc

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO.paramText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.STYLE_INFO_BLUR_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.SeasonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.SeasonType"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

StyleInfoVO(styleName, styleInfo, styleInfoBig, suitableBlock, styleParams)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "styleInfo", 
    "styleInfoBig", 
    "styleName", 
    "styleParams", 
    "suitableBlock"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new StyleInfoVO object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new StyleInfoVO object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO.styleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO.styleInfoBig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO.styleName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO.styleParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO.suitableBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info._INSERTION_CLOSE_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info._INSERTION_OPEN_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info._INSERTION_OPEN_TAG_BIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.g_currentVehicle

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

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.getSuitableText

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.getTotalPurchaseInfo

- Kind: function
- Signature: (purchaseItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.isRendererPipelineDeferred

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.round_py2_style

- Kind: function
- Signature: (number)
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

- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.Area — INHERITS → vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO.disabledTooltip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO.enabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO.label (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO.visible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId.areaId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId.regionIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId.slotType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.addRect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.changeRect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.disable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.enable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.removeRect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.config (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.enabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.as_buttonUpdateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.as_hideS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.as_setBackgroundAlphaS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.as_showS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.onApply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.onWidthUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__enableBlur (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__installStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__makeButtonVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__makeParamsVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__onCustomizationHelperRecreated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__onUpdateStyleInfoDOF (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__setBackgroundAlpha (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.disableBlur (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.onApply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.onWidthUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.updateButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.visible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo — INHERITS → gui.Scaleform.daapi.view.meta.CustomizationStyleInfoMeta.CustomizationStyleInfoMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO.iconSrc (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO.paramText (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.SeasonType — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO.styleInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO.styleInfoBig (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO.styleName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO.styleParams (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO.suitableBlock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:53Z | runtime_introspection | Read-only REPL inventory: 153 symbols and 144 relationships.
