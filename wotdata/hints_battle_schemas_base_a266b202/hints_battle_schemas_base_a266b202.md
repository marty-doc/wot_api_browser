# hints.battle.schemas.base runtime API

- Module: hints.battle.schemas.base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:26Z
- Symbols: 91
- Resources: 0

## Runtime symbols

### hints.battle.schemas.base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "CHMHistoryType", 
    "CHMLifecycleType", 
    "CHMSoundType", 
    "CHMTextType", 
    "CHMType", 
    "CHMVisualType", 
    "ClientHintHistoryModel", 
    "ClientHintHistorySchema", 
    "ClientHintLifecycleModel", 
    "ClientHintModel", 
    "ClientHintSchema", 
    "ClientHintSoundModel", 
    "ClientHintSoundSchema", 
    "ClientHintTextModel", 
    "ClientHintTextSchema", 
    "ClientHintVisualModel", 
    "ClientHintVisualSchema", 
    "CommonHintModel", 
    "CommonHintSchema", 
    "DEFAULT_COOLDOWN_TIME", 
    "DEFAULT_MIN_SHOW_TIME", 
    "DEFAULT_SHOW_TIME", 
    "DEFAULT_WAIT_TIME", 
    "HMCContextType", 
    "HMCPropsType", 
    "HTML_TEMPLATE_PATH", 
    "IBattleSessionProvider", 
    "IS_DEVELOPMENT", 
    "IS_VS_EDITOR", 
    "MIN_SHOW_TIME_LOWER_LIMIT", 
    "MIN_SHOW_TIME_UPPER_LIMIT", 
    "_DEFAULT_DISPLAY_COUNT", 
    "_logger", 
    "absolute_import", 
    "clientHintHistorySchema", 
    "clientHintLifecycleSchema", 
    "clientHintSchema", 
    "clientHintSoundSchema", 
    "clientHintTextSchema", 
    "clientHintVisualSchema", 
    "dependency", 
    "exceptions", 
    "fields", 
    "g_htmlTemplates", 
    "i18n", 
    "logging", 
    "makeHtmlString", 
    "models", 
    "patched_typing", 
    "schemas", 
    "typing", 
    "validate", 
    "validateHintModel", 
    "validateHintTextKey", 
    "validateHintTextModel", 
    "validateHintTextTemplate", 
    "validateLifecycleModel"
  ]
}

### hints.battle.schemas.base.ClientHintHistoryModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_reprArgs", 
    "cooldown", 
    "modifyPriority", 
    "perBattleCount", 
    "totalDisplayCount"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### hints.battle.schemas.base.ClientHintHistoryModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.ClientHintHistoryModel"
}

### hints.battle.schemas.base.ClientHintHistorySchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### hints.battle.schemas.base.ClientHintLifecycleModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_reprArgs", 
    "minShowTime", 
    "showTime", 
    "waitTime"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### hints.battle.schemas.base.ClientHintLifecycleModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.ClientHintLifecycleModel"
}

### hints.battle.schemas.base.ClientHintModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createVO", 
    "_formatMessage", 
    "_reprArgs", 
    "_sessionProvider", 
    "canBeShown", 
    "createVO", 
    "history", 
    "lifecycle", 
    "sound", 
    "text", 
    "validate", 
    "visual"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.CommonHintModel", 
    "py2to3.patched_typing.Generic"
  ]
}

### hints.battle.schemas.base.ClientHintModel._createVO

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.ClientHintModel"
}

### hints.battle.schemas.base.ClientHintModel._formatMessage

- Kind: method
- Signature: (self, message, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.ClientHintModel"
}

### hints.battle.schemas.base.ClientHintModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.ClientHintModel"
}

### hints.battle.schemas.base.ClientHintModel.canBeShown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.ClientHintModel"
}

### hints.battle.schemas.base.ClientHintModel.createVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.ClientHintModel"
}

### hints.battle.schemas.base.ClientHintModel.validate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.ClientHintModel"
}

### hints.battle.schemas.base.ClientHintSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "historySchema", 
    "soundSchema", 
    "textSchema", 
    "visualSchema"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.CommonHintSchema"
  ]
}

### hints.battle.schemas.base.ClientHintSoundModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_createAliveOnly", 
    "_createFx", 
    "_createNotify", 
    "_reprArgs", 
    "aliveOnly", 
    "createAliveOnly", 
    "createFx", 
    "createNotify", 
    "fx", 
    "notify"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### hints.battle.schemas.base.ClientHintSoundModel._createAliveOnly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.ClientHintSoundModel"
}

### hints.battle.schemas.base.ClientHintSoundModel._createFx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.ClientHintSoundModel"
}

### hints.battle.schemas.base.ClientHintSoundModel._createNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.ClientHintSoundModel"
}

### hints.battle.schemas.base.ClientHintSoundModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.ClientHintSoundModel"
}

### hints.battle.schemas.base.ClientHintSoundModel.createAliveOnly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.ClientHintSoundModel"
}

### hints.battle.schemas.base.ClientHintSoundModel.createFx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.ClientHintSoundModel"
}

### hints.battle.schemas.base.ClientHintSoundModel.createNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.ClientHintSoundModel"
}

### hints.battle.schemas.base.ClientHintSoundSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### hints.battle.schemas.base.ClientHintTextModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_createMessage", 
    "_message", 
    "_reprArgs", 
    "highlight", 
    "key", 
    "message", 
    "raw", 
    "template"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### hints.battle.schemas.base.ClientHintTextModel._createMessage

- Kind: method
- Signature: (raw=, key=, template=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.ClientHintTextModel"
}

### hints.battle.schemas.base.ClientHintTextModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.ClientHintTextModel"
}

### hints.battle.schemas.base.ClientHintTextModel.message

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.base.ClientHintTextModel"
}

### hints.battle.schemas.base.ClientHintTextSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### hints.battle.schemas.base.ClientHintVisualModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_reprArgs", 
    "image"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### hints.battle.schemas.base.ClientHintVisualModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.ClientHintVisualModel"
}

### hints.battle.schemas.base.ClientHintVisualSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### hints.battle.schemas.base.CommonHintModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_prepare", 
    "_reprArgs", 
    "context", 
    "props", 
    "uniqueName", 
    "validate"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.SchemaDependentModel", 
    "py2to3.patched_typing.Generic"
  ]
}

### hints.battle.schemas.base.CommonHintModel._prepare

- Kind: method
- Signature: (self, schema, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.CommonHintModel"
}

### hints.battle.schemas.base.CommonHintModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.CommonHintModel"
}

### hints.battle.schemas.base.CommonHintModel.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.base.CommonHintModel"
}

### hints.battle.schemas.base.CommonHintModel.validate

- Kind: method
- Signature: (self, arenaBonusType, gameplayName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.CommonHintModel"
}

### hints.battle.schemas.base.CommonHintSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "contextSchema", 
    "propsSchema"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### hints.battle.schemas.base.DEFAULT_COOLDOWN_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### hints.battle.schemas.base.DEFAULT_MIN_SHOW_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### hints.battle.schemas.base.DEFAULT_SHOW_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### hints.battle.schemas.base.DEFAULT_WAIT_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### hints.battle.schemas.base.HTML_TEMPLATE_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### hints.battle.schemas.base.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### hints.battle.schemas.base.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

### hints.battle.schemas.base.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### hints.battle.schemas.base.IS_VS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### hints.battle.schemas.base.MIN_SHOW_TIME_LOWER_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### hints.battle.schemas.base.MIN_SHOW_TIME_UPPER_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### hints.battle.schemas.base._DEFAULT_DISPLAY_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### hints.battle.schemas.base._logger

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

### hints.battle.schemas.base.g_htmlTemplates

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.HtmlTemplatesCache"
}

### hints.battle.schemas.base.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### hints.battle.schemas.base.validateHintModel

- Kind: function
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### hints.battle.schemas.base.validateHintTextKey

- Kind: function
- Signature: (key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### hints.battle.schemas.base.validateHintTextModel

- Kind: function
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### hints.battle.schemas.base.validateHintTextTemplate

- Kind: function
- Signature: (key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### hints.battle.schemas.base.validateLifecycleModel

- Kind: function
- Signature: (model)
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

- hints.battle.schemas.base.ClientHintHistoryModel — DECLARES_METHOD → hints.battle.schemas.base.ClientHintHistoryModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintHistoryModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- hints.battle.schemas.base.ClientHintHistorySchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- hints.battle.schemas.base.ClientHintLifecycleModel — DECLARES_METHOD → hints.battle.schemas.base.ClientHintLifecycleModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintLifecycleModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- hints.battle.schemas.base.ClientHintModel — DECLARES_METHOD → hints.battle.schemas.base.ClientHintModel._createVO (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintModel — DECLARES_METHOD → hints.battle.schemas.base.ClientHintModel._formatMessage (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintModel — DECLARES_METHOD → hints.battle.schemas.base.ClientHintModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintModel — DECLARES_METHOD → hints.battle.schemas.base.ClientHintModel.canBeShown (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintModel — DECLARES_METHOD → hints.battle.schemas.base.ClientHintModel.createVO (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintModel — DECLARES_METHOD → hints.battle.schemas.base.ClientHintModel.validate (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintModel — INHERITS → hints_common.battle.schemas.base.CommonHintModel (Runtime class __bases__)
- hints.battle.schemas.base.ClientHintModel — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- hints.battle.schemas.base.ClientHintSchema — INHERITS → hints_common.battle.schemas.base.CommonHintSchema (Runtime class __bases__)
- hints.battle.schemas.base.ClientHintSoundModel — DECLARES_METHOD → hints.battle.schemas.base.ClientHintSoundModel._createAliveOnly (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintSoundModel — DECLARES_METHOD → hints.battle.schemas.base.ClientHintSoundModel._createFx (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintSoundModel — DECLARES_METHOD → hints.battle.schemas.base.ClientHintSoundModel._createNotify (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintSoundModel — DECLARES_METHOD → hints.battle.schemas.base.ClientHintSoundModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintSoundModel — DECLARES_METHOD → hints.battle.schemas.base.ClientHintSoundModel.createAliveOnly (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintSoundModel — DECLARES_METHOD → hints.battle.schemas.base.ClientHintSoundModel.createFx (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintSoundModel — DECLARES_METHOD → hints.battle.schemas.base.ClientHintSoundModel.createNotify (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintSoundModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- hints.battle.schemas.base.ClientHintSoundSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- hints.battle.schemas.base.ClientHintTextModel — DECLARES_METHOD → hints.battle.schemas.base.ClientHintTextModel._createMessage (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintTextModel — DECLARES_METHOD → hints.battle.schemas.base.ClientHintTextModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintTextModel — DECLARES_PROPERTY → hints.battle.schemas.base.ClientHintTextModel.message (Runtime property descriptor)
- hints.battle.schemas.base.ClientHintTextModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- hints.battle.schemas.base.ClientHintTextSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- hints.battle.schemas.base.ClientHintVisualModel — DECLARES_METHOD → hints.battle.schemas.base.ClientHintVisualModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintVisualModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- hints.battle.schemas.base.ClientHintVisualSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- hints.battle.schemas.base.CommonHintModel — DECLARES_METHOD → hints.battle.schemas.base.CommonHintModel._prepare (Runtime class dictionary)
- hints.battle.schemas.base.CommonHintModel — DECLARES_METHOD → hints.battle.schemas.base.CommonHintModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.base.CommonHintModel — DECLARES_METHOD → hints.battle.schemas.base.CommonHintModel.validate (Runtime class dictionary)
- hints.battle.schemas.base.CommonHintModel — DECLARES_PROPERTY → hints.battle.schemas.base.CommonHintModel.uniqueName (Runtime property descriptor)
- hints.battle.schemas.base.CommonHintModel — INHERITS → hints_common.battle.schemas.base.SchemaDependentModel (Runtime class __bases__)
- hints.battle.schemas.base.CommonHintModel — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- hints.battle.schemas.base.CommonHintSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.exit (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.getCtx (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.start (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.stop (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_METHOD → hints.battle.schemas.base.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_PROPERTY → hints.battle.schemas.base.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_PROPERTY → hints.battle.schemas.base.IBattleSessionProvider.battleCache (Runtime property descriptor)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_PROPERTY → hints.battle.schemas.base.IBattleSessionProvider.dynamic (Runtime property descriptor)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_PROPERTY → hints.battle.schemas.base.IBattleSessionProvider.invitations (Runtime property descriptor)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_PROPERTY → hints.battle.schemas.base.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- hints.battle.schemas.base.IBattleSessionProvider — DECLARES_PROPERTY → hints.battle.schemas.base.IBattleSessionProvider.shared (Runtime property descriptor)
- hints.battle.schemas.base.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- hints.battle.schemas.base — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- hints.battle.schemas.base — EXPOSES_RUNTIME_INSTANCE → gui.HtmlTemplatesCache (Instance found in module global namespace)
- hints.battle.schemas.base — IMPORTS → dict2model.exceptions (Runtime module namespace reference)
- hints.battle.schemas.base — IMPORTS → dict2model.fields (Runtime module namespace reference)
- hints.battle.schemas.base — IMPORTS → dict2model.models (Runtime module namespace reference)
- hints.battle.schemas.base — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- hints.battle.schemas.base — IMPORTS → dict2model.validate (Runtime module namespace reference)
- hints.battle.schemas.base — IMPORTS → helpers.dependency (Runtime module namespace reference)
- hints.battle.schemas.base — IMPORTS → helpers.i18n (Runtime module namespace reference)
- hints.battle.schemas.base — IMPORTS → logging (Runtime module namespace reference)
- hints.battle.schemas.base — IMPORTS → py2to3.patched_typing (Runtime module namespace reference)
- hints.battle.schemas.base — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:26Z | runtime_introspection | Read-only REPL inventory: 91 symbols and 86 relationships.
