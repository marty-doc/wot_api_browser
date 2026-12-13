# PlatoonTank runtime API

- Module: PlatoonTank
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:20Z
- Symbols: 318
- Resources: 0

## Runtime symbols

### PlatoonTank

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "AccountCommands", 
    "ClientSelectableCameraVehicle", 
    "ColliderTypes", 
    "EVENT_BUS_SCOPE", 
    "GAME", 
    "HangarVehicleAppearance", 
    "ICustomizationService", 
    "IHangarSpace", 
    "IPlatoonController", 
    "IS_DEVELOPMENT", 
    "ISettingsCore", 
    "ModelStates", 
    "PlatoonTank", 
    "PlatoonTankInfo", 
    "SeasonType", 
    "TYPE_CHECKING", 
    "_PlatoonTankAppearance", 
    "_logger", 
    "absolute_import", 
    "camouflages", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "logging", 
    "math", 
    "namedtuple", 
    "typing", 
    "vehicles"
  ]
}

### PlatoonTank.ClientSelectableCameraVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_ClientSelectableCameraVehicle__createFakeShadow", 
    "_ClientSelectableCameraVehicle__descriptorRequiresRecreate", 
    "_ClientSelectableCameraVehicle__isHighlightable", 
    "_ClientSelectableCameraVehicle__restoreTransform", 
    "_ClientSelectableCameraVehicle__setFakeShadowModelTransform", 
    "_ClientSelectableCameraVehicle__setVehicleModelTransformImpl", 
    "_ClientSelectableCameraVehicle__updateFakeShadowAccordingToAppearance", 
    "_addEdgeDetect", 
    "_createAppearance", 
    "_delEdgeDetect", 
    "_getModelHeight", 
    "_onVehicleLoaded", 
    "_onVehicleRefreshed", 
    "_resetVehicleModelTransform", 
    "_setVehicleModelTransform", 
    "appearance", 
    "isVehicleLoaded", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "prerequisites", 
    "recreateVehicle", 
    "removeVehicle", 
    "setSelectable", 
    "updateVehicleCustomization", 
    "updateVehicleDescriptor"
  ], 
  "bases": [
    "ClientSelectableCameraObject.ClientSelectableCameraObject"
  ]
}

### PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__createFakeShadow

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__descriptorRequiresRecreate

- Kind: method
- Signature: (self, desc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__isHighlightable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__restoreTransform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setFakeShadowModelTransform

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setVehicleModelTransformImpl

- Kind: method
- Signature: (self, targetPos, rotateYPR, shadowModelYOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__updateFakeShadowAccordingToAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ClientSelectableCameraVehicle._addEdgeDetect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ClientSelectableCameraVehicle._createAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ClientSelectableCameraVehicle._delEdgeDetect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ClientSelectableCameraVehicle._getModelHeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ClientSelectableCameraVehicle._onVehicleLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ClientSelectableCameraVehicle._onVehicleRefreshed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ClientSelectableCameraVehicle._resetVehicleModelTransform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ClientSelectableCameraVehicle._setVehicleModelTransform

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ClientSelectableCameraVehicle.appearance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ClientSelectableCameraVehicle.isVehicleLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ClientSelectableCameraVehicle.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ClientSelectableCameraVehicle.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ClientSelectableCameraVehicle.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ClientSelectableCameraVehicle.recreateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ClientSelectableCameraVehicle.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ClientSelectableCameraVehicle.setSelectable

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ClientSelectableCameraVehicle.updateVehicleCustomization

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ClientSelectableCameraVehicle.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ColliderTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DYNAMIC_COLLIDER", 
    "DYNAMIC_FLAG", 
    "HANGAR_FLAG", 
    "HANGAR_PLAYER_VEHICLE_COLLIDER", 
    "HANGAR_VEHICLE_COLLIDER", 
    "PLATOON_VEHICLE_COLLIDER", 
    "PLAYER_FLAG", 
    "PLAYER_VEHICLE_COLLIDER", 
    "TANK_FLAG", 
    "VEHICLE_COLLIDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### PlatoonTank.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### PlatoonTank.GAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### PlatoonTank.HangarVehicleAppearance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 101, 
  "attribute_names": [
    "_HangarVehicleAppearance__ROOT_NODE_NAME", 
    "_HangarVehicleAppearance__applyAttachmentsVisibility", 
    "_HangarVehicleAppearance__applyCustomization", 
    "_HangarVehicleAppearance__applyToAnchorLocation", 
    "_HangarVehicleAppearance__assembleModel", 
    "_HangarVehicleAppearance__clearCustomLogicComponents", 
    "_HangarVehicleAppearance__correctTurretYaw", 
    "_HangarVehicleAppearance__doFinalSetup", 
    "_HangarVehicleAppearance__fireResourcesLoadedEvent", 
    "_HangarVehicleAppearance__getAnchorHelper", 
    "_HangarVehicleAppearance__getAnchorHelperById", 
    "_HangarVehicleAppearance__getAttachedPartIdx", 
    "_HangarVehicleAppearance__getDecalCorners", 
    "_HangarVehicleAppearance__getEmblemAnchorHelper", 
    "_HangarVehicleAppearance__getGunNode", 
    "_HangarVehicleAppearance__getHullCentralPoint", 
    "_HangarVehicleAppearance__getStyleProgressionOutfitData", 
    "_HangarVehicleAppearance__getTurretYawForAnchor", 
    "_HangarVehicleAppearance__handleAttachmentsUpdated", 
    "_HangarVehicleAppearance__handleEntityUpdated", 
    "_HangarVehicleAppearance__initAnchorsHelpers", 
    "_HangarVehicleAppearance__initAnchorsParams", 
    "_HangarVehicleAppearance__onAnimatorsLoaded", 
    "_HangarVehicleAppearance__onAttachmentLoaded", 
    "_HangarVehicleAppearance__onClanDBIDRetrieved", 
    "_HangarVehicleAppearance__onItemsCacheSyncCompleted", 
    "_HangarVehicleAppearance__onResourcesLoaded", 
    "_HangarVehicleAppearance__onSettingsChanged", 
    "_HangarVehicleAppearance__onVehicleChanged", 
    "_HangarVehicleAppearance__reload", 
    "_HangarVehicleAppearance__reloadShadowManagerTarget", 
    "_HangarVehicleAppearance__setGunMatrix", 
    "_HangarVehicleAppearance__setupModel", 
    "_HangarVehicleAppearance__startBuild", 
    "_HangarVehicleAppearance__updateAnchorHelperWithId", 
    "_HangarVehicleAppearance__updateAnchorsParams", 
    "_HangarVehicleAppearance__updateCamouflage", 
    "_HangarVehicleAppearance__updateCustomLogicComponents", 
    "_HangarVehicleAppearance__updateDecals", 
    "_HangarVehicleAppearance__updatePaint", 
    "_HangarVehicleAppearance__updateProjectionDecals", 
    "_HangarVehicleAppearance__updateStyleProgression", 
    "_cameraPartsIdx", 
    "_connectCollider", 
    "_getActiveOutfit", 
    "_getColliderType", 
    "_getGunPitch", 
    "_getThisVehicleDossierInsigniaRank", 
    "_getTurretYaw", 
    "_initDirtComponent", 
    "_recreateLinks", 
    "_reloadColliderType", 
    "_requestClanDBIDForStickers", 
    "_reset", 
    "attachments", 
    "collisions", 
    "compoundModel", 
    "computeFullVehicleLength", 
    "computeVehicleHeight", 
    "computeVehicleLength", 
    "customizationService", 
    "destroy", 
    "fakeShadowDefinedInHullTexture", 
    "fashion", 
    "fashions", 
    "filter", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getGunPitch", 
    "getVehicleCentralPoint", 
    "id", 
    "isCompositionReady", 
    "isDestroyed", 
    "isLoaded", 
    "isReady", 
    "itemsCache", 
    "itemsFactory", 
    "loadState", 
    "modelsSetParams", 
    "onActivate", 
    "outfit", 
    "recreate", 
    "recreateRequired", 
    "refresh", 
    "remove", 
    "rotateGunForAngle", 
    "rotateGunToDefault", 
    "rotateTurretForAnchor", 
    "setCompositionReady", 
    "settingsCore", 
    "slotPrefabs", 
    "turretAndGunAngles", 
    "typeDescriptor", 
    "updateAnchorsParams", 
    "updateAttachments", 
    "updateCustomization", 
    "vehicleState", 
    "vehicleStickers"
  ], 
  "bases": [
    "cgf_client_common.prefab_loader.PrefabLoader"
  ]
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__applyAttachmentsVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__applyCustomization

- Kind: method
- Signature: (self, outfit, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__applyToAnchorLocation

- Kind: method
- Signature: (self, anchorLocation, transform)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__assembleModel

- Kind: method
- Signature: (self, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__clearCustomLogicComponents

- Kind: method
- Signature: (self, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__correctTurretYaw

- Kind: method
- Signature: (self, anchorHelper, defaultYaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__doFinalSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__fireResourcesLoadedEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelper

- Kind: method
- Signature: (self, anchor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelperById

- Kind: method
- Signature: (self, anchorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getAttachedPartIdx

- Kind: method
- Signature: (self, position, normal, tankPartIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getDecalCorners

- Kind: method
- Signature: (self, position, direction, up, slotDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getEmblemAnchorHelper

- Kind: method
- Signature: (self, anchor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getGunNode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getHullCentralPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getStyleProgressionOutfitData

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getTurretYawForAnchor

- Kind: method
- Signature: (self, anchorId, defaultYaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__handleAttachmentsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__handleEntityUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsHelpers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onAnimatorsLoaded

- Kind: method
- Signature: (self, buildInd, outfit, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onAttachmentLoaded

- Kind: method
- Signature: (self, attachment, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onClanDBIDRetrieved

- Kind: method
- Signature: (self, _, clanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onItemsCacheSyncCompleted

- Kind: method
- Signature: (self, updateReason, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onResourcesLoaded

- Kind: method
- Signature: (self, buildInd, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__reload

- Kind: method
- Signature: (self, vDesc, vState, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__reloadShadowManagerTarget

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__setGunMatrix

- Kind: method
- Signature: (self, gunMatrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__setupModel

- Kind: method
- Signature: (self, buildIdx, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__startBuild

- Kind: method
- Signature: (self, vDesc, vState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorHelperWithId

- Kind: method
- Signature: (self, anchorId, newAnchorHelper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorsParams

- Kind: method
- Signature: (self, tankPartsToUpdate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateCamouflage

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateCustomLogicComponents

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateDecals

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updatePaint

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateProjectionDecals

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateStyleProgression

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._cameraPartsIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._connectCollider

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._getActiveOutfit

- Kind: method
- Signature: (self, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._getColliderType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._getGunPitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._getThisVehicleDossierInsigniaRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._getTurretYaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._initDirtComponent

- Kind: method
- Signature: (self, dirtComponent, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._recreateLinks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._reloadColliderType

- Kind: method
- Signature: (self, state, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._requestClanDBIDForStickers

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance._reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.attachments

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.collisions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.compoundModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.computeFullVehicleLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.computeVehicleHeight

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.computeVehicleLength

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.fakeShadowDefinedInHullTexture

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.fashion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.fashions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.getCentralPointForArea

- Kind: method
- Signature: (self, areaIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.getGunPitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.getVehicleCentralPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.isCompositionReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.isDestroyed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.isLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.loadState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.modelsSetParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.onActivate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.outfit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.recreate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.recreateRequired

- Kind: method
- Signature: (self, newOutfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.refresh

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.remove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.rotateGunForAngle

- Kind: method
- Signature: (self, gunPitchAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.rotateGunToDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.rotateTurretForAnchor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.setCompositionReady

- Kind: method
- Signature: (self, ready)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.slotPrefabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.typeDescriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.updateAnchorsParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.updateAttachments

- Kind: method
- Signature: (self, prevAttachments)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.updateCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.vehicleState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.HangarVehicleAppearance.vehicleStickers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

### PlatoonTank.ICustomizationService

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

### PlatoonTank.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ICustomizationService"
}

### PlatoonTank.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### PlatoonTank.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### PlatoonTank.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.IPlatoonController"
}

### PlatoonTank.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### PlatoonTank.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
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

### PlatoonTank.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ISettingsCore"
}

### PlatoonTank.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ISettingsCore"
}

### PlatoonTank.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ISettingsCore"
}

### PlatoonTank.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ISettingsCore"
}

### PlatoonTank.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ISettingsCore"
}

### PlatoonTank.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ISettingsCore"
}

### PlatoonTank.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ISettingsCore"
}

### PlatoonTank.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ISettingsCore"
}

### PlatoonTank.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ISettingsCore"
}

### PlatoonTank.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ISettingsCore"
}

### PlatoonTank.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.ISettingsCore"
}

### PlatoonTank.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.ISettingsCore"
}

### PlatoonTank.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ISettingsCore"
}

### PlatoonTank.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.ISettingsCore"
}

### PlatoonTank.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ISettingsCore"
}

### PlatoonTank.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ISettingsCore"
}

### PlatoonTank.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ISettingsCore"
}

### PlatoonTank.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.ISettingsCore"
}

### PlatoonTank.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ISettingsCore"
}

### PlatoonTank.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.ISettingsCore"
}

### PlatoonTank.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.ISettingsCore"
}

### PlatoonTank.ModelStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DESTROYED", 
    "EXPLODED", 
    "UNDAMAGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### PlatoonTank.PlatoonTank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_PlatoonTank__getVehicleDescriptorByIntCD", 
    "_PlatoonTank__onPlatoonTankRemove", 
    "_createAppearance", 
    "_hangarSpace", 
    "_onVehicleDestroy", 
    "_onVehicleLoaded", 
    "_platoonCtrl", 
    "_setVisible", 
    "_settingsCore", 
    "_updatePlatoonTank", 
    "getStFrags", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "recreateVehicle", 
    "setEnable"
  ], 
  "bases": [
    "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
  ]
}

### PlatoonTank.PlatoonTank._PlatoonTank__getVehicleDescriptorByIntCD

- Kind: method
- Signature: (vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.PlatoonTank"
}

### PlatoonTank.PlatoonTank._PlatoonTank__onPlatoonTankRemove

- Kind: method
- Signature: (self, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.PlatoonTank"
}

### PlatoonTank.PlatoonTank._createAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.PlatoonTank"
}

### PlatoonTank.PlatoonTank._onVehicleDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.PlatoonTank"
}

### PlatoonTank.PlatoonTank._onVehicleLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.PlatoonTank"
}

### PlatoonTank.PlatoonTank._setVisible

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.PlatoonTank"
}

### PlatoonTank.PlatoonTank._updatePlatoonTank

- Kind: method
- Signature: (self, updatedTankInfoDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.PlatoonTank"
}

### PlatoonTank.PlatoonTank.getStFrags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.PlatoonTank"
}

### PlatoonTank.PlatoonTank.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.PlatoonTank"
}

### PlatoonTank.PlatoonTank.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.PlatoonTank"
}

### PlatoonTank.PlatoonTank.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.PlatoonTank"
}

### PlatoonTank.PlatoonTank.recreateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.PlatoonTank"
}

### PlatoonTank.PlatoonTank.setEnable

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.PlatoonTank"
}

### PlatoonTank.PlatoonTankInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PlatoonTankInfo(canDisplayModel, vehCompDescr, vehOutfitCD, seasonType, marksOnGun, clanDBID, playerName, stFrags)

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "canDisplayModel", 
    "clanDBID", 
    "marksOnGun", 
    "playerName", 
    "seasonType", 
    "stFrags", 
    "vehCompDescr", 
    "vehOutfitCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### PlatoonTank.PlatoonTankInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.PlatoonTankInfo"
}

### PlatoonTank.PlatoonTankInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PlatoonTankInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "PlatoonTank.PlatoonTankInfo"
}

### PlatoonTank.PlatoonTankInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PlatoonTankInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "PlatoonTank.PlatoonTankInfo"
}

### PlatoonTank.PlatoonTankInfo.canDisplayModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.PlatoonTankInfo"
}

### PlatoonTank.PlatoonTankInfo.clanDBID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.PlatoonTankInfo"
}

### PlatoonTank.PlatoonTankInfo.marksOnGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.PlatoonTankInfo"
}

### PlatoonTank.PlatoonTankInfo.playerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.PlatoonTankInfo"
}

### PlatoonTank.PlatoonTankInfo.seasonType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.PlatoonTankInfo"
}

### PlatoonTank.PlatoonTankInfo.stFrags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.PlatoonTankInfo"
}

### PlatoonTank.PlatoonTankInfo.vehCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.PlatoonTankInfo"
}

### PlatoonTank.PlatoonTankInfo.vehOutfitCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.PlatoonTankInfo"
}

### PlatoonTank.SeasonType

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

### PlatoonTank.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank.SeasonType"
}

### PlatoonTank.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### PlatoonTank._PlatoonTankAppearance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_c11nService", 
    "_getActiveOutfit", 
    "_getColliderType", 
    "_getGunPitch", 
    "_getThisVehicleDossierInsigniaRank", 
    "_getTurretYaw", 
    "_reloadColliderType", 
    "_requestClanDBIDForStickers", 
    "updateTankInfo"
  ], 
  "bases": [
    "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
  ]
}

### PlatoonTank._PlatoonTankAppearance._getActiveOutfit

- Kind: method
- Signature: (self, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank._PlatoonTankAppearance"
}

### PlatoonTank._PlatoonTankAppearance._getColliderType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank._PlatoonTankAppearance"
}

### PlatoonTank._PlatoonTankAppearance._getGunPitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank._PlatoonTankAppearance"
}

### PlatoonTank._PlatoonTankAppearance._getThisVehicleDossierInsigniaRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank._PlatoonTankAppearance"
}

### PlatoonTank._PlatoonTankAppearance._getTurretYaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank._PlatoonTankAppearance"
}

### PlatoonTank._PlatoonTankAppearance._reloadColliderType

- Kind: method
- Signature: (self, state, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank._PlatoonTankAppearance"
}

### PlatoonTank._PlatoonTankAppearance._requestClanDBIDForStickers

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank._PlatoonTankAppearance"
}

### PlatoonTank._PlatoonTankAppearance.updateTankInfo

- Kind: method
- Signature: (self, tankInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PlatoonTank._PlatoonTankAppearance"
}

### PlatoonTank._logger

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

### PlatoonTank.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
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

- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_METHOD → PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__createFakeShadow (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_METHOD → PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__descriptorRequiresRecreate (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_METHOD → PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__isHighlightable (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_METHOD → PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__restoreTransform (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_METHOD → PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setFakeShadowModelTransform (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_METHOD → PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setVehicleModelTransformImpl (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_METHOD → PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__updateFakeShadowAccordingToAppearance (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_METHOD → PlatoonTank.ClientSelectableCameraVehicle._addEdgeDetect (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_METHOD → PlatoonTank.ClientSelectableCameraVehicle._createAppearance (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_METHOD → PlatoonTank.ClientSelectableCameraVehicle._delEdgeDetect (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_METHOD → PlatoonTank.ClientSelectableCameraVehicle._getModelHeight (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_METHOD → PlatoonTank.ClientSelectableCameraVehicle._onVehicleLoaded (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_METHOD → PlatoonTank.ClientSelectableCameraVehicle._onVehicleRefreshed (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_METHOD → PlatoonTank.ClientSelectableCameraVehicle._resetVehicleModelTransform (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_METHOD → PlatoonTank.ClientSelectableCameraVehicle._setVehicleModelTransform (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_METHOD → PlatoonTank.ClientSelectableCameraVehicle.onEnterWorld (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_METHOD → PlatoonTank.ClientSelectableCameraVehicle.onLeaveWorld (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_METHOD → PlatoonTank.ClientSelectableCameraVehicle.prerequisites (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_METHOD → PlatoonTank.ClientSelectableCameraVehicle.recreateVehicle (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_METHOD → PlatoonTank.ClientSelectableCameraVehicle.removeVehicle (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_METHOD → PlatoonTank.ClientSelectableCameraVehicle.setSelectable (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_METHOD → PlatoonTank.ClientSelectableCameraVehicle.updateVehicleCustomization (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_METHOD → PlatoonTank.ClientSelectableCameraVehicle.updateVehicleDescriptor (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_PROPERTY → PlatoonTank.ClientSelectableCameraVehicle.appearance (Runtime property descriptor)
- PlatoonTank.ClientSelectableCameraVehicle — DECLARES_PROPERTY → PlatoonTank.ClientSelectableCameraVehicle.isVehicleLoaded (Runtime property descriptor)
- PlatoonTank.ClientSelectableCameraVehicle — INHERITS → ClientSelectableCameraObject.ClientSelectableCameraObject (Runtime class __bases__)
- PlatoonTank.ColliderTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- PlatoonTank.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- PlatoonTank.GAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__applyAttachmentsVisibility (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__applyCustomization (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__applyToAnchorLocation (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__assembleModel (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__clearCustomLogicComponents (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__correctTurretYaw (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__doFinalSetup (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__fireResourcesLoadedEvent (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelper (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelperById (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getAttachedPartIdx (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getDecalCorners (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getEmblemAnchorHelper (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getGunNode (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getHullCentralPoint (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getStyleProgressionOutfitData (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getTurretYawForAnchor (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__handleAttachmentsUpdated (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__handleEntityUpdated (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsHelpers (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsParams (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onAnimatorsLoaded (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onAttachmentLoaded (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onClanDBIDRetrieved (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onItemsCacheSyncCompleted (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onResourcesLoaded (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onSettingsChanged (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onVehicleChanged (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__reload (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__reloadShadowManagerTarget (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__setGunMatrix (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__setupModel (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__startBuild (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorHelperWithId (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorsParams (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateCamouflage (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateCustomLogicComponents (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateDecals (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updatePaint (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateProjectionDecals (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateStyleProgression (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._connectCollider (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._getActiveOutfit (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._getColliderType (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._getGunPitch (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._getThisVehicleDossierInsigniaRank (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._getTurretYaw (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._initDirtComponent (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._recreateLinks (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._reloadColliderType (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._requestClanDBIDForStickers (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance._reset (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance.computeFullVehicleLength (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance.computeVehicleHeight (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance.computeVehicleLength (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance.destroy (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance.getAnchorParams (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance.getCentralPointForArea (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance.getGunPitch (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance.getVehicleCentralPoint (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance.isLoaded (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance.isReady (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance.onActivate (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance.recreate (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance.recreateRequired (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance.refresh (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance.remove (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance.rotateGunForAngle (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance.rotateGunToDefault (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance.rotateTurretForAnchor (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance.setCompositionReady (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance.updateAnchorsParams (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance.updateAttachments (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_METHOD → PlatoonTank.HangarVehicleAppearance.updateCustomization (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance — DECLARES_PROPERTY → PlatoonTank.HangarVehicleAppearance._cameraPartsIdx (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance — DECLARES_PROPERTY → PlatoonTank.HangarVehicleAppearance.attachments (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance — DECLARES_PROPERTY → PlatoonTank.HangarVehicleAppearance.collisions (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance — DECLARES_PROPERTY → PlatoonTank.HangarVehicleAppearance.compoundModel (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance — DECLARES_PROPERTY → PlatoonTank.HangarVehicleAppearance.fakeShadowDefinedInHullTexture (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance — DECLARES_PROPERTY → PlatoonTank.HangarVehicleAppearance.fashion (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance — DECLARES_PROPERTY → PlatoonTank.HangarVehicleAppearance.fashions (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance — DECLARES_PROPERTY → PlatoonTank.HangarVehicleAppearance.filter (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance — DECLARES_PROPERTY → PlatoonTank.HangarVehicleAppearance.id (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance — DECLARES_PROPERTY → PlatoonTank.HangarVehicleAppearance.isCompositionReady (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance — DECLARES_PROPERTY → PlatoonTank.HangarVehicleAppearance.isDestroyed (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance — DECLARES_PROPERTY → PlatoonTank.HangarVehicleAppearance.loadState (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance — DECLARES_PROPERTY → PlatoonTank.HangarVehicleAppearance.modelsSetParams (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance — DECLARES_PROPERTY → PlatoonTank.HangarVehicleAppearance.outfit (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance — DECLARES_PROPERTY → PlatoonTank.HangarVehicleAppearance.slotPrefabs (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance — DECLARES_PROPERTY → PlatoonTank.HangarVehicleAppearance.typeDescriptor (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance — DECLARES_PROPERTY → PlatoonTank.HangarVehicleAppearance.vehicleState (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance — DECLARES_PROPERTY → PlatoonTank.HangarVehicleAppearance.vehicleStickers (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance — INHERITS → cgf_client_common.prefab_loader.PrefabLoader (Runtime class __bases__)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.buyItems (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.closeCustomization (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.createCtx (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.destroyCtx (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.fini (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.getAnchorParams (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.getCamouflages (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.getCtx (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.getHightlighter (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.getItemByCD (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.getItemByID (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.getItems (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.getPaints (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.getSelectionMode (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.getStyles (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.highlightRegions (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.init (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.isRegionSelected (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.resetHighlighting (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.selectRegions (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.sellItem (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.setDOFenabled (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.setDOFparams (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.showCustomization (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.startHighlighter (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.stopHighlighter (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_METHOD → PlatoonTank.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- PlatoonTank.ICustomizationService — DECLARES_PROPERTY → PlatoonTank.ICustomizationService.isOver3dScene (Runtime property descriptor)
- PlatoonTank.ICustomizationService — DECLARES_PROPERTY → PlatoonTank.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- PlatoonTank.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- PlatoonTank.IHangarSpace — DECLARES_METHOD → PlatoonTank.IHangarSpace.destroy (Runtime class dictionary)
- PlatoonTank.IHangarSpace — DECLARES_METHOD → PlatoonTank.IHangarSpace.getAnchorParams (Runtime class dictionary)
- PlatoonTank.IHangarSpace — DECLARES_METHOD → PlatoonTank.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- PlatoonTank.IHangarSpace — DECLARES_METHOD → PlatoonTank.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- PlatoonTank.IHangarSpace — DECLARES_METHOD → PlatoonTank.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- PlatoonTank.IHangarSpace — DECLARES_METHOD → PlatoonTank.IHangarSpace.init (Runtime class dictionary)
- PlatoonTank.IHangarSpace — DECLARES_METHOD → PlatoonTank.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- PlatoonTank.IHangarSpace — DECLARES_METHOD → PlatoonTank.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- PlatoonTank.IHangarSpace — DECLARES_METHOD → PlatoonTank.IHangarSpace.refreshSpace (Runtime class dictionary)
- PlatoonTank.IHangarSpace — DECLARES_METHOD → PlatoonTank.IHangarSpace.removeVehicle (Runtime class dictionary)
- PlatoonTank.IHangarSpace — DECLARES_METHOD → PlatoonTank.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- PlatoonTank.IHangarSpace — DECLARES_METHOD → PlatoonTank.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- PlatoonTank.IHangarSpace — DECLARES_METHOD → PlatoonTank.IHangarSpace.spaceLoading (Runtime class dictionary)
- PlatoonTank.IHangarSpace — DECLARES_METHOD → PlatoonTank.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- PlatoonTank.IHangarSpace — DECLARES_METHOD → PlatoonTank.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- PlatoonTank.IHangarSpace — DECLARES_METHOD → PlatoonTank.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- PlatoonTank.IHangarSpace — DECLARES_METHOD → PlatoonTank.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- PlatoonTank.IHangarSpace — DECLARES_METHOD → PlatoonTank.IHangarSpace.updateVehicle (Runtime class dictionary)
- PlatoonTank.IHangarSpace — DECLARES_METHOD → PlatoonTank.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- PlatoonTank.IHangarSpace — DECLARES_METHOD → PlatoonTank.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- PlatoonTank.IHangarSpace — DECLARES_PROPERTY → PlatoonTank.IHangarSpace.inited (Runtime property descriptor)
- PlatoonTank.IHangarSpace — DECLARES_PROPERTY → PlatoonTank.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- PlatoonTank.IHangarSpace — DECLARES_PROPERTY → PlatoonTank.IHangarSpace.isModelLoaded (Runtime property descriptor)
- PlatoonTank.IHangarSpace — DECLARES_PROPERTY → PlatoonTank.IHangarSpace.isPremium (Runtime property descriptor)
- PlatoonTank.IHangarSpace — DECLARES_PROPERTY → PlatoonTank.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- PlatoonTank.IHangarSpace — DECLARES_PROPERTY → PlatoonTank.IHangarSpace.space (Runtime property descriptor)
- PlatoonTank.IHangarSpace — DECLARES_PROPERTY → PlatoonTank.IHangarSpace.spaceID (Runtime property descriptor)
- PlatoonTank.IHangarSpace — DECLARES_PROPERTY → PlatoonTank.IHangarSpace.spaceInited (Runtime property descriptor)
- PlatoonTank.IHangarSpace — DECLARES_PROPERTY → PlatoonTank.IHangarSpace.spacePath (Runtime property descriptor)
- PlatoonTank.IHangarSpace — DECLARES_PROPERTY → PlatoonTank.IHangarSpace.videoCameraController (Runtime property descriptor)
- PlatoonTank.IHangarSpace — DECLARES_PROPERTY → PlatoonTank.IHangarSpace.visibilityMask (Runtime property descriptor)
- PlatoonTank.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.canStartSearch (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.cancelSearch (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.createPlatoon (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.destroyUI (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.getChannelController (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.getFunctionalState (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.getPermissions (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.getPopoverParams (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.getPrbEntity (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.getQueueType (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.getSquadManStates (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.isInCoolDown (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.isInPlatoon (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.isInQueue (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.isInSearch (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.leavePlatoon (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.setPopoverParams (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.startSearch (Runtime class dictionary)
- PlatoonTank.IPlatoonController — DECLARES_METHOD → PlatoonTank.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- PlatoonTank.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- PlatoonTank.ISettingsCore — DECLARES_METHOD → PlatoonTank.ISettingsCore.applySetting (Runtime class dictionary)
- PlatoonTank.ISettingsCore — DECLARES_METHOD → PlatoonTank.ISettingsCore.applySettings (Runtime class dictionary)
- PlatoonTank.ISettingsCore — DECLARES_METHOD → PlatoonTank.ISettingsCore.applyStorages (Runtime class dictionary)
- PlatoonTank.ISettingsCore — DECLARES_METHOD → PlatoonTank.ISettingsCore.clear (Runtime class dictionary)
- PlatoonTank.ISettingsCore — DECLARES_METHOD → PlatoonTank.ISettingsCore.clearStorages (Runtime class dictionary)
- PlatoonTank.ISettingsCore — DECLARES_METHOD → PlatoonTank.ISettingsCore.confirmChanges (Runtime class dictionary)
- PlatoonTank.ISettingsCore — DECLARES_METHOD → PlatoonTank.ISettingsCore.fini (Runtime class dictionary)
- PlatoonTank.ISettingsCore — DECLARES_METHOD → PlatoonTank.ISettingsCore.getApplyMethod (Runtime class dictionary)
- PlatoonTank.ISettingsCore — DECLARES_METHOD → PlatoonTank.ISettingsCore.getSetting (Runtime class dictionary)
- PlatoonTank.ISettingsCore — DECLARES_METHOD → PlatoonTank.ISettingsCore.init (Runtime class dictionary)
- PlatoonTank.ISettingsCore — DECLARES_METHOD → PlatoonTank.ISettingsCore.isSettingChanged (Runtime class dictionary)
- PlatoonTank.ISettingsCore — DECLARES_METHOD → PlatoonTank.ISettingsCore.packSettings (Runtime class dictionary)
- PlatoonTank.ISettingsCore — DECLARES_METHOD → PlatoonTank.ISettingsCore.previewSetting (Runtime class dictionary)
- PlatoonTank.ISettingsCore — DECLARES_METHOD → PlatoonTank.ISettingsCore.revertSettings (Runtime class dictionary)
- PlatoonTank.ISettingsCore — DECLARES_METHOD → PlatoonTank.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- PlatoonTank.ISettingsCore — DECLARES_METHOD → PlatoonTank.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- PlatoonTank.ISettingsCore — DECLARES_PROPERTY → PlatoonTank.ISettingsCore.interfaceScale (Runtime property descriptor)
- PlatoonTank.ISettingsCore — DECLARES_PROPERTY → PlatoonTank.ISettingsCore.isReady (Runtime property descriptor)
- PlatoonTank.ISettingsCore — DECLARES_PROPERTY → PlatoonTank.ISettingsCore.options (Runtime property descriptor)
- PlatoonTank.ISettingsCore — DECLARES_PROPERTY → PlatoonTank.ISettingsCore.serverSettings (Runtime property descriptor)
- PlatoonTank.ISettingsCore — DECLARES_PROPERTY → PlatoonTank.ISettingsCore.storages (Runtime property descriptor)
- PlatoonTank.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- PlatoonTank.ModelStates — INHERITS → __builtin__.object (Runtime class __bases__)
- PlatoonTank.PlatoonTankInfo — DECLARES_METHOD → PlatoonTank.PlatoonTankInfo._asdict (Runtime class dictionary)
- PlatoonTank.PlatoonTankInfo — DECLARES_METHOD → PlatoonTank.PlatoonTankInfo._make (Runtime class dictionary)
- PlatoonTank.PlatoonTankInfo — DECLARES_METHOD → PlatoonTank.PlatoonTankInfo._replace (Runtime class dictionary)
- PlatoonTank.PlatoonTankInfo — DECLARES_PROPERTY → PlatoonTank.PlatoonTankInfo.canDisplayModel (Runtime property descriptor)
- PlatoonTank.PlatoonTankInfo — DECLARES_PROPERTY → PlatoonTank.PlatoonTankInfo.clanDBID (Runtime property descriptor)
- PlatoonTank.PlatoonTankInfo — DECLARES_PROPERTY → PlatoonTank.PlatoonTankInfo.marksOnGun (Runtime property descriptor)
- PlatoonTank.PlatoonTankInfo — DECLARES_PROPERTY → PlatoonTank.PlatoonTankInfo.playerName (Runtime property descriptor)
- PlatoonTank.PlatoonTankInfo — DECLARES_PROPERTY → PlatoonTank.PlatoonTankInfo.seasonType (Runtime property descriptor)
- PlatoonTank.PlatoonTankInfo — DECLARES_PROPERTY → PlatoonTank.PlatoonTankInfo.stFrags (Runtime property descriptor)
- PlatoonTank.PlatoonTankInfo — DECLARES_PROPERTY → PlatoonTank.PlatoonTankInfo.vehCompDescr (Runtime property descriptor)
- PlatoonTank.PlatoonTankInfo — DECLARES_PROPERTY → PlatoonTank.PlatoonTankInfo.vehOutfitCD (Runtime property descriptor)
- PlatoonTank.PlatoonTankInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- PlatoonTank.PlatoonTank — DECLARES_METHOD → PlatoonTank.PlatoonTank._PlatoonTank__getVehicleDescriptorByIntCD (Runtime class dictionary)
- PlatoonTank.PlatoonTank — DECLARES_METHOD → PlatoonTank.PlatoonTank._PlatoonTank__onPlatoonTankRemove (Runtime class dictionary)
- PlatoonTank.PlatoonTank — DECLARES_METHOD → PlatoonTank.PlatoonTank._createAppearance (Runtime class dictionary)
- PlatoonTank.PlatoonTank — DECLARES_METHOD → PlatoonTank.PlatoonTank._onVehicleDestroy (Runtime class dictionary)
- PlatoonTank.PlatoonTank — DECLARES_METHOD → PlatoonTank.PlatoonTank._onVehicleLoaded (Runtime class dictionary)
- PlatoonTank.PlatoonTank — DECLARES_METHOD → PlatoonTank.PlatoonTank._setVisible (Runtime class dictionary)
- PlatoonTank.PlatoonTank — DECLARES_METHOD → PlatoonTank.PlatoonTank._updatePlatoonTank (Runtime class dictionary)
- PlatoonTank.PlatoonTank — DECLARES_METHOD → PlatoonTank.PlatoonTank.getStFrags (Runtime class dictionary)
- PlatoonTank.PlatoonTank — DECLARES_METHOD → PlatoonTank.PlatoonTank.onEnterWorld (Runtime class dictionary)
- PlatoonTank.PlatoonTank — DECLARES_METHOD → PlatoonTank.PlatoonTank.onLeaveWorld (Runtime class dictionary)
- PlatoonTank.PlatoonTank — DECLARES_METHOD → PlatoonTank.PlatoonTank.onMouseClick (Runtime class dictionary)
- PlatoonTank.PlatoonTank — DECLARES_METHOD → PlatoonTank.PlatoonTank.recreateVehicle (Runtime class dictionary)
- PlatoonTank.PlatoonTank — DECLARES_METHOD → PlatoonTank.PlatoonTank.setEnable (Runtime class dictionary)
- PlatoonTank.PlatoonTank — INHERITS → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle (Runtime class __bases__)
- PlatoonTank.SeasonType — DECLARES_METHOD → PlatoonTank.SeasonType.fromArenaKind (Runtime class dictionary)
- PlatoonTank.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- PlatoonTank._PlatoonTankAppearance — DECLARES_METHOD → PlatoonTank._PlatoonTankAppearance._getActiveOutfit (Runtime class dictionary)
- PlatoonTank._PlatoonTankAppearance — DECLARES_METHOD → PlatoonTank._PlatoonTankAppearance._getColliderType (Runtime class dictionary)
- PlatoonTank._PlatoonTankAppearance — DECLARES_METHOD → PlatoonTank._PlatoonTankAppearance._getGunPitch (Runtime class dictionary)
- PlatoonTank._PlatoonTankAppearance — DECLARES_METHOD → PlatoonTank._PlatoonTankAppearance._getThisVehicleDossierInsigniaRank (Runtime class dictionary)
- PlatoonTank._PlatoonTankAppearance — DECLARES_METHOD → PlatoonTank._PlatoonTankAppearance._getTurretYaw (Runtime class dictionary)
- PlatoonTank._PlatoonTankAppearance — DECLARES_METHOD → PlatoonTank._PlatoonTankAppearance._reloadColliderType (Runtime class dictionary)
- PlatoonTank._PlatoonTankAppearance — DECLARES_METHOD → PlatoonTank._PlatoonTankAppearance._requestClanDBIDForStickers (Runtime class dictionary)
- PlatoonTank._PlatoonTankAppearance — DECLARES_METHOD → PlatoonTank._PlatoonTankAppearance.updateTankInfo (Runtime class dictionary)
- PlatoonTank._PlatoonTankAppearance — INHERITS → gui.hangar_vehicle_appearance.HangarVehicleAppearance (Runtime class __bases__)
- PlatoonTank — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- PlatoonTank — IMPORTS → AccountCommands (Runtime module namespace reference)
- PlatoonTank — IMPORTS → gui.shared.events (Runtime module namespace reference)
- PlatoonTank — IMPORTS → helpers.dependency (Runtime module namespace reference)
- PlatoonTank — IMPORTS → items.vehicles (Runtime module namespace reference)
- PlatoonTank — IMPORTS → logging (Runtime module namespace reference)
- PlatoonTank — IMPORTS → math (Runtime module namespace reference)
- PlatoonTank — IMPORTS → typing (Runtime module namespace reference)
- PlatoonTank — IMPORTS → vehicle_systems.camouflages (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:20Z | runtime_introspection | Read-only REPL inventory: 318 symbols and 322 relationships.
