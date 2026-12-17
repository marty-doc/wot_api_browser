# gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog runtime API

- Module: gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:51Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CONFIRM_DIALOG_ALIASES", 
    "ConfirmItemWindowMeta", 
    "ConfirmModuleDialog", 
    "Currency", 
    "EXTRA_MODULE_INFO", 
    "FIELD_HIGHLIGHT_TYPE", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "LOG_ERROR", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "getMoneyVO"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.CONFIRM_DIALOG_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BOOSTER_ICON", 
    "MODULE_ICON", 
    "ORDER_ICON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmItemWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setDataS", 
    "as_setSettingsS", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmItemWindowMeta.as_setDataS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmItemWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConfirmItemWindowMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmItemWindowMeta.as_setSettingsS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmItemWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConfirmItemWindowMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmItemWindowMeta.submit

- Kind: method
- Signature: (self, count, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmItemWindowMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "count", 
      "currency"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConfirmItemWindowMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ConfirmModuleDialog__getIcon", 
    "_callHandler", 
    "_dispose", 
    "_onShopResync", 
    "_populate", 
    "_prepareAndSendData", 
    "itemsCache", 
    "onWindowClose", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog._ConfirmModuleDialog__getIcon

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleDialog.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog._callHandler

- Kind: method
- Signature: (self, success, *kargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "success"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleDialog.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleDialog.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog._onShopResync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleDialog.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleDialog.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog._prepareAndSendData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleDialog.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleDialog.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog.submit

- Kind: method
- Signature: (self, count, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "count", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleDialog.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.EXTRA_MODULE_INFO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.FIELD_HIGHLIGHT_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache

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

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache", 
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

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache", 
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

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache", 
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

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache", 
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

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.getMoneyVO

- Kind: function
- Signature: (moneyObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "moneyObj"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/formatters/__init__.py", 
    "first_line": 186, 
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

- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.CONFIRM_DIALOG_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmItemWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmItemWindowMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmItemWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmItemWindowMeta.as_setSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmItemWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmItemWindowMeta.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmItemWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog._ConfirmModuleDialog__getIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog._callHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog._onShopResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog._prepareAndSendData (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.ConfirmModuleDialog — INHERITS → gui.Scaleform.daapi.view.meta.ConfirmItemWindowMeta.ConfirmItemWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleDialog — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:51Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 29 relationships.
