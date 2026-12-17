# account_helpers.settings_core.battle_communications_settings runtime API

- Module: account_helpers.settings_core.battle_communications_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:20Z
- Symbols: 106
- Resources: 0

## Runtime symbols

### account_helpers.settings_core.battle_communications_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BattleCommStorageKeys", 
    "BattleCommunicationSettings", 
    "BattleReplay", 
    "Event", 
    "IBattleCommunicationsSettings", 
    "IBattleSessionProvider", 
    "ISettingsCache", 
    "ISettingsCore", 
    "WidgetType", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "typing"
  ]
}

### account_helpers.settings_core.battle_communications_settings.BattleCommStorageKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ENABLE_BATTLE_COMMUNICATION", 
    "ENABLE_COMMENDATIONS_FEEDBACK", 
    "SHOW_BASE_MARKERS", 
    "SHOW_CALLOUT_MESSAGES", 
    "SHOW_COM_IN_PLAYER_LIST", 
    "SHOW_LOCATION_MARKERS", 
    "SHOW_STICKY_MARKERS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_avatarBecomePlayerHandler", 
    "_coreEnabled", 
    "_coreSettingsChangeHandler", 
    "_enableCommendationsFeedback", 
    "_isEnabled", 
    "_onSettingsReady", 
    "_quitBattleHandler", 
    "_resolveEnabled", 
    "_sessionProvider", 
    "_settingsCache", 
    "_settingsCore", 
    "_showBaseMarkers", 
    "_showCalloutMessages", 
    "_showInPlayerList", 
    "_showLocationMarkers", 
    "_showStickyMarkers", 
    "_vseSettingsChangeHandler", 
    "fini", 
    "init", 
    "isEnabled", 
    "onChanged", 
    "showBaseMarkers", 
    "showCalloutMessages", 
    "showCommendationsFeedbackOnReceive", 
    "showInPlayerList", 
    "showLocationMarkers", 
    "showStickyMarkers"
  ], 
  "bases": [
    "skeletons.account_helpers.settings_core.IBattleCommunicationsSettings"
  ]
}

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._avatarBecomePlayerHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/battle_communications_settings.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._coreEnabled

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/battle_communications_settings.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._coreSettingsChangeHandler

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/battle_communications_settings.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._onSettingsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/battle_communications_settings.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._quitBattleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/battle_communications_settings.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._resolveEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/battle_communications_settings.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._vseSettingsChangeHandler

- Kind: method
- Signature: (self, settingsID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settingsID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/battle_communications_settings.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/battle_communications_settings.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/battle_communications_settings.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings"
}

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.showBaseMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings"
}

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.showCalloutMessages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings"
}

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.showCommendationsFeedbackOnReceive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings"
}

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.showInPlayerList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings"
}

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.showLocationMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings"
}

### account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.showStickyMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings"
}

### account_helpers.settings_core.battle_communications_settings.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### account_helpers.settings_core.battle_communications_settings.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "fini", 
    "init", 
    "isEnabled", 
    "onChanged", 
    "showBaseMarkers", 
    "showCalloutMessages", 
    "showCommendationsFeedbackOnReceive", 
    "showInPlayerList", 
    "showLocationMarkers", 
    "showStickyMarkers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings"
}

### account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.showBaseMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings"
}

### account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.showCalloutMessages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings"
}

### account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings"
}

### account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.showInPlayerList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings"
}

### account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.showLocationMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings"
}

### account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.showStickyMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings"
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider"
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.ISettingsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "delSettings", 
    "fini", 
    "getSectionSettings", 
    "getSetting", 
    "getVersion", 
    "init", 
    "isSynced", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "setSectionSettings", 
    "setSettings", 
    "setVersion", 
    "settings", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.delSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.getSectionSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.getSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.getVersion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.isSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.setSectionSettings

- Kind: method
- Signature: (self, section, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.setVersion

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache"
}

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache", 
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
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.battle_communications_settings.ISettingsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCache"
}

### account_helpers.settings_core.battle_communications_settings.ISettingsCore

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

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore", 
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

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore", 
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

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore", 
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

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore", 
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

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore", 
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

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore", 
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

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore", 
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

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore", 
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

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore", 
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

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore", 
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

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore", 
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

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore", 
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

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore", 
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

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore", 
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

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore", 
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

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore"
}

### account_helpers.settings_core.battle_communications_settings.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.battle_communications_settings.ISettingsCore", 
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

### account_helpers.settings_core.battle_communications_settings.WidgetType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ALLY_LIST", 
    "BATTLE_COMMUNICATION", 
    "CHAT", 
    "COUNTDOWN", 
    "ENEMY_LIST", 
    "MINIMAP", 
    "PRIMARY_OBJECTIVE", 
    "PROGRESS_COUNTER", 
    "RESPAWN_HUD", 
    "SECONDARY_OBJECTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### account_helpers.settings_core.battle_communications_settings.g_playerEvents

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- account_helpers.settings_core.battle_communications_settings.BattleCommStorageKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._avatarBecomePlayerHandler (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._coreEnabled (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._coreSettingsChangeHandler (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._onSettingsReady (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._quitBattleHandler (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._resolveEnabled (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings._vseSettingsChangeHandler (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.fini (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.init (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.isEnabled (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.showBaseMarkers (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.showCalloutMessages (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.showCommendationsFeedbackOnReceive (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.showInPlayerList (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.showLocationMarkers (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings.showStickyMarkers (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.BattleCommunicationSettings — INHERITS → skeletons.account_helpers.settings_core.IBattleCommunicationsSettings (Runtime class __bases__)
- account_helpers.settings_core.battle_communications_settings.Event — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.Event.clear (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.fini (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.init (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.isEnabled (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.showBaseMarkers (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.showCalloutMessages (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.showInPlayerList (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.showLocationMarkers (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings.showStickyMarkers (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleCommunicationsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.exit (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.getCtx (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.start (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.stop (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.battleCache (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.dynamic (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.invitations (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider.shared (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCache.clear (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCache.delSettings (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCache.fini (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCache.getSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCache.getSetting (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCache.getVersion (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCache.init (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCache.isSynced (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCache.setSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCache.setSettings (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCache.setVersion (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCache.update (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.ISettingsCache.settings (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.ISettingsCache.waitForSync (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.ISettingsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCore.applySetting (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCore.applySettings (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCore.applyStorages (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCore.clear (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCore.clearStorages (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCore.confirmChanges (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCore.fini (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCore.getApplyMethod (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCore.getSetting (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCore.init (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCore.isSettingChanged (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCore.packSettings (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCore.previewSetting (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCore.revertSettings (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore — DECLARES_METHOD → account_helpers.settings_core.battle_communications_settings.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.ISettingsCore.interfaceScale (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.ISettingsCore.isReady (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.ISettingsCore.options (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.ISettingsCore.serverSettings (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore — DECLARES_PROPERTY → account_helpers.settings_core.battle_communications_settings.ISettingsCore.storages (Runtime property descriptor)
- account_helpers.settings_core.battle_communications_settings.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.battle_communications_settings.WidgetType — INHERITS → enum.IntEnum (Runtime class __bases__)
- account_helpers.settings_core.battle_communications_settings — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- account_helpers.settings_core.battle_communications_settings — IMPORTS → BattleReplay (Runtime module namespace reference)
- account_helpers.settings_core.battle_communications_settings — IMPORTS → helpers.dependency (Runtime module namespace reference)
- account_helpers.settings_core.battle_communications_settings — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:20Z | runtime_introspection | Read-only REPL inventory: 106 symbols and 108 relationships.
