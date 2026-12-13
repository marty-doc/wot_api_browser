# TeamInfoComp7Component runtime API

- Module: TeamInfoComp7Component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:53Z
- Symbols: 78
- Resources: 0

## Runtime symbols

### TeamInfoComp7Component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "CallbackDelayer", 
    "Comp7CoreKeys", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "REQUEST_COOLDOWN", 
    "TeamInfoComp7Component", 
    "VOIP", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "typing", 
    "viewitems"
  ]
}

### TeamInfoComp7Component.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### TeamInfoComp7Component.CallbackDelayer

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

### TeamInfoComp7Component.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.CallbackDelayer"
}

### TeamInfoComp7Component.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.CallbackDelayer"
}

### TeamInfoComp7Component.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.CallbackDelayer"
}

### TeamInfoComp7Component.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.CallbackDelayer"
}

### TeamInfoComp7Component.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.CallbackDelayer"
}

### TeamInfoComp7Component.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.CallbackDelayer"
}

### TeamInfoComp7Component.Comp7CoreKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ROLE_SKILL_LEVEL", 
    "VOIP_CONNECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### TeamInfoComp7Component.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### TeamInfoComp7Component.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.DynamicScriptComponent"
}

### TeamInfoComp7Component.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoComp7Component.DynamicScriptComponent"
}

### TeamInfoComp7Component.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoComp7Component.DynamicScriptComponent"
}

### TeamInfoComp7Component.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.DynamicScriptComponent"
}

### TeamInfoComp7Component.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoComp7Component.DynamicScriptComponent"
}

### TeamInfoComp7Component.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.DynamicScriptComponent"
}

### TeamInfoComp7Component.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.DynamicScriptComponent"
}

### TeamInfoComp7Component.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoComp7Component.DynamicScriptComponent"
}

### TeamInfoComp7Component.IBattleSessionProvider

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

### TeamInfoComp7Component.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.IBattleSessionProvider"
}

### TeamInfoComp7Component.REQUEST_COOLDOWN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 86, 
  "attribute_names": [
    "ABILITIES", 
    "ANONYMIZER", 
    "APPLY_ADDITIONAL_XP", 
    "BADGES", 
    "BLUEPRINTS_CONVERT_SALE", 
    "BPF_COMMAND", 
    "BPF_SEEN", 
    "BUY_BATTLE_PASS", 
    "BUY_BATTLE_PASS_LEVELS", 
    "CALL_GM_METHOD", 
    "CHANGE_EVENT_ENQUEUE_DATA", 
    "CLIENT_LOG_UX_DATA_COOLDOWN", 
    "CLIENT_LOG_XMPP_DATA_COOLDOWN", 
    "CMD_BUY_VEHICLE", 
    "CMD_CHALLENGES_CHEAT", 
    "CMD_CHALLENGE_ACTIVATE", 
    "CMD_CHALLENGE_RESTART", 
    "CMD_CHALLENGE_SURRENDER", 
    "CMD_EASY_TANK_EQUIP_APPLY", 
    "CMD_EQUIP_OPT_DEVS_SEQUENCE", 
    "CMD_EQUIP_TMAN", 
    "CMD_EXCHANGE", 
    "CMD_FREE_XP_CONV", 
    "CMD_PET_SYSTEM_ADD_SYNERGY", 
    "CMD_PET_SYSTEM_BUY_PET", 
    "CMD_PET_SYSTEM_INTERACT_WITH_EVENT", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET_BONUS", 
    "CMD_PET_SYSTEM_SELECT_PET_NAME", 
    "CMD_PET_SYSTEM_SELECT_PET_STATE_BEHAVIOR", 
    "CMD_REMOVE_ONBOARDING", 
    "CMD_SELLING", 
    "CMD_TMAN_RESTORE", 
    "COMPLEX_OPERATION", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "DISMOUNT_ENHANCEMENT", 
    "EQUIP_ENHANCEMENT", 
    "EQUIP_OPTDEV", 
    "FILL_ALL_TANKMEN_SKILLS", 
    "FLUSH_RELATIONS", 
    "FL_REWARD", 
    "GM_KEEP_ALIVE", 
    "LOOTBOX", 
    "LOOTBOX_REROLL", 
    "MAKE_DENUNCIATION", 
    "MAPS_TRAINING_INITIAL_CONFIGURATION", 
    "NATION_CHANGE", 
    "PAWN_FREE_AWARD_LIST", 
    "PLAYERS_GLOBAL_RATING", 
    "PLAYER_CLAN_INFO", 
    "PLAYER_DOSSIER", 
    "PLAYER_GLOBAL_RATING", 
    "POST_PROGRESSION_BASE", 
    "POST_PROGRESSION_CELL", 
    "PREBATTLE_CREATION", 
    "PREBATTLE_INVITES", 
    "PREBATTLE_JOIN", 
    "PREBATTLE_NOT_READY", 
    "PREBATTLE_TEAM_NOT_READY", 
    "PREFERRED_MAPS", 
    "RECEIVE_OFFER_GIFT", 
    "RECEIVE_OFFER_GIFT_MULTIPLE", 
    "REPAIR_VEHICLE", 
    "REQUEST_CHAT_TOKEN", 
    "REQUEST_TOKEN", 
    "REQUEST_WEB_TOKEN", 
    "RESET_ALL_TANKMEN_SKILLS", 
    "RUN_QUEST", 
    "SEND_INVITATION_COOLDOWN", 
    "SET_ACHIEVEMENTS20_LAYOUT", 
    "SET_OFFER_BANNER_SEEN", 
    "SET_VIVOX_PRESENCE", 
    "SINGLE_TOKEN", 
    "SYNC_GIFTS", 
    "TANKMAN_RESPECIALIZE", 
    "UNIT_BROWSER_REFRESH", 
    "UNIT_CHANGE_FLAGS", 
    "UNIT_SET_READY", 
    "UNIT_UPDATE_EXTRAS", 
    "UPDATE_IN_BATTLE_PLAYER_RELATIONS", 
    "VEHICLE_BAN_SELECTION", 
    "VEHICLE_IN_BATTLE_SWITCH", 
    "WATCH_REPLAY"
  ], 
  "bases": []
}

### TeamInfoComp7Component.TeamInfoComp7Component

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_TeamInfoComp7Component__getVehicleBanCtrl", 
    "_TeamInfoComp7Component__invalidateRoleSkillLevels", 
    "_TeamInfoComp7Component__invalidateTeamVivoxChannel", 
    "_TeamInfoComp7Component__onJoinedVoipChannel", 
    "_TeamInfoComp7Component__onLeftVoipChannel", 
    "_TeamInfoComp7Component__sessionProvider", 
    "_TeamInfoComp7Component__updateCandidatesForBan", 
    "_TeamInfoComp7Component__updatePlayersChoiceForBan", 
    "_TeamInfoComp7Component__updateVehicleBanEndTime", 
    "_TeamInfoComp7Component__updateVehiclePrepickEndTime", 
    "_TeamInfoComp7Component__updateVivoxPresence", 
    "_TeamInfoComp7Component__updateVoipConnection", 
    "_onAvatarReady", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "set_banVotingStates", 
    "set_candidatesForBan", 
    "set_endPrepickTime", 
    "set_endVotingTime", 
    "set_roleSkillLevels", 
    "set_teamVivoxChannel"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__getVehicleBanCtrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

### TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__invalidateRoleSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

### TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__invalidateTeamVivoxChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

### TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__onJoinedVoipChannel

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

### TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__onLeftVoipChannel

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

### TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__updateCandidatesForBan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

### TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__updatePlayersChoiceForBan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

### TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__updateVehicleBanEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

### TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__updateVehiclePrepickEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

### TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__updateVivoxPresence

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

### TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__updateVoipConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

### TeamInfoComp7Component.TeamInfoComp7Component._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

### TeamInfoComp7Component.TeamInfoComp7Component.onEnterWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

### TeamInfoComp7Component.TeamInfoComp7Component.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

### TeamInfoComp7Component.TeamInfoComp7Component.set_banVotingStates

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

### TeamInfoComp7Component.TeamInfoComp7Component.set_candidatesForBan

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

### TeamInfoComp7Component.TeamInfoComp7Component.set_endPrepickTime

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

### TeamInfoComp7Component.TeamInfoComp7Component.set_endVotingTime

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

### TeamInfoComp7Component.TeamInfoComp7Component.set_roleSkillLevels

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

### TeamInfoComp7Component.TeamInfoComp7Component.set_teamVivoxChannel

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoComp7Component.TeamInfoComp7Component"
}

### TeamInfoComp7Component.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- TeamInfoComp7Component.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- TeamInfoComp7Component.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- TeamInfoComp7Component.CallbackDelayer — DECLARES_METHOD → TeamInfoComp7Component.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- TeamInfoComp7Component.CallbackDelayer — DECLARES_METHOD → TeamInfoComp7Component.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- TeamInfoComp7Component.CallbackDelayer — DECLARES_METHOD → TeamInfoComp7Component.CallbackDelayer.delayCallback (Runtime class dictionary)
- TeamInfoComp7Component.CallbackDelayer — DECLARES_METHOD → TeamInfoComp7Component.CallbackDelayer.destroy (Runtime class dictionary)
- TeamInfoComp7Component.CallbackDelayer — DECLARES_METHOD → TeamInfoComp7Component.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- TeamInfoComp7Component.CallbackDelayer — DECLARES_METHOD → TeamInfoComp7Component.CallbackDelayer.stopCallback (Runtime class dictionary)
- TeamInfoComp7Component.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- TeamInfoComp7Component.Comp7CoreKeys — INHERITS → enum.Enum (Runtime class __bases__)
- TeamInfoComp7Component.DynamicScriptComponent — DECLARES_METHOD → TeamInfoComp7Component.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- TeamInfoComp7Component.DynamicScriptComponent — DECLARES_METHOD → TeamInfoComp7Component.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- TeamInfoComp7Component.DynamicScriptComponent — DECLARES_METHOD → TeamInfoComp7Component.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- TeamInfoComp7Component.DynamicScriptComponent — DECLARES_METHOD → TeamInfoComp7Component.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- TeamInfoComp7Component.DynamicScriptComponent — DECLARES_PROPERTY → TeamInfoComp7Component.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- TeamInfoComp7Component.DynamicScriptComponent — DECLARES_PROPERTY → TeamInfoComp7Component.DynamicScriptComponent._isValid (Runtime property descriptor)
- TeamInfoComp7Component.DynamicScriptComponent — DECLARES_PROPERTY → TeamInfoComp7Component.DynamicScriptComponent.keyName (Runtime property descriptor)
- TeamInfoComp7Component.DynamicScriptComponent — DECLARES_PROPERTY → TeamInfoComp7Component.DynamicScriptComponent.spaceID (Runtime property descriptor)
- TeamInfoComp7Component.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.exit (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.start (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.stop (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_METHOD → TeamInfoComp7Component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_PROPERTY → TeamInfoComp7Component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_PROPERTY → TeamInfoComp7Component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_PROPERTY → TeamInfoComp7Component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_PROPERTY → TeamInfoComp7Component.IBattleSessionProvider.invitations (Runtime property descriptor)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_PROPERTY → TeamInfoComp7Component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- TeamInfoComp7Component.IBattleSessionProvider — DECLARES_PROPERTY → TeamInfoComp7Component.IBattleSessionProvider.shared (Runtime property descriptor)
- TeamInfoComp7Component.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- TeamInfoComp7Component.TeamInfoComp7Component — DECLARES_METHOD → TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__getVehicleBanCtrl (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component — DECLARES_METHOD → TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__invalidateRoleSkillLevels (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component — DECLARES_METHOD → TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__invalidateTeamVivoxChannel (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component — DECLARES_METHOD → TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__onJoinedVoipChannel (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component — DECLARES_METHOD → TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__onLeftVoipChannel (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component — DECLARES_METHOD → TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__updateCandidatesForBan (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component — DECLARES_METHOD → TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__updatePlayersChoiceForBan (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component — DECLARES_METHOD → TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__updateVehicleBanEndTime (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component — DECLARES_METHOD → TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__updateVehiclePrepickEndTime (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component — DECLARES_METHOD → TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__updateVivoxPresence (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component — DECLARES_METHOD → TeamInfoComp7Component.TeamInfoComp7Component._TeamInfoComp7Component__updateVoipConnection (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component — DECLARES_METHOD → TeamInfoComp7Component.TeamInfoComp7Component._onAvatarReady (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component — DECLARES_METHOD → TeamInfoComp7Component.TeamInfoComp7Component.onEnterWorld (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component — DECLARES_METHOD → TeamInfoComp7Component.TeamInfoComp7Component.onLeaveWorld (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component — DECLARES_METHOD → TeamInfoComp7Component.TeamInfoComp7Component.set_banVotingStates (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component — DECLARES_METHOD → TeamInfoComp7Component.TeamInfoComp7Component.set_candidatesForBan (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component — DECLARES_METHOD → TeamInfoComp7Component.TeamInfoComp7Component.set_endPrepickTime (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component — DECLARES_METHOD → TeamInfoComp7Component.TeamInfoComp7Component.set_endVotingTime (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component — DECLARES_METHOD → TeamInfoComp7Component.TeamInfoComp7Component.set_roleSkillLevels (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component — DECLARES_METHOD → TeamInfoComp7Component.TeamInfoComp7Component.set_teamVivoxChannel (Runtime class dictionary)
- TeamInfoComp7Component.TeamInfoComp7Component — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- TeamInfoComp7Component — IMPORTS → VOIP (Runtime module namespace reference)
- TeamInfoComp7Component — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- TeamInfoComp7Component — IMPORTS → helpers.dependency (Runtime module namespace reference)
- TeamInfoComp7Component — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:53Z | runtime_introspection | Read-only REPL inventory: 78 symbols and 80 relationships.
