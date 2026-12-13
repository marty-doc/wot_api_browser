# frontline.gui.Scaleform.daapi.view.battle.frontline_plugins runtime API

- Module: frontline.gui.Scaleform.daapi.view.battle.frontline_plugins
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:42Z
- Symbols: 98
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_MARKER_STATES", 
    "FrontlineRespawnableVehicleMarkerPlugin", 
    "FrontlineVehicleMarkerPlugin", 
    "VehicleMarkerPlugin", 
    "_FRONTLINE_STATUS_EFFECTS_PRIORITY", 
    "absolute_import"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.BATTLE_MARKER_STATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE_STATE", 
    "BERSERKER_STATE", 
    "COMP7_AGGRESSIVE_DETECTION_STATE", 
    "COMP7_ALLY_SUPPORT_STATE", 
    "COMP7_AOE_HEAL_STATE", 
    "COMP7_AOE_INSPIRE_STATE", 
    "COMP7_ARTYLLERY_SUPPORT_STATE", 
    "COMP7_BERSERK_STATE", 
    "COMP7_CONCENTRATION_STATE", 
    "COMP7_FAST_RECHARGE_STATE", 
    "COMP7_HUNTER_STATE", 
    "COMP7_ILLUMINATION_FLARE_MARKER", 
    "COMP7_JUGGERNAUT_STATE", 
    "COMP7_MARCH_STATE", 
    "COMP7_POINT_RECON_STATE", 
    "COMP7_RISKY_ATTACK_HEAL_STATE", 
    "COMP7_RISKY_ATTACK_STATE", 
    "COMP7_SNIPER_STATE", 
    "COMP7_SURE_SHOT_STATE", 
    "CONFIRMED_STATE", 
    "DEBUFF_STATE", 
    "ENGINEER_STATE", 
    "FIRE_CIRCLE_STATE", 
    "FL_REGENERATION_KIT_STATE", 
    "HEALING_STATE", 
    "INSPIRED_STATE", 
    "INSPIRING_STATE", 
    "REPAIRING_STATE", 
    "SHOT_PASSION_STATE", 
    "STEALTH_STATE", 
    "STUN_STATE", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "THUNDER_STRIKE_STATE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineRespawnableVehicleMarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_hideVehicleMarker", 
    "start"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineVehicleMarkerPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineRespawnableVehicleMarkerPlugin._hideVehicleMarker

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineRespawnableVehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineRespawnableVehicleMarkerPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineRespawnableVehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineVehicleMarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getMarkerStatusPriority"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineVehicleMarkerPlugin._getMarkerStatusPriority

- Kind: method
- Signature: (self, markerState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineVehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 107, 
  "attribute_names": [
    "_VehicleMarkerPlugin__addMarkerToPool", 
    "_VehicleMarkerPlugin__callbackIDs", 
    "_VehicleMarkerPlugin__canUpdateStatus", 
    "_VehicleMarkerPlugin__checkInspireMarker", 
    "_VehicleMarkerPlugin__followingIgnoredTank", 
    "_VehicleMarkerPlugin__getVehicleMarkerPositionByVehicleID", 
    "_VehicleMarkerPlugin__handleCallback", 
    "_VehicleMarkerPlugin__hide", 
    "_VehicleMarkerPlugin__invalidateCurrentVehicle", 
    "_VehicleMarkerPlugin__isFPVVehicle", 
    "_VehicleMarkerPlugin__isStatusActive", 
    "_VehicleMarkerPlugin__isVehicleFocusAllowed", 
    "_VehicleMarkerPlugin__makeMarkerSticky", 
    "_VehicleMarkerPlugin__markerHitStates", 
    "_VehicleMarkerPlugin__onCameraChanged", 
    "_VehicleMarkerPlugin__onEquipmentComponentUpdated", 
    "_VehicleMarkerPlugin__onPlayerSpeaking", 
    "_VehicleMarkerPlugin__onRemoveCommandReceived", 
    "_VehicleMarkerPlugin__onSettingsChanged", 
    "_VehicleMarkerPlugin__onTeamChanged", 
    "_VehicleMarkerPlugin__onVehicleInFocus", 
    "_VehicleMarkerPlugin__onVehicleMarkerAdded", 
    "_VehicleMarkerPlugin__onVehicleMarkerRemoved", 
    "_VehicleMarkerPlugin__onVehicleModelChanged", 
    "_VehicleMarkerPlugin__removeMarkerCallback", 
    "_VehicleMarkerPlugin__removeMarkerCallbacks", 
    "_VehicleMarkerPlugin__setEntityName", 
    "_VehicleMarkerPlugin__setInFocusForPlayer", 
    "_VehicleMarkerPlugin__setupDynamic", 
    "_VehicleMarkerPlugin__showActionMarker", 
    "_VehicleMarkerPlugin__showDamageIcon", 
    "_VehicleMarkerPlugin__statusCompareFunction", 
    "_VehicleMarkerPlugin__stopActionMarker", 
    "_VehicleMarkerPlugin__targetedMarkerFromCppID", 
    "_VehicleMarkerPlugin__targetedTankMarkerID", 
    "_VehicleMarkerPlugin__updateDebuffMarker", 
    "_VehicleMarkerPlugin__updateFLRegenerationKitMarker", 
    "_VehicleMarkerPlugin__updateHealingMarker", 
    "_VehicleMarkerPlugin__updatePassiveEngineeringMarker", 
    "_VehicleMarkerPlugin__updateStealthRadarMarker", 
    "_addMarkerTimer", 
    "_clazz", 
    "_destroyVehicleMarker", 
    "_getActiveCommandTime", 
    "_getCullDistanceForVehicle", 
    "_getGuiPropsName", 
    "_getHitState", 
    "_getHitStateVO", 
    "_getImprovedRammingAnimationDamage", 
    "_getMarker2dType", 
    "_getMarkerFromTargetID", 
    "_getMarkerStatusPriority", 
    "_getMarkerSymbol", 
    "_getVehicleClassTag", 
    "_getVehicleDamageType", 
    "_getVehicleLevel", 
    "_getVehicleName", 
    "_hideVehicleMarker", 
    "_isSquadIndicatorEnabled", 
    "_markerTimers", 
    "_markers", 
    "_markersStates", 
    "_needsMarker", 
    "_onChatCommandTargetUpdate", 
    "_onReplyFeedbackReceived", 
    "_onSightPointerSpotted", 
    "_onVehicleFeedbackReceived", 
    "_onVehicleStateUpdated", 
    "_playerVehicleID", 
    "_removeMarkerTimer", 
    "_restoreMarker", 
    "_setHealthMarker", 
    "_setMarkerInitialState", 
    "_setMarkerRenderInfoWithArguments", 
    "_setVehicleInfo", 
    "_setVehicleInfoMarker", 
    "_setupHealth", 
    "_updateHealthMarker", 
    "_updateInspireMarker", 
    "_updateMarkerState", 
    "_updateMarkerTimer", 
    "_updateRepairingMarker", 
    "_updateStatusEffectTimer", 
    "_updateStatusMarkerState", 
    "_updateStunMarker", 
    "_updateVehicleHealth", 
    "addVehicleInfo", 
    "bwProto", 
    "getMarkerSubtype", 
    "getMarkerType", 
    "getTargetIDFromMarkerID", 
    "getVehicleMarker", 
    "getVehicleMarkerID", 
    "hideMarkerTimer", 
    "invalidateArenaInfo", 
    "invalidatePlayerStatus", 
    "invalidateVehiclesInfo", 
    "showMarkerTimer", 
    "start", 
    "stop", 
    "updateMarkerTimer", 
    "updateTargetDesignatorSpottedMarkerTimer", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__addMarkerToPool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__canUpdateStatus

- Kind: method
- Signature: (self, handle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__checkInspireMarker

- Kind: method
- Signature: (self, marker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__getVehicleMarkerPositionByVehicleID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__handleCallback

- Kind: method
- Signature: (self, markerID, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__hide

- Kind: method
- Signature: (self, handle, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__invalidateCurrentVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isFPVVehicle

- Kind: method
- Signature: (vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isStatusActive

- Kind: method
- Signature: (statusID, activeStatuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isVehicleFocusAllowed

- Kind: method
- Signature: (self, focusedMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__makeMarkerSticky

- Kind: method
- Signature: (self, targetID, setSticky, isOneShot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onEquipmentComponentUpdated

- Kind: method
- Signature: (self, _, vehicleID, equipmentInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onPlayerSpeaking

- Kind: method
- Signature: (self, accountDBID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onRemoveCommandReceived

- Kind: method
- Signature: (self, vehicleID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onTeamChanged

- Kind: method
- Signature: (self, teamID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleInFocus

- Kind: method
- Signature: (self, vehicleID, entityInFocusData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleMarkerAdded

- Kind: method
- Signature: (self, vProxy, vInfo, guiProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleMarkerRemoved

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleModelChanged

- Kind: method
- Signature: (self, markerID, matrixProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__removeMarkerCallback

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__removeMarkerCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setEntityName

- Kind: method
- Signature: (self, vInfo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setInFocusForPlayer

- Kind: method
- Signature: (self, oldTargetID, oldTargetType, newTargetID, newTargetType, isOneShot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setupDynamic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__showActionMarker

- Kind: method
- Signature: (self, handle, newAction, vehicleID, numberOfReplies, isTargetForPlayer, isPermanent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__statusCompareFunction

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__stopActionMarker

- Kind: method
- Signature: (self, markerID, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateDebuffMarker

- Kind: method
- Signature: (self, vehicleID, handle, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateFLRegenerationKitMarker

- Kind: method
- Signature: (self, vehicleID, handle, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateHealingMarker

- Kind: method
- Signature: (self, vehicleID, handle, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updatePassiveEngineeringMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateStealthRadarMarker

- Kind: method
- Signature: (self, vehicleID, handle, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._addMarkerTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._destroyVehicleMarker

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getActiveCommandTime

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getCullDistanceForVehicle

- Kind: method
- Signature: (self, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getGuiPropsName

- Kind: method
- Signature: (self, vInfo, guiProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getHitState

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getHitStateVO

- Kind: method
- Signature: (self, eventID, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getImprovedRammingAnimationDamage

- Kind: method
- Signature: (self, attackerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getMarker2dType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getMarkerFromTargetID

- Kind: method
- Signature: (self, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getMarkerStatusPriority

- Kind: method
- Signature: (self, markerState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getMarkerSymbol

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getVehicleClassTag

- Kind: method
- Signature: (self, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getVehicleDamageType

- Kind: method
- Signature: (self, attackerInfo, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getVehicleLevel

- Kind: method
- Signature: (self, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getVehicleName

- Kind: method
- Signature: (self, nameParts, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._hideVehicleMarker

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._needsMarker

- Kind: method
- Signature: (self, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._onChatCommandTargetUpdate

- Kind: method
- Signature: (self, _, chatCommandStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._onReplyFeedbackReceived

- Kind: method
- Signature: (self, targetID, replierID, markerType, oldReplyCount, newReplyCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._onSightPointerSpotted

- Kind: method
- Signature: (self, vehicleID, handle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._removeMarkerTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._restoreMarker

- Kind: method
- Signature: (self, marker, vProxy, vInfo, guiProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._setHealthMarker

- Kind: method
- Signature: (self, vehicleID, handle, newHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._setMarkerInitialState

- Kind: method
- Signature: (self, marker, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._setMarkerRenderInfoWithArguments

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._setVehicleInfo

- Kind: method
- Signature: (self, marker, vInfo, guiProps, nameParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._setVehicleInfoMarker

- Kind: method
- Signature: (self, vehicleID, handle, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._setupHealth

- Kind: method
- Signature: (self, marker, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateHealthMarker

- Kind: method
- Signature: (self, vehicleID, handle, newHealth, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateInspireMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateMarkerState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateMarkerTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateRepairingMarker

- Kind: method
- Signature: (self, vehicleID, handle, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateStatusEffectTimer

- Kind: method
- Signature: (self, handle, statusID, leftTime, animated)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateStatusMarkerState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateStunMarker

- Kind: method
- Signature: (self, vehicleID, handle, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateVehicleHealth

- Kind: method
- Signature: (self, vehicleID, handle, newHealth, aInfo, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.getMarkerSubtype

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.getMarkerType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.getTargetIDFromMarkerID

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.getVehicleMarker

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.getVehicleMarkerID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.hideMarkerTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.showMarkerTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.updateMarkerTimer

- Kind: method
- Signature: (self, handle, leftTime, animated, statusID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.updateTargetDesignatorSpottedMarkerTimer

- Kind: method
- Signature: (self, vehicleID, handle, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.BATTLE_MARKER_STATES — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineRespawnableVehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineRespawnableVehicleMarkerPlugin._hideVehicleMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineRespawnableVehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineRespawnableVehicleMarkerPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineRespawnableVehicleMarkerPlugin — INHERITS → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineVehicleMarkerPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineVehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineVehicleMarkerPlugin._getMarkerStatusPriority (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineVehicleMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__addMarkerToPool (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__canUpdateStatus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__checkInspireMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__getVehicleMarkerPositionByVehicleID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__handleCallback (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__hide (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__invalidateCurrentVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isFPVVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isStatusActive (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isVehicleFocusAllowed (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__makeMarkerSticky (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onCameraChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onEquipmentComponentUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onPlayerSpeaking (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onRemoveCommandReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onSettingsChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onTeamChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleInFocus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleMarkerAdded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleMarkerRemoved (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleModelChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__removeMarkerCallback (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__removeMarkerCallbacks (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setEntityName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setInFocusForPlayer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setupDynamic (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__showActionMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__statusCompareFunction (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__stopActionMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateDebuffMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateFLRegenerationKitMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateHealingMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updatePassiveEngineeringMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateStealthRadarMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._addMarkerTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._destroyVehicleMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getActiveCommandTime (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getCullDistanceForVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getGuiPropsName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getHitState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getHitStateVO (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getImprovedRammingAnimationDamage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getMarker2dType (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getMarkerFromTargetID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getMarkerStatusPriority (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getMarkerSymbol (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getVehicleClassTag (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getVehicleDamageType (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getVehicleLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getVehicleName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._hideVehicleMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._needsMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._onChatCommandTargetUpdate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._onReplyFeedbackReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._onSightPointerSpotted (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._onVehicleFeedbackReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._onVehicleStateUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._removeMarkerTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._restoreMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._setHealthMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._setMarkerInitialState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._setMarkerRenderInfoWithArguments (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._setVehicleInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._setVehicleInfoMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._setupHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateHealthMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateInspireMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateMarkerState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateMarkerTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateRepairingMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateStatusEffectTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateStatusMarkerState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateStunMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateVehicleHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.addVehicleInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.getMarkerSubtype (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.getMarkerType (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.getTargetIDFromMarkerID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.getVehicleMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.getVehicleMarkerID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.hideMarkerTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.invalidateArenaInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.invalidatePlayerStatus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.invalidateVehiclesInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.showMarkerTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.updateMarkerTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.updateTargetDesignatorSpottedMarkerTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.updateVehiclesInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:55Z | runtime_introspection | Read-only REPL inventory: 98 symbols and 99 relationships.
