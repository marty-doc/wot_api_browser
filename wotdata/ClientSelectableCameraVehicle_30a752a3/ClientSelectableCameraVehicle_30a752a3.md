# ClientSelectableCameraVehicle runtime API

- Module: ClientSelectableCameraVehicle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:24Z
- Symbols: 148
- Resources: 0

## Runtime symbols

### ClientSelectableCameraVehicle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "ClientSelectableCameraObject", 
    "ClientSelectableCameraVehicle", 
    "EdgeHighlightComponent", 
    "HangarVehicleAppearance", 
    "Math", 
    "ModelStates", 
    "TankPartIndexes", 
    "_VehicleTransformParams", 
    "absolute_import", 
    "hangarCFG", 
    "namedtuple", 
    "stripOptionalDeviceFromVehicleCompactDescr"
  ]
}

### ClientSelectableCameraVehicle.ClientSelectableCameraObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "allCameraObjects", 
    "deselectAll", 
    "hangarSpace", 
    "onDeselect", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onSelect", 
    "setState", 
    "state", 
    "switchCamera"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.deselectAll

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.onDeselect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.onSelect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.switchCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle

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

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__createFakeShadow

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__descriptorRequiresRecreate

- Kind: method
- Signature: (self, desc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__isHighlightable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__restoreTransform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setFakeShadowModelTransform

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setVehicleModelTransformImpl

- Kind: method
- Signature: (self, targetPos, rotateYPR, shadowModelYOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__updateFakeShadowAccordingToAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._addEdgeDetect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._createAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._delEdgeDetect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._getModelHeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._onVehicleLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._onVehicleRefreshed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._resetVehicleModelTransform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._setVehicleModelTransform

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.appearance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.isVehicleLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.recreateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.setSelectable

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.updateVehicleCustomization

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.EdgeHighlightComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "colorIndex", 
    "drawMode", 
    "isFilled", 
    "playersTank"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### ClientSelectableCameraVehicle.EdgeHighlightComponent.colorIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.EdgeHighlightComponent"
}

### ClientSelectableCameraVehicle.EdgeHighlightComponent.drawMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.EdgeHighlightComponent"
}

### ClientSelectableCameraVehicle.EdgeHighlightComponent.isFilled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.EdgeHighlightComponent"
}

### ClientSelectableCameraVehicle.EdgeHighlightComponent.playersTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.EdgeHighlightComponent"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance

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

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__applyAttachmentsVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__applyCustomization

- Kind: method
- Signature: (self, outfit, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__applyToAnchorLocation

- Kind: method
- Signature: (self, anchorLocation, transform)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__assembleModel

- Kind: method
- Signature: (self, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__clearCustomLogicComponents

- Kind: method
- Signature: (self, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__correctTurretYaw

- Kind: method
- Signature: (self, anchorHelper, defaultYaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__doFinalSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__fireResourcesLoadedEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelper

- Kind: method
- Signature: (self, anchor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelperById

- Kind: method
- Signature: (self, anchorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getAttachedPartIdx

- Kind: method
- Signature: (self, position, normal, tankPartIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getDecalCorners

- Kind: method
- Signature: (self, position, direction, up, slotDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getEmblemAnchorHelper

- Kind: method
- Signature: (self, anchor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getGunNode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getHullCentralPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getStyleProgressionOutfitData

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getTurretYawForAnchor

- Kind: method
- Signature: (self, anchorId, defaultYaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__handleAttachmentsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__handleEntityUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsHelpers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onAnimatorsLoaded

- Kind: method
- Signature: (self, buildInd, outfit, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onAttachmentLoaded

- Kind: method
- Signature: (self, attachment, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onClanDBIDRetrieved

- Kind: method
- Signature: (self, _, clanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onItemsCacheSyncCompleted

- Kind: method
- Signature: (self, updateReason, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onResourcesLoaded

- Kind: method
- Signature: (self, buildInd, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__reload

- Kind: method
- Signature: (self, vDesc, vState, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__reloadShadowManagerTarget

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__setGunMatrix

- Kind: method
- Signature: (self, gunMatrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__setupModel

- Kind: method
- Signature: (self, buildIdx, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__startBuild

- Kind: method
- Signature: (self, vDesc, vState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorHelperWithId

- Kind: method
- Signature: (self, anchorId, newAnchorHelper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorsParams

- Kind: method
- Signature: (self, tankPartsToUpdate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateCamouflage

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateCustomLogicComponents

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateDecals

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updatePaint

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateProjectionDecals

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateStyleProgression

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._cameraPartsIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._connectCollider

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._getActiveOutfit

- Kind: method
- Signature: (self, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._getColliderType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._getGunPitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._getThisVehicleDossierInsigniaRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._getTurretYaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._initDirtComponent

- Kind: method
- Signature: (self, dirtComponent, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._recreateLinks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._reloadColliderType

- Kind: method
- Signature: (self, state, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._requestClanDBIDForStickers

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.attachments

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.collisions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.compoundModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.computeFullVehicleLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.computeVehicleHeight

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.computeVehicleLength

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.fakeShadowDefinedInHullTexture

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.fashion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.fashions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.getCentralPointForArea

- Kind: method
- Signature: (self, areaIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.getGunPitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.getVehicleCentralPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.isCompositionReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.isDestroyed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.isLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.loadState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.modelsSetParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.onActivate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.outfit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.recreate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.recreateRequired

- Kind: method
- Signature: (self, newOutfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.refresh

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.remove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.rotateGunForAngle

- Kind: method
- Signature: (self, gunPitchAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.rotateGunToDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.rotateTurretForAnchor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.setCompositionReady

- Kind: method
- Signature: (self, ready)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.slotPrefabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.typeDescriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.updateAnchorsParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.updateAttachments

- Kind: method
- Signature: (self, prevAttachments)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.updateCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.vehicleState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.vehicleStickers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.ModelStates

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

### ClientSelectableCameraVehicle.TankPartIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ClientSelectableCameraVehicle.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.TankPartIndexes"
}

### ClientSelectableCameraVehicle._VehicleTransformParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_VehicleTransformParams(targetPos, rotateYPR, shadowModelYOffset)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "rotateYPR", 
    "shadowModelYOffset", 
    "targetPos"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### ClientSelectableCameraVehicle._VehicleTransformParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle._VehicleTransformParams"
}

### ClientSelectableCameraVehicle._VehicleTransformParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _VehicleTransformParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle._VehicleTransformParams"
}

### ClientSelectableCameraVehicle._VehicleTransformParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _VehicleTransformParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle._VehicleTransformParams"
}

### ClientSelectableCameraVehicle._VehicleTransformParams.rotateYPR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle._VehicleTransformParams"
}

### ClientSelectableCameraVehicle._VehicleTransformParams.shadowModelYOffset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle._VehicleTransformParams"
}

### ClientSelectableCameraVehicle._VehicleTransformParams.targetPos

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle._VehicleTransformParams"
}

### ClientSelectableCameraVehicle.hangarCFG

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ClientSelectableCameraVehicle.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ClientSelectableCameraVehicle.stripOptionalDeviceFromVehicleCompactDescr

- Kind: function
- Signature: (compactDescr)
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

- ClientSelectableCameraVehicle.ClientSelectableCameraObject — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraObject.setState (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject — DECLARES_PROPERTY → ClientSelectableCameraVehicle.ClientSelectableCameraObject.state (Runtime property descriptor)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject — INHERITS → ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__createFakeShadow (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__descriptorRequiresRecreate (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__isHighlightable (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__restoreTransform (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setFakeShadowModelTransform (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setVehicleModelTransformImpl (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__updateFakeShadowAccordingToAppearance (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._addEdgeDetect (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._createAppearance (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._delEdgeDetect (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._getModelHeight (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._onVehicleLoaded (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._onVehicleRefreshed (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._resetVehicleModelTransform (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._setVehicleModelTransform (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.onEnterWorld (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.onLeaveWorld (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.prerequisites (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.recreateVehicle (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.removeVehicle (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.setSelectable (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.updateVehicleCustomization (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.updateVehicleDescriptor (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_PROPERTY → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.appearance (Runtime property descriptor)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_PROPERTY → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.isVehicleLoaded (Runtime property descriptor)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — INHERITS → ClientSelectableCameraObject.ClientSelectableCameraObject (Runtime class __bases__)
- ClientSelectableCameraVehicle.EdgeHighlightComponent — DECLARES_PROPERTY → ClientSelectableCameraVehicle.EdgeHighlightComponent.colorIndex (Runtime property descriptor)
- ClientSelectableCameraVehicle.EdgeHighlightComponent — DECLARES_PROPERTY → ClientSelectableCameraVehicle.EdgeHighlightComponent.drawMode (Runtime property descriptor)
- ClientSelectableCameraVehicle.EdgeHighlightComponent — DECLARES_PROPERTY → ClientSelectableCameraVehicle.EdgeHighlightComponent.isFilled (Runtime property descriptor)
- ClientSelectableCameraVehicle.EdgeHighlightComponent — DECLARES_PROPERTY → ClientSelectableCameraVehicle.EdgeHighlightComponent.playersTank (Runtime property descriptor)
- ClientSelectableCameraVehicle.EdgeHighlightComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__applyAttachmentsVisibility (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__applyCustomization (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__applyToAnchorLocation (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__assembleModel (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__clearCustomLogicComponents (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__correctTurretYaw (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__doFinalSetup (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__fireResourcesLoadedEvent (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelper (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelperById (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getAttachedPartIdx (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getDecalCorners (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getEmblemAnchorHelper (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getGunNode (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getHullCentralPoint (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getStyleProgressionOutfitData (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getTurretYawForAnchor (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__handleAttachmentsUpdated (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__handleEntityUpdated (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsHelpers (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsParams (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onAnimatorsLoaded (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onAttachmentLoaded (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onClanDBIDRetrieved (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onItemsCacheSyncCompleted (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onResourcesLoaded (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onSettingsChanged (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onVehicleChanged (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__reload (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__reloadShadowManagerTarget (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__setGunMatrix (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__setupModel (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__startBuild (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorHelperWithId (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorsParams (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateCamouflage (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateCustomLogicComponents (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateDecals (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updatePaint (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateProjectionDecals (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateStyleProgression (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._connectCollider (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._getActiveOutfit (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._getColliderType (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._getGunPitch (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._getThisVehicleDossierInsigniaRank (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._getTurretYaw (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._initDirtComponent (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._recreateLinks (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._reloadColliderType (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._requestClanDBIDForStickers (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._reset (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.computeFullVehicleLength (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.computeVehicleHeight (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.computeVehicleLength (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.destroy (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.getAnchorParams (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.getCentralPointForArea (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.getGunPitch (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.getVehicleCentralPoint (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.isLoaded (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.isReady (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.onActivate (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.recreate (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.recreateRequired (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.refresh (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.remove (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.rotateGunForAngle (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.rotateGunToDefault (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.rotateTurretForAnchor (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.setCompositionReady (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.updateAnchorsParams (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.updateAttachments (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.updateCustomization (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance._cameraPartsIdx (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.attachments (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.collisions (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.compoundModel (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.fakeShadowDefinedInHullTexture (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.fashion (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.fashions (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.filter (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.id (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.isCompositionReady (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.isDestroyed (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.loadState (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.modelsSetParams (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.outfit (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.slotPrefabs (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.typeDescriptor (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.vehicleState (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.vehicleStickers (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — INHERITS → cgf_client_common.prefab_loader.PrefabLoader (Runtime class __bases__)
- ClientSelectableCameraVehicle.ModelStates — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientSelectableCameraVehicle.TankPartIndexes — DECLARES_METHOD → ClientSelectableCameraVehicle.TankPartIndexes.getName (Runtime class dictionary)
- ClientSelectableCameraVehicle.TankPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientSelectableCameraVehicle._VehicleTransformParams — DECLARES_METHOD → ClientSelectableCameraVehicle._VehicleTransformParams._asdict (Runtime class dictionary)
- ClientSelectableCameraVehicle._VehicleTransformParams — DECLARES_METHOD → ClientSelectableCameraVehicle._VehicleTransformParams._make (Runtime class dictionary)
- ClientSelectableCameraVehicle._VehicleTransformParams — DECLARES_METHOD → ClientSelectableCameraVehicle._VehicleTransformParams._replace (Runtime class dictionary)
- ClientSelectableCameraVehicle._VehicleTransformParams — DECLARES_PROPERTY → ClientSelectableCameraVehicle._VehicleTransformParams.rotateYPR (Runtime property descriptor)
- ClientSelectableCameraVehicle._VehicleTransformParams — DECLARES_PROPERTY → ClientSelectableCameraVehicle._VehicleTransformParams.shadowModelYOffset (Runtime property descriptor)
- ClientSelectableCameraVehicle._VehicleTransformParams — DECLARES_PROPERTY → ClientSelectableCameraVehicle._VehicleTransformParams.targetPos (Runtime property descriptor)
- ClientSelectableCameraVehicle._VehicleTransformParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- ClientSelectableCameraVehicle — IMPORTS → BigWorld (Runtime module namespace reference)
- ClientSelectableCameraVehicle — IMPORTS → CGF (Runtime module namespace reference)
- ClientSelectableCameraVehicle — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:34Z | runtime_introspection | Read-only REPL inventory: 148 symbols and 147 relationships.
