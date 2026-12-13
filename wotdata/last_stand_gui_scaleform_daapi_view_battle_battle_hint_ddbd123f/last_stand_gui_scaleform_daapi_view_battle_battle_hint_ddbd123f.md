# last_stand.gui.scaleform.daapi.view.battle.battle_hint runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.battle_hint
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:26Z
- Symbols: 88
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.battle_hint

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BattleHint", 
    "BattleHintComponent", 
    "BattleHintMeta", 
    "BattleHintProgressConvoyMeta", 
    "BattleHintProgressDefenceMeta", 
    "BattleReplay", 
    "ConvoyProgressBarBattleHint", 
    "DefenceProgressBarBattleHint", 
    "IBattleSessionProvider", 
    "LS_BATTLE_HINTS_QUEUE_ID", 
    "ProgressBarMixin", 
    "absolute_import", 
    "copy", 
    "decimal_round", 
    "dependency", 
    "division", 
    "typing"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_cancelFadeOut", 
    "_dispose", 
    "_hideHint", 
    "_onBattleGoalChanged", 
    "_populate", 
    "_showHint", 
    "guiSessionProvider", 
    "lsBattleGuiCtrl"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_hints.component.BattleHintComponent", 
    "last_stand.gui.scaleform.daapi.view.meta.BattleHintMeta.BattleHintMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint._cancelFadeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint._hideHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint._onBattleGoalChanged

- Kind: method
- Signature: (self, goalName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint._showHint

- Kind: method
- Signature: (self, model, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint.lsBattleGuiCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BattleHintComponent__sessionProvider", 
    "_cancelFadeOut", 
    "_hideHint", 
    "_showHint", 
    "cancelFadeOut", 
    "getBattleHintsQueueParams", 
    "hideHint", 
    "onFadeOutFinished", 
    "showHint"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_hints.component.IBattleHintView"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent._cancelFadeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent._hideHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent._showHint

- Kind: method
- Signature: (self, model, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent.cancelFadeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent.getBattleHintsQueueParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent.hideHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent.onFadeOutFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent.showHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_cancelFadeOutS", 
    "as_clearPinnableHintS", 
    "as_hideHintS", 
    "as_showHintS", 
    "onFadeOutFinished"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta.as_cancelFadeOutS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta.as_clearPinnableHintS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta.as_hideHintS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta.as_showHintS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta.onFadeOutFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressConvoyMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setConvoyVehiclesStatusS"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressDefenceMeta.BattleHintProgressDefenceMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressConvoyMeta.as_setConvoyVehiclesStatusS

- Kind: method
- Signature: (self, states)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressConvoyMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_handleAsReplayS", 
    "as_updateHealthPointsS", 
    "as_updateProgressS", 
    "as_updateVehiclesS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta.as_handleAsReplayS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta.as_updateHealthPointsS

- Kind: method
- Signature: (self, nextWavePoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta.as_updateProgressS

- Kind: method
- Signature: (self, value, progressValue, pointsLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta.as_updateVehiclesS

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_dispose", 
    "_onConvoyDistanceIndicatorChanged", 
    "_onConvoyHealthChanged", 
    "_onConvoyStatusChanged", 
    "_onEnemiesStatusChanged", 
    "_populate"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin", 
    "last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressConvoyMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint._onConvoyDistanceIndicatorChanged

- Kind: method
- Signature: (self, distanceIndicator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint._onConvoyHealthChanged

- Kind: method
- Signature: (self, health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint._onConvoyStatusChanged

- Kind: method
- Signature: (self, convoyStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint._onEnemiesStatusChanged

- Kind: method
- Signature: (self, enemiesStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_dispose", 
    "_hideHint", 
    "_normalizeProgressValue", 
    "_onEnemiesInfoChanged", 
    "_onEnemiesStatusChanged", 
    "_onHealthBreakpointsChanged", 
    "_populate", 
    "_updateProgressBar"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin", 
    "last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressDefenceMeta.BattleHintProgressDefenceMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._hideHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._normalizeProgressValue

- Kind: method
- Signature: (self, currentValue, maxValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._onEnemiesInfoChanged

- Kind: method
- Signature: (self, enemiesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._onEnemiesStatusChanged

- Kind: method
- Signature: (self, enemiesStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._onHealthBreakpointsChanged

- Kind: method
- Signature: (self, healthBreakpoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._updateProgressBar

- Kind: method
- Signature: (self, enemiesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider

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

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEAD_ENEMY_STATUS_POSTFIX", 
    "DEFAULT_ENEMY_STATUS", 
    "STATUS_SORTING_ORDER", 
    "_formatEnemiesStatus", 
    "_getEnemiesInfo"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin._formatEnemiesStatus

- Kind: method
- Signature: (self, enemiesStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin._getEnemiesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_hint.decimal_round

- Kind: function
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

- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent._cancelFadeOut (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent._hideHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent._showHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent.cancelFadeOut (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent.getBattleHintsQueueParams (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent.hideHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent.onFadeOutFinished (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent.showHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintComponent — INHERITS → gui.battle_control.controllers.battle_hints.component.IBattleHintView (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta.as_cancelFadeOutS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta.as_clearPinnableHintS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta.as_hideHintS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta.as_showHintS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta.onFadeOutFinished (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressConvoyMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressConvoyMeta.as_setConvoyVehiclesStatusS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressConvoyMeta — INHERITS → last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressDefenceMeta.BattleHintProgressDefenceMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta.as_handleAsReplayS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta.as_updateHealthPointsS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta.as_updateProgressS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta.as_updateVehiclesS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHintProgressDefenceMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint._cancelFadeOut (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint._hideHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint._onBattleGoalChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint._showHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint.lsBattleGuiCtrl (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint — INHERITS → gui.battle_control.controllers.battle_hints.component.BattleHintComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint — INHERITS → last_stand.gui.scaleform.daapi.view.meta.BattleHintMeta.BattleHintMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint._onConvoyDistanceIndicatorChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint._onConvoyHealthChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint._onConvoyStatusChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint._onEnemiesStatusChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint — INHERITS → last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.ConvoyProgressBarBattleHint — INHERITS → last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressConvoyMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._hideHint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._normalizeProgressValue (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._onEnemiesInfoChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._onEnemiesStatusChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._onHealthBreakpointsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint._updateProgressBar (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint — INHERITS → last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.DefenceProgressBarBattleHint — INHERITS → last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressDefenceMeta.BattleHintProgressDefenceMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin._formatEnemiesStatus (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin._getEnemiesInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint.ProgressBarMixin — INHERITS → last_stand.gui.scaleform.daapi.view.battle.battle_hint.BattleHint (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint — IMPORTS → BattleReplay (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint — IMPORTS → copy (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.battle_hint — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:26Z | runtime_introspection | Read-only REPL inventory: 88 symbols and 94 relationships.
