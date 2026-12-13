# HeroTank runtime API

- Module: HeroTank
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:26Z
- Symbols: 256
- Resources: 0

## Runtime symbols

### HeroTank

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ClientSelectableCameraVehicle", 
    "EVENT_BUS_SCOPE", 
    "GUI_ITEM_TYPE", 
    "HangarVehicleAppearance", 
    "HeroTank", 
    "ICustomizationService", 
    "IHangarSpace", 
    "IHeroTankController", 
    "ILimitedUIController", 
    "IS_DEVELOPMENT", 
    "LUI_RULES", 
    "ModelStates", 
    "SeasonType", 
    "TYPE_CHECKING", 
    "_HeroTankAppearance", 
    "absolute_import", 
    "debugReloadHero", 
    "dependency", 
    "events", 
    "g_currentPreviewVehicle", 
    "g_eventBus", 
    "math", 
    "random", 
    "vehicles"
  ]
}

### HeroTank.ClientSelectableCameraVehicle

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

### HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__createFakeShadow

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__descriptorRequiresRecreate

- Kind: method
- Signature: (self, desc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__isHighlightable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__restoreTransform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setFakeShadowModelTransform

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setVehicleModelTransformImpl

- Kind: method
- Signature: (self, targetPos, rotateYPR, shadowModelYOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__updateFakeShadowAccordingToAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.ClientSelectableCameraVehicle._addEdgeDetect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.ClientSelectableCameraVehicle._createAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.ClientSelectableCameraVehicle._delEdgeDetect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.ClientSelectableCameraVehicle._getModelHeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.ClientSelectableCameraVehicle._onVehicleLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.ClientSelectableCameraVehicle._onVehicleRefreshed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.ClientSelectableCameraVehicle._resetVehicleModelTransform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.ClientSelectableCameraVehicle._setVehicleModelTransform

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.ClientSelectableCameraVehicle.appearance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.ClientSelectableCameraVehicle.isVehicleLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.ClientSelectableCameraVehicle.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.ClientSelectableCameraVehicle.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.ClientSelectableCameraVehicle.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.ClientSelectableCameraVehicle.recreateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.ClientSelectableCameraVehicle.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.ClientSelectableCameraVehicle.setSelectable

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.ClientSelectableCameraVehicle.updateVehicleCustomization

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.ClientSelectableCameraVehicle.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.EVENT_BUS_SCOPE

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

### HeroTank.GUI_ITEM_TYPE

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

### HeroTank.HangarVehicleAppearance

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

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__applyAttachmentsVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__applyCustomization

- Kind: method
- Signature: (self, outfit, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__applyToAnchorLocation

- Kind: method
- Signature: (self, anchorLocation, transform)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__assembleModel

- Kind: method
- Signature: (self, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__clearCustomLogicComponents

- Kind: method
- Signature: (self, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__correctTurretYaw

- Kind: method
- Signature: (self, anchorHelper, defaultYaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__doFinalSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__fireResourcesLoadedEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelper

- Kind: method
- Signature: (self, anchor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelperById

- Kind: method
- Signature: (self, anchorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getAttachedPartIdx

- Kind: method
- Signature: (self, position, normal, tankPartIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getDecalCorners

- Kind: method
- Signature: (self, position, direction, up, slotDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getEmblemAnchorHelper

- Kind: method
- Signature: (self, anchor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getGunNode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getHullCentralPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getStyleProgressionOutfitData

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getTurretYawForAnchor

- Kind: method
- Signature: (self, anchorId, defaultYaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__handleAttachmentsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__handleEntityUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsHelpers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onAnimatorsLoaded

- Kind: method
- Signature: (self, buildInd, outfit, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onAttachmentLoaded

- Kind: method
- Signature: (self, attachment, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onClanDBIDRetrieved

- Kind: method
- Signature: (self, _, clanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onItemsCacheSyncCompleted

- Kind: method
- Signature: (self, updateReason, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onResourcesLoaded

- Kind: method
- Signature: (self, buildInd, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__reload

- Kind: method
- Signature: (self, vDesc, vState, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__reloadShadowManagerTarget

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__setGunMatrix

- Kind: method
- Signature: (self, gunMatrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__setupModel

- Kind: method
- Signature: (self, buildIdx, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__startBuild

- Kind: method
- Signature: (self, vDesc, vState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorHelperWithId

- Kind: method
- Signature: (self, anchorId, newAnchorHelper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorsParams

- Kind: method
- Signature: (self, tankPartsToUpdate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateCamouflage

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateCustomLogicComponents

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateDecals

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updatePaint

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateProjectionDecals

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateStyleProgression

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._cameraPartsIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._connectCollider

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._getActiveOutfit

- Kind: method
- Signature: (self, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._getColliderType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._getGunPitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._getThisVehicleDossierInsigniaRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._getTurretYaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._initDirtComponent

- Kind: method
- Signature: (self, dirtComponent, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._recreateLinks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._reloadColliderType

- Kind: method
- Signature: (self, state, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._requestClanDBIDForStickers

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance._reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.attachments

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.collisions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.compoundModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.computeFullVehicleLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.computeVehicleHeight

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.computeVehicleLength

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.fakeShadowDefinedInHullTexture

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.fashion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.fashions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.getCentralPointForArea

- Kind: method
- Signature: (self, areaIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.getGunPitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.getVehicleCentralPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.isCompositionReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.isDestroyed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.isLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.loadState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.modelsSetParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.onActivate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.outfit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.recreate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.recreateRequired

- Kind: method
- Signature: (self, newOutfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.refresh

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.remove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.rotateGunForAngle

- Kind: method
- Signature: (self, gunPitchAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.rotateGunToDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.rotateTurretForAnchor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.setCompositionReady

- Kind: method
- Signature: (self, ready)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.slotPrefabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.typeDescriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.updateAnchorsParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.updateAttachments

- Kind: method
- Signature: (self, prevAttachments)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.updateCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.vehicleState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HangarVehicleAppearance.vehicleStickers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

### HeroTank.HeroTank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_HeroTank__c11nService", 
    "_HeroTank__getVehicleDescriptorByIntCD", 
    "_HeroTank__isInPreview", 
    "_HeroTank__limitedUIController", 
    "_HeroTank__updateHeroTankVisibility", 
    "_createAppearance", 
    "_hangarSpace", 
    "_heroTankCtrl", 
    "_onVehicleDestroy", 
    "_onVehicleLoaded", 
    "_updateHeroTank", 
    "_updateInteractive", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "recreateVehicle", 
    "removeModelFromScene"
  ], 
  "bases": [
    "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
  ]
}

### HeroTank.HeroTank._HeroTank__getVehicleDescriptorByIntCD

- Kind: method
- Signature: (vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HeroTank"
}

### HeroTank.HeroTank._HeroTank__isInPreview

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HeroTank"
}

### HeroTank.HeroTank._HeroTank__updateHeroTankVisibility

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HeroTank"
}

### HeroTank.HeroTank._createAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HeroTank"
}

### HeroTank.HeroTank._onVehicleDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HeroTank"
}

### HeroTank.HeroTank._onVehicleLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HeroTank"
}

### HeroTank.HeroTank._updateHeroTank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HeroTank"
}

### HeroTank.HeroTank._updateInteractive

- Kind: method
- Signature: (self, interactive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HeroTank"
}

### HeroTank.HeroTank.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HeroTank"
}

### HeroTank.HeroTank.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HeroTank"
}

### HeroTank.HeroTank.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HeroTank"
}

### HeroTank.HeroTank.recreateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HeroTank"
}

### HeroTank.HeroTank.removeModelFromScene

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.HeroTank"
}

### HeroTank.ICustomizationService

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

### HeroTank.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ICustomizationService"
}

### HeroTank.IHangarSpace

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

### HeroTank.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHeroTankController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "getCurrentFromBoxes", 
    "getCurrentRelatedURL", 
    "getCurrentShopUrl", 
    "getCurrentTankCD", 
    "getCurrentTankCrew", 
    "getCurrentTankStyleId", 
    "getCurrentVehicleName", 
    "getRandomTankCD", 
    "isEnabled", 
    "onInteractive", 
    "onUpdated", 
    "setDebugTankCD", 
    "setEnabled", 
    "setInteractive"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### HeroTank.IHeroTankController.getCurrentFromBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHeroTankController"
}

### HeroTank.IHeroTankController.getCurrentRelatedURL

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHeroTankController"
}

### HeroTank.IHeroTankController.getCurrentShopUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHeroTankController"
}

### HeroTank.IHeroTankController.getCurrentTankCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHeroTankController"
}

### HeroTank.IHeroTankController.getCurrentTankCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHeroTankController"
}

### HeroTank.IHeroTankController.getCurrentTankStyleId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHeroTankController"
}

### HeroTank.IHeroTankController.getCurrentVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHeroTankController"
}

### HeroTank.IHeroTankController.getRandomTankCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHeroTankController"
}

### HeroTank.IHeroTankController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHeroTankController"
}

### HeroTank.IHeroTankController.setDebugTankCD

- Kind: method
- Signature: (self, debugTankCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHeroTankController"
}

### HeroTank.IHeroTankController.setEnabled

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHeroTankController"
}

### HeroTank.IHeroTankController.setInteractive

- Kind: method
- Signature: (self, interactive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.IHeroTankController"
}

### HeroTank.ILimitedUIController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### HeroTank.ILimitedUIController.completeAllRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ILimitedUIController"
}

### HeroTank.ILimitedUIController.completeAllRulesByTypes

- Kind: method
- Signature: (self, ruleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ILimitedUIController"
}

### HeroTank.ILimitedUIController.completeRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ILimitedUIController"
}

### HeroTank.ILimitedUIController.configVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.ILimitedUIController"
}

### HeroTank.ILimitedUIController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.ILimitedUIController"
}

### HeroTank.ILimitedUIController.isInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.ILimitedUIController"
}

### HeroTank.ILimitedUIController.isRuleCompleted

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ILimitedUIController"
}

### HeroTank.ILimitedUIController.isUserSettingsMayShow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.ILimitedUIController"
}

### HeroTank.ILimitedUIController.startObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ILimitedUIController"
}

### HeroTank.ILimitedUIController.startObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ILimitedUIController"
}

### HeroTank.ILimitedUIController.stopObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ILimitedUIController"
}

### HeroTank.ILimitedUIController.stopObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.ILimitedUIController"
}

### HeroTank.ILimitedUIController.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.ILimitedUIController"
}

### HeroTank.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### HeroTank.ModelStates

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

### HeroTank.SeasonType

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

### HeroTank.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank.SeasonType"
}

### HeroTank.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### HeroTank._HeroTankAppearance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_c11nService", 
    "_getActiveOutfit", 
    "_getGunPitch", 
    "_getTurretYaw", 
    "_heroTankCtrl"
  ], 
  "bases": [
    "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
  ]
}

### HeroTank._HeroTankAppearance._getActiveOutfit

- Kind: method
- Signature: (self, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank._HeroTankAppearance"
}

### HeroTank._HeroTankAppearance._getGunPitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank._HeroTankAppearance"
}

### HeroTank._HeroTankAppearance._getTurretYaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HeroTank._HeroTankAppearance"
}

### HeroTank.debugReloadHero

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HeroTank.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- HeroTank.ClientSelectableCameraVehicle — DECLARES_METHOD → HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__createFakeShadow (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle — DECLARES_METHOD → HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__descriptorRequiresRecreate (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle — DECLARES_METHOD → HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__isHighlightable (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle — DECLARES_METHOD → HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__restoreTransform (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle — DECLARES_METHOD → HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setFakeShadowModelTransform (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle — DECLARES_METHOD → HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setVehicleModelTransformImpl (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle — DECLARES_METHOD → HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__updateFakeShadowAccordingToAppearance (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle — DECLARES_METHOD → HeroTank.ClientSelectableCameraVehicle._addEdgeDetect (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle — DECLARES_METHOD → HeroTank.ClientSelectableCameraVehicle._createAppearance (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle — DECLARES_METHOD → HeroTank.ClientSelectableCameraVehicle._delEdgeDetect (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle — DECLARES_METHOD → HeroTank.ClientSelectableCameraVehicle._getModelHeight (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle — DECLARES_METHOD → HeroTank.ClientSelectableCameraVehicle._onVehicleLoaded (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle — DECLARES_METHOD → HeroTank.ClientSelectableCameraVehicle._onVehicleRefreshed (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle — DECLARES_METHOD → HeroTank.ClientSelectableCameraVehicle._resetVehicleModelTransform (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle — DECLARES_METHOD → HeroTank.ClientSelectableCameraVehicle._setVehicleModelTransform (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle — DECLARES_METHOD → HeroTank.ClientSelectableCameraVehicle.onEnterWorld (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle — DECLARES_METHOD → HeroTank.ClientSelectableCameraVehicle.onLeaveWorld (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle — DECLARES_METHOD → HeroTank.ClientSelectableCameraVehicle.prerequisites (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle — DECLARES_METHOD → HeroTank.ClientSelectableCameraVehicle.recreateVehicle (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle — DECLARES_METHOD → HeroTank.ClientSelectableCameraVehicle.removeVehicle (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle — DECLARES_METHOD → HeroTank.ClientSelectableCameraVehicle.setSelectable (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle — DECLARES_METHOD → HeroTank.ClientSelectableCameraVehicle.updateVehicleCustomization (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle — DECLARES_METHOD → HeroTank.ClientSelectableCameraVehicle.updateVehicleDescriptor (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle — DECLARES_PROPERTY → HeroTank.ClientSelectableCameraVehicle.appearance (Runtime property descriptor)
- HeroTank.ClientSelectableCameraVehicle — DECLARES_PROPERTY → HeroTank.ClientSelectableCameraVehicle.isVehicleLoaded (Runtime property descriptor)
- HeroTank.ClientSelectableCameraVehicle — INHERITS → ClientSelectableCameraObject.ClientSelectableCameraObject (Runtime class __bases__)
- HeroTank.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- HeroTank.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__applyAttachmentsVisibility (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__applyCustomization (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__applyToAnchorLocation (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__assembleModel (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__clearCustomLogicComponents (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__correctTurretYaw (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__doFinalSetup (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__fireResourcesLoadedEvent (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelper (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelperById (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getAttachedPartIdx (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getDecalCorners (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getEmblemAnchorHelper (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getGunNode (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getHullCentralPoint (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getStyleProgressionOutfitData (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getTurretYawForAnchor (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__handleAttachmentsUpdated (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__handleEntityUpdated (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsHelpers (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsParams (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onAnimatorsLoaded (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onAttachmentLoaded (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onClanDBIDRetrieved (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onItemsCacheSyncCompleted (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onResourcesLoaded (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onSettingsChanged (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onVehicleChanged (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__reload (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__reloadShadowManagerTarget (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__setGunMatrix (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__setupModel (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__startBuild (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorHelperWithId (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorsParams (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateCamouflage (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateCustomLogicComponents (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateDecals (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updatePaint (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateProjectionDecals (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateStyleProgression (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._connectCollider (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._getActiveOutfit (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._getColliderType (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._getGunPitch (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._getThisVehicleDossierInsigniaRank (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._getTurretYaw (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._initDirtComponent (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._recreateLinks (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._reloadColliderType (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._requestClanDBIDForStickers (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance._reset (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance.computeFullVehicleLength (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance.computeVehicleHeight (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance.computeVehicleLength (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance.destroy (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance.getAnchorParams (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance.getCentralPointForArea (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance.getGunPitch (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance.getVehicleCentralPoint (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance.isLoaded (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance.isReady (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance.onActivate (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance.recreate (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance.recreateRequired (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance.refresh (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance.remove (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance.rotateGunForAngle (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance.rotateGunToDefault (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance.rotateTurretForAnchor (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance.setCompositionReady (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance.updateAnchorsParams (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance.updateAttachments (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_METHOD → HeroTank.HangarVehicleAppearance.updateCustomization (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance — DECLARES_PROPERTY → HeroTank.HangarVehicleAppearance._cameraPartsIdx (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance — DECLARES_PROPERTY → HeroTank.HangarVehicleAppearance.attachments (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance — DECLARES_PROPERTY → HeroTank.HangarVehicleAppearance.collisions (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance — DECLARES_PROPERTY → HeroTank.HangarVehicleAppearance.compoundModel (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance — DECLARES_PROPERTY → HeroTank.HangarVehicleAppearance.fakeShadowDefinedInHullTexture (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance — DECLARES_PROPERTY → HeroTank.HangarVehicleAppearance.fashion (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance — DECLARES_PROPERTY → HeroTank.HangarVehicleAppearance.fashions (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance — DECLARES_PROPERTY → HeroTank.HangarVehicleAppearance.filter (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance — DECLARES_PROPERTY → HeroTank.HangarVehicleAppearance.id (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance — DECLARES_PROPERTY → HeroTank.HangarVehicleAppearance.isCompositionReady (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance — DECLARES_PROPERTY → HeroTank.HangarVehicleAppearance.isDestroyed (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance — DECLARES_PROPERTY → HeroTank.HangarVehicleAppearance.loadState (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance — DECLARES_PROPERTY → HeroTank.HangarVehicleAppearance.modelsSetParams (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance — DECLARES_PROPERTY → HeroTank.HangarVehicleAppearance.outfit (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance — DECLARES_PROPERTY → HeroTank.HangarVehicleAppearance.slotPrefabs (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance — DECLARES_PROPERTY → HeroTank.HangarVehicleAppearance.typeDescriptor (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance — DECLARES_PROPERTY → HeroTank.HangarVehicleAppearance.vehicleState (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance — DECLARES_PROPERTY → HeroTank.HangarVehicleAppearance.vehicleStickers (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance — INHERITS → cgf_client_common.prefab_loader.PrefabLoader (Runtime class __bases__)
- HeroTank.HeroTank — DECLARES_METHOD → HeroTank.HeroTank._HeroTank__getVehicleDescriptorByIntCD (Runtime class dictionary)
- HeroTank.HeroTank — DECLARES_METHOD → HeroTank.HeroTank._HeroTank__isInPreview (Runtime class dictionary)
- HeroTank.HeroTank — DECLARES_METHOD → HeroTank.HeroTank._HeroTank__updateHeroTankVisibility (Runtime class dictionary)
- HeroTank.HeroTank — DECLARES_METHOD → HeroTank.HeroTank._createAppearance (Runtime class dictionary)
- HeroTank.HeroTank — DECLARES_METHOD → HeroTank.HeroTank._onVehicleDestroy (Runtime class dictionary)
- HeroTank.HeroTank — DECLARES_METHOD → HeroTank.HeroTank._onVehicleLoaded (Runtime class dictionary)
- HeroTank.HeroTank — DECLARES_METHOD → HeroTank.HeroTank._updateHeroTank (Runtime class dictionary)
- HeroTank.HeroTank — DECLARES_METHOD → HeroTank.HeroTank._updateInteractive (Runtime class dictionary)
- HeroTank.HeroTank — DECLARES_METHOD → HeroTank.HeroTank.onEnterWorld (Runtime class dictionary)
- HeroTank.HeroTank — DECLARES_METHOD → HeroTank.HeroTank.onLeaveWorld (Runtime class dictionary)
- HeroTank.HeroTank — DECLARES_METHOD → HeroTank.HeroTank.onMouseClick (Runtime class dictionary)
- HeroTank.HeroTank — DECLARES_METHOD → HeroTank.HeroTank.recreateVehicle (Runtime class dictionary)
- HeroTank.HeroTank — DECLARES_METHOD → HeroTank.HeroTank.removeModelFromScene (Runtime class dictionary)
- HeroTank.HeroTank — INHERITS → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle (Runtime class __bases__)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.buyItems (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.closeCustomization (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.createCtx (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.destroyCtx (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.fini (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.getAnchorParams (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.getCamouflages (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.getCtx (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.getHightlighter (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.getItemByCD (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.getItemByID (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.getItems (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.getPaints (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.getSelectionMode (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.getStyles (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.highlightRegions (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.init (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.isRegionSelected (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.resetHighlighting (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.selectRegions (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.sellItem (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.setDOFenabled (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.setDOFparams (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.showCustomization (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.startHighlighter (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.stopHighlighter (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_METHOD → HeroTank.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- HeroTank.ICustomizationService — DECLARES_PROPERTY → HeroTank.ICustomizationService.isOver3dScene (Runtime property descriptor)
- HeroTank.ICustomizationService — DECLARES_PROPERTY → HeroTank.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- HeroTank.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- HeroTank.IHangarSpace — DECLARES_METHOD → HeroTank.IHangarSpace.destroy (Runtime class dictionary)
- HeroTank.IHangarSpace — DECLARES_METHOD → HeroTank.IHangarSpace.getAnchorParams (Runtime class dictionary)
- HeroTank.IHangarSpace — DECLARES_METHOD → HeroTank.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- HeroTank.IHangarSpace — DECLARES_METHOD → HeroTank.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- HeroTank.IHangarSpace — DECLARES_METHOD → HeroTank.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- HeroTank.IHangarSpace — DECLARES_METHOD → HeroTank.IHangarSpace.init (Runtime class dictionary)
- HeroTank.IHangarSpace — DECLARES_METHOD → HeroTank.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- HeroTank.IHangarSpace — DECLARES_METHOD → HeroTank.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- HeroTank.IHangarSpace — DECLARES_METHOD → HeroTank.IHangarSpace.refreshSpace (Runtime class dictionary)
- HeroTank.IHangarSpace — DECLARES_METHOD → HeroTank.IHangarSpace.removeVehicle (Runtime class dictionary)
- HeroTank.IHangarSpace — DECLARES_METHOD → HeroTank.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- HeroTank.IHangarSpace — DECLARES_METHOD → HeroTank.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- HeroTank.IHangarSpace — DECLARES_METHOD → HeroTank.IHangarSpace.spaceLoading (Runtime class dictionary)
- HeroTank.IHangarSpace — DECLARES_METHOD → HeroTank.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- HeroTank.IHangarSpace — DECLARES_METHOD → HeroTank.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- HeroTank.IHangarSpace — DECLARES_METHOD → HeroTank.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- HeroTank.IHangarSpace — DECLARES_METHOD → HeroTank.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- HeroTank.IHangarSpace — DECLARES_METHOD → HeroTank.IHangarSpace.updateVehicle (Runtime class dictionary)
- HeroTank.IHangarSpace — DECLARES_METHOD → HeroTank.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- HeroTank.IHangarSpace — DECLARES_METHOD → HeroTank.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- HeroTank.IHangarSpace — DECLARES_PROPERTY → HeroTank.IHangarSpace.inited (Runtime property descriptor)
- HeroTank.IHangarSpace — DECLARES_PROPERTY → HeroTank.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- HeroTank.IHangarSpace — DECLARES_PROPERTY → HeroTank.IHangarSpace.isModelLoaded (Runtime property descriptor)
- HeroTank.IHangarSpace — DECLARES_PROPERTY → HeroTank.IHangarSpace.isPremium (Runtime property descriptor)
- HeroTank.IHangarSpace — DECLARES_PROPERTY → HeroTank.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- HeroTank.IHangarSpace — DECLARES_PROPERTY → HeroTank.IHangarSpace.space (Runtime property descriptor)
- HeroTank.IHangarSpace — DECLARES_PROPERTY → HeroTank.IHangarSpace.spaceID (Runtime property descriptor)
- HeroTank.IHangarSpace — DECLARES_PROPERTY → HeroTank.IHangarSpace.spaceInited (Runtime property descriptor)
- HeroTank.IHangarSpace — DECLARES_PROPERTY → HeroTank.IHangarSpace.spacePath (Runtime property descriptor)
- HeroTank.IHangarSpace — DECLARES_PROPERTY → HeroTank.IHangarSpace.videoCameraController (Runtime property descriptor)
- HeroTank.IHangarSpace — DECLARES_PROPERTY → HeroTank.IHangarSpace.visibilityMask (Runtime property descriptor)
- HeroTank.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- HeroTank.IHeroTankController — DECLARES_METHOD → HeroTank.IHeroTankController.getCurrentFromBoxes (Runtime class dictionary)
- HeroTank.IHeroTankController — DECLARES_METHOD → HeroTank.IHeroTankController.getCurrentRelatedURL (Runtime class dictionary)
- HeroTank.IHeroTankController — DECLARES_METHOD → HeroTank.IHeroTankController.getCurrentShopUrl (Runtime class dictionary)
- HeroTank.IHeroTankController — DECLARES_METHOD → HeroTank.IHeroTankController.getCurrentTankCD (Runtime class dictionary)
- HeroTank.IHeroTankController — DECLARES_METHOD → HeroTank.IHeroTankController.getCurrentTankCrew (Runtime class dictionary)
- HeroTank.IHeroTankController — DECLARES_METHOD → HeroTank.IHeroTankController.getCurrentTankStyleId (Runtime class dictionary)
- HeroTank.IHeroTankController — DECLARES_METHOD → HeroTank.IHeroTankController.getCurrentVehicleName (Runtime class dictionary)
- HeroTank.IHeroTankController — DECLARES_METHOD → HeroTank.IHeroTankController.getRandomTankCD (Runtime class dictionary)
- HeroTank.IHeroTankController — DECLARES_METHOD → HeroTank.IHeroTankController.isEnabled (Runtime class dictionary)
- HeroTank.IHeroTankController — DECLARES_METHOD → HeroTank.IHeroTankController.setDebugTankCD (Runtime class dictionary)
- HeroTank.IHeroTankController — DECLARES_METHOD → HeroTank.IHeroTankController.setEnabled (Runtime class dictionary)
- HeroTank.IHeroTankController — DECLARES_METHOD → HeroTank.IHeroTankController.setInteractive (Runtime class dictionary)
- HeroTank.IHeroTankController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- HeroTank.ILimitedUIController — DECLARES_METHOD → HeroTank.ILimitedUIController.completeAllRules (Runtime class dictionary)
- HeroTank.ILimitedUIController — DECLARES_METHOD → HeroTank.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- HeroTank.ILimitedUIController — DECLARES_METHOD → HeroTank.ILimitedUIController.completeRule (Runtime class dictionary)
- HeroTank.ILimitedUIController — DECLARES_METHOD → HeroTank.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- HeroTank.ILimitedUIController — DECLARES_METHOD → HeroTank.ILimitedUIController.startObserve (Runtime class dictionary)
- HeroTank.ILimitedUIController — DECLARES_METHOD → HeroTank.ILimitedUIController.startObserves (Runtime class dictionary)
- HeroTank.ILimitedUIController — DECLARES_METHOD → HeroTank.ILimitedUIController.stopObserve (Runtime class dictionary)
- HeroTank.ILimitedUIController — DECLARES_METHOD → HeroTank.ILimitedUIController.stopObserves (Runtime class dictionary)
- HeroTank.ILimitedUIController — DECLARES_PROPERTY → HeroTank.ILimitedUIController.configVersion (Runtime property descriptor)
- HeroTank.ILimitedUIController — DECLARES_PROPERTY → HeroTank.ILimitedUIController.isEnabled (Runtime property descriptor)
- HeroTank.ILimitedUIController — DECLARES_PROPERTY → HeroTank.ILimitedUIController.isInited (Runtime property descriptor)
- HeroTank.ILimitedUIController — DECLARES_PROPERTY → HeroTank.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- HeroTank.ILimitedUIController — DECLARES_PROPERTY → HeroTank.ILimitedUIController.version (Runtime property descriptor)
- HeroTank.ILimitedUIController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- HeroTank.ModelStates — INHERITS → __builtin__.object (Runtime class __bases__)
- HeroTank.SeasonType — DECLARES_METHOD → HeroTank.SeasonType.fromArenaKind (Runtime class dictionary)
- HeroTank.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- HeroTank._HeroTankAppearance — DECLARES_METHOD → HeroTank._HeroTankAppearance._getActiveOutfit (Runtime class dictionary)
- HeroTank._HeroTankAppearance — DECLARES_METHOD → HeroTank._HeroTankAppearance._getGunPitch (Runtime class dictionary)
- HeroTank._HeroTankAppearance — DECLARES_METHOD → HeroTank._HeroTankAppearance._getTurretYaw (Runtime class dictionary)
- HeroTank._HeroTankAppearance — INHERITS → gui.hangar_vehicle_appearance.HangarVehicleAppearance (Runtime class __bases__)
- HeroTank — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- HeroTank — IMPORTS → gui.shared.events (Runtime module namespace reference)
- HeroTank — IMPORTS → helpers.dependency (Runtime module namespace reference)
- HeroTank — IMPORTS → items.vehicles (Runtime module namespace reference)
- HeroTank — IMPORTS → math (Runtime module namespace reference)
- HeroTank — IMPORTS → random (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:26Z | runtime_introspection | Read-only REPL inventory: 256 symbols and 257 relationships.
