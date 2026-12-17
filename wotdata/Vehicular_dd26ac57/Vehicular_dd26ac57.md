# Vehicular runtime API

- Module: Vehicular
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:57Z
- Symbols: 350
- Resources: 0

## Runtime symbols

### Vehicular

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "BurnoutProcessor", 
    "C11nComponent", 
    "C11nEditComponent", 
    "CollisionObstaclesCollector", 
    "CompositeTrack", 
    "ContinuousBurstEvent", 
    "DataLinks::PyDataLink<BW::LodProcessing::LodState>", 
    "DataLinks::PyDataLink<std::vector<std::string>>", 
    "DetailedEngineState", 
    "DetailedGunState", 
    "DirtComponent", 
    "DistanceToCannonGetter", 
    "FireRateChangedEvent", 
    "FlagComponent", 
    "FlyingInfoProvider", 
    "FrictionAudition", 
    "GearBox", 
    "GeneralWheelsAnimator", 
    "GeneralWheelsAnimatorConfig", 
    "GeneralWheelsAnimatorSystem", 
    "GunAudition", 
    "GunInstallationComponent", 
    "GunRotatorAudition", 
    "HaxapodMovementLegComponent", 
    "IWheelsDataProvider", 
    "LegMovementEvent", 
    "LeveredSuspension", 
    "LinkedNodesPitchAnimator", 
    "LodCalculator", 
    "MultiShotEvent", 
    "OnPlayerInZoneComponent", 
    "PhysicalDestroyedTrack", 
    "PhysicalDestroyedTrackConfig", 
    "PhysicalTrack", 
    "PhysicalTrackBuilder", 
    "PhysicalTrackCreationData", 
    "PyPhysicalTrackData", 
    "PyPhysicalTrackLoader", 
    "RecoilComponent", 
    "RemainingAmmoClipPercentGetter", 
    "SiegeState", 
    "SimpleTrack", 
    "SimpleTrackCreationData", 
    "SingleShotEvent", 
    "SplineTrack", 
    "SplineTrackCreationData", 
    "StringVector", 
    "Suspension", 
    "SuspensionSound", 
    "SwingingAnimator", 
    "TankWheelsAnimator", 
    "TerrainMatKindSensor", 
    "TerrainMatKindSensorSystem", 
    "TessellationCollisionSensor", 
    "TrackNodesAnimator", 
    "VariablesChangedEvent", 
    "VehicleAudition", 
    "VehicleAuditionSystem", 
    "VehicleSoundTriggerTarget", 
    "VehicleTraces", 
    "VehicleTracks", 
    "VehicleTracksCreationContext", 
    "WaterSensor", 
    "connectVehicleHierarchy", 
    "getDummyLodLink", 
    "getMatKindsUnderTheVehicle", 
    "getVehicleComponentMatrices"
  ]
}

### Vehicular.BurnoutProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.C11nComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.C11nEditComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "setDecals", 
    "setPartCamo", 
    "setPartPaint"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.C11nEditComponent.setDecals

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setDecals(self: Vehicular.C11nEditComponent, arg0: List[Effects::ProjectionDecalGenericParams]) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.C11nEditComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setDecals(self: Vehicular.C11nEditComponent, arg0: List[Effects::ProjectionDecalGenericParams]) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.C11nEditComponent.setPartCamo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPartCamo(self: Vehicular.C11nEditComponent, arg0: int, arg1: Effects::CamoParams) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.C11nEditComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPartCamo(self: Vehicular.C11nEditComponent, arg0: int, arg1: Effects::CamoParams) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.C11nEditComponent.setPartPaint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPartPaint(self: Vehicular.C11nEditComponent, arg0: int, arg1: Effects::RepaintParams) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.C11nEditComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPartPaint(self: Vehicular.C11nEditComponent, arg0: int, arg1: Effects::RepaintParams) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.CollisionObstaclesCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "activePostmortem", 
    "activePostmortem_gen", 
    "disable", 
    "reattachCompound", 
    "setActivePostmortem", 
    "setLodLink", 
    "setLodSettings"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.CollisionObstaclesCollector.activePostmortem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.CollisionObstaclesCollector"
}

### Vehicular.CollisionObstaclesCollector.activePostmortem_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

activePostmortem_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>


Attributes JSON:
{
  "owner_class": "Vehicular.CollisionObstaclesCollector", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "activePostmortem_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.CollisionObstaclesCollector.disable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

disable(self: Vehicular.CollisionObstaclesCollector) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.CollisionObstaclesCollector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "disable(self: Vehicular.CollisionObstaclesCollector) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.CollisionObstaclesCollector.reattachCompound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reattachCompound(self: Vehicular.CollisionObstaclesCollector, arg0: Compound) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.CollisionObstaclesCollector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reattachCompound(self: Vehicular.CollisionObstaclesCollector, arg0: Compound) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.CollisionObstaclesCollector.setActivePostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setActivePostmortem(self: Vehicular.CollisionObstaclesCollector, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.CollisionObstaclesCollector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setActivePostmortem(self: Vehicular.CollisionObstaclesCollector, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.CollisionObstaclesCollector.setLodLink

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLodLink(self: Vehicular.CollisionObstaclesCollector, arg0: ) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.CollisionObstaclesCollector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLodLink(self: Vehicular.CollisionObstaclesCollector, arg0: ) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.CollisionObstaclesCollector.setLodSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLodSettings(self: Vehicular.CollisionObstaclesCollector, arg0: LodSettings) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.CollisionObstaclesCollector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLodSettings(self: Vehicular.CollisionObstaclesCollector, arg0: LodSettings) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.CompositeTrack

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "adjustTrackThickness", 
    "connectedWheels", 
    "createDebris", 
    "disableTrack", 
    "forceSendWheelScrollLinks", 
    "isLeft", 
    "setLodLink", 
    "trackThickness"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.CompositeTrack.adjustTrackThickness

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

adjustTrackThickness(self: Vehicular.CompositeTrack, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.CompositeTrack", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "adjustTrackThickness(self: Vehicular.CompositeTrack, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.CompositeTrack.connectedWheels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.CompositeTrack"
}

### Vehicular.CompositeTrack.createDebris

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

createDebris(self: Vehicular.CompositeTrack, arg0: CGF.CommandQueue, arg1: cgf::GameObject, arg2: Vector3, arg3: BigWorld.WGVehicleFilter, arg4: BW::PhysicalDestroyedTrackConfig, arg5: unicode, arg6: bool) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.CompositeTrack", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "createDebris(self: Vehicular.CompositeTrack, arg0: CGF.CommandQueue, arg1: cgf::GameObject, arg2: Vector3, arg3: BigWorld.WGVehicleFilter, arg4: BW::PhysicalDestroyedTrackConfig, arg5: unicode, arg6: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.CompositeTrack.disableTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

disableTrack(self: Vehicular.CompositeTrack, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.CompositeTrack", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "disableTrack(self: Vehicular.CompositeTrack, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.CompositeTrack.forceSendWheelScrollLinks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

forceSendWheelScrollLinks(self: Vehicular.CompositeTrack, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.CompositeTrack", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "forceSendWheelScrollLinks(self: Vehicular.CompositeTrack, arg0: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.CompositeTrack.isLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.CompositeTrack"
}

### Vehicular.CompositeTrack.setLodLink

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLodLink(self: Vehicular.CompositeTrack, arg0: cgf::link::DataLink<BW::LodProcessing::LodState,void>) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.CompositeTrack", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLodLink(self: Vehicular.CompositeTrack, arg0: cgf::link::DataLink<BW::LodProcessing::LodState,void>) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.CompositeTrack.trackThickness

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.CompositeTrack"
}

### Vehicular.ContinuousBurstEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IEvent"
  ]
}

### Vehicular.DataLinks::PyDataLink<BW::LodProcessing::LodState>

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Vehicular.DataLinks::PyDataLink<std::vector<std::string>>

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Vehicular.DetailedEngineState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "engineState", 
    "gear2", 
    "gear3", 
    "gearNum", 
    "gearNum_gen", 
    "gearUp", 
    "mode", 
    "mode_gen", 
    "onEngineStart", 
    "onEngineStart_gen", 
    "onGearUpCbk", 
    "onGearUpCbk_gen", 
    "onStateChanged_gen", 
    "physicGearLink", 
    "physicLoad", 
    "physicRPMLink", 
    "relativeRPM", 
    "relativeSpeed", 
    "roatationRelSpeed", 
    "rotationSpeed", 
    "rotationSpeedLink", 
    "roughnessValue", 
    "rpm", 
    "rpmPhysicAbs", 
    "rpmPhysicRel", 
    "rpm_gen", 
    "setUpdatePeriod", 
    "setVehicleParams", 
    "startEngineWithDelay", 
    "starting", 
    "throttle", 
    "vehicleMatrixLink", 
    "vehicleSpeedLink"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.DetailedEngineState.engineState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.DetailedEngineState"
}

### Vehicular.DetailedEngineState.gear2

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.DetailedEngineState"
}

### Vehicular.DetailedEngineState.gear3

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.DetailedEngineState"
}

### Vehicular.DetailedEngineState.gearNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.DetailedEngineState"
}

### Vehicular.DetailedEngineState.gearNum_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

gearNum_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<int>


Attributes JSON:
{
  "owner_class": "Vehicular.DetailedEngineState", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "gearNum_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<int>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.DetailedEngineState.gearUp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.DetailedEngineState"
}

### Vehicular.DetailedEngineState.mode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.DetailedEngineState"
}

### Vehicular.DetailedEngineState.mode_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

mode_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<int>


Attributes JSON:
{
  "owner_class": "Vehicular.DetailedEngineState", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "mode_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<int>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.DetailedEngineState.onEngineStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.DetailedEngineState"
}

### Vehicular.DetailedEngineState.onEngineStart_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onEngineStart_gen(arg0: BW::ScriptObject) -> cgf::script::link::DataLink<cgf::Event<void> & __ptr64>


Attributes JSON:
{
  "owner_class": "Vehicular.DetailedEngineState", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "onEngineStart_gen(arg0: BW::ScriptObject) -> cgf::script::link::DataLink<cgf::Event<void> & __ptr64>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.DetailedEngineState.onGearUpCbk

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.DetailedEngineState"
}

### Vehicular.DetailedEngineState.onGearUpCbk_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onGearUpCbk_gen(arg0: BW::ScriptObject) -> cgf::script::link::DataLink<cgf::Event<void> & __ptr64>


Attributes JSON:
{
  "owner_class": "Vehicular.DetailedEngineState", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "onGearUpCbk_gen(arg0: BW::ScriptObject) -> cgf::script::link::DataLink<cgf::Event<void> & __ptr64>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.DetailedEngineState.onStateChanged_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onStateChanged_gen(arg0: BW::ScriptObject) -> cgf::script::link::DataLink<cgf::Event<BW::DetailedEngineState::StateChangedArgs> & __ptr64>


Attributes JSON:
{
  "owner_class": "Vehicular.DetailedEngineState", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "onStateChanged_gen(arg0: BW::ScriptObject) -> cgf::script::link::DataLink<cgf::Event<BW::DetailedEngineState::StateChangedArgs> & __ptr64>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.DetailedEngineState.physicGearLink

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.DetailedEngineState"
}

### Vehicular.DetailedEngineState.physicLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.DetailedEngineState"
}

### Vehicular.DetailedEngineState.physicRPMLink

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.DetailedEngineState"
}

### Vehicular.DetailedEngineState.relativeRPM

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.DetailedEngineState"
}

### Vehicular.DetailedEngineState.relativeSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.DetailedEngineState"
}

### Vehicular.DetailedEngineState.roatationRelSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.DetailedEngineState"
}

### Vehicular.DetailedEngineState.rotationSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.DetailedEngineState"
}

### Vehicular.DetailedEngineState.rotationSpeedLink

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.DetailedEngineState"
}

### Vehicular.DetailedEngineState.roughnessValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.DetailedEngineState"
}

### Vehicular.DetailedEngineState.rpm

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.DetailedEngineState"
}

### Vehicular.DetailedEngineState.rpmPhysicAbs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.DetailedEngineState"
}

### Vehicular.DetailedEngineState.rpmPhysicRel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.DetailedEngineState"
}

### Vehicular.DetailedEngineState.rpm_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

rpm_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<float>


Attributes JSON:
{
  "owner_class": "Vehicular.DetailedEngineState", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "rpm_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<float>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.DetailedEngineState.setUpdatePeriod

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setUpdatePeriod(self: Vehicular.DetailedEngineState, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.DetailedEngineState", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setUpdatePeriod(self: Vehicular.DetailedEngineState, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.DetailedEngineState.setVehicleParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVehicleParams(self: Vehicular.DetailedEngineState, arg0: float, arg1: float, arg2: float, arg3: float, arg4: float, arg5: float, arg6: bool) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.DetailedEngineState", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVehicleParams(self: Vehicular.DetailedEngineState, arg0: float, arg1: float, arg2: float, arg3: float, arg4: float, arg5: float, arg6: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.DetailedEngineState.startEngineWithDelay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

startEngineWithDelay(self: Vehicular.DetailedEngineState, arg0: float, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.DetailedEngineState", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "startEngineWithDelay(self: Vehicular.DetailedEngineState, arg0: float, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.DetailedEngineState.starting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.DetailedEngineState"
}

### Vehicular.DetailedEngineState.throttle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.DetailedEngineState"
}

### Vehicular.DetailedEngineState.vehicleMatrixLink

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.DetailedEngineState"
}

### Vehicular.DetailedEngineState.vehicleSpeedLink

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.DetailedEngineState"
}

### Vehicular.DetailedGunState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "activeGuns", 
    "animatedGuns", 
    "isGunActive", 
    "isGunAnimated"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.DetailedGunState.activeGuns

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.DetailedGunState"
}

### Vehicular.DetailedGunState.animatedGuns

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.DetailedGunState"
}

### Vehicular.DetailedGunState.isGunActive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isGunActive(self: Vehicular.DetailedGunState, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "Vehicular.DetailedGunState", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isGunActive(self: Vehicular.DetailedGunState, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### Vehicular.DetailedGunState.isGunAnimated

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isGunAnimated(self: Vehicular.DetailedGunState, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "Vehicular.DetailedGunState", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isGunAnimated(self: Vehicular.DetailedGunState, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### Vehicular.DirtComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getHandlers", 
    "init", 
    "setBase", 
    "update"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.DirtComponent.getHandlers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getHandlers(self: Vehicular.DirtComponent) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "Vehicular.DirtComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getHandlers(self: Vehicular.DirtComponent) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### Vehicular.DirtComponent.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

init(self: Vehicular.DirtComponent, arg0: BW::ScriptObject, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.DirtComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "init(self: Vehicular.DirtComponent, arg0: BW::ScriptObject, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.DirtComponent.setBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setBase(self: Vehicular.DirtComponent) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.DirtComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setBase(self: Vehicular.DirtComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.DirtComponent.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: Vehicular.DirtComponent, arg0: float, arg1: float, arg2: float, arg3: int, arg4: int, arg5: float) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.DirtComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "update(self: Vehicular.DirtComponent, arg0: float, arg1: float, arg2: float, arg3: int, arg4: int, arg5: float) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.DistanceToCannonGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.FireRateChangedEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IEvent"
  ]
}

### Vehicular.FlagComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "allowTransparency", 
    "vehicleSpeedLink"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.FlagComponent.allowTransparency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

allowTransparency(self: Vehicular.FlagComponent, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.FlagComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "allowTransparency(self: Vehicular.FlagComponent, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.FlagComponent.vehicleSpeedLink

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.FlagComponent"
}

### Vehicular.FlyingInfoProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "isFlying", 
    "isFlying_gen", 
    "isLeftSideFlying", 
    "isLeftSideFlying_gen", 
    "isRightSideFlying", 
    "isRightSideFlying_gen", 
    "setData"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.FlyingInfoProvider.isFlying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.FlyingInfoProvider"
}

### Vehicular.FlyingInfoProvider.isFlying_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFlying_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>


Attributes JSON:
{
  "owner_class": "Vehicular.FlyingInfoProvider", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isFlying_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.FlyingInfoProvider.isLeftSideFlying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.FlyingInfoProvider"
}

### Vehicular.FlyingInfoProvider.isLeftSideFlying_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isLeftSideFlying_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>


Attributes JSON:
{
  "owner_class": "Vehicular.FlyingInfoProvider", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isLeftSideFlying_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.FlyingInfoProvider.isRightSideFlying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.FlyingInfoProvider"
}

### Vehicular.FlyingInfoProvider.isRightSideFlying_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isRightSideFlying_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>


Attributes JSON:
{
  "owner_class": "Vehicular.FlyingInfoProvider", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isRightSideFlying_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.FlyingInfoProvider.setData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setData(self: Vehicular.FlyingInfoProvider, arg0: object, arg1: object) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.FlyingInfoProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setData(self: Vehicular.FlyingInfoProvider, arg0: object, arg1: object) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.FrictionAudition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "processFriction", 
    "setVehicleMatrix"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.FrictionAudition.processFriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

processFriction(self: Vehicular.FrictionAudition, arg0: int, arg1: Vector3, arg2: int) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.FrictionAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "processFriction(self: Vehicular.FrictionAudition, arg0: int, arg1: Vector3, arg2: int) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.FrictionAudition.setVehicleMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVehicleMatrix(self: Vehicular.FrictionAudition, arg0: Math.MatrixProvider) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.FrictionAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVehicleMatrix(self: Vehicular.FrictionAudition, arg0: Math.MatrixProvider) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GearBox

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "gear", 
    "rpm", 
    "setGearBoxParams", 
    "vehicleSpeedLink"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.GearBox.gear

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.GearBox"
}

### Vehicular.GearBox.rpm

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.GearBox"
}

### Vehicular.GearBox.setGearBoxParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setGearBoxParams(self: Vehicular.GearBox, arg0: float, arg1: float, arg2: float, arg3: float, arg4: GearBoxShiftMap) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.GearBox", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setGearBoxParams(self: Vehicular.GearBox, arg0: float, arg1: float, arg2: float, arg3: float, arg4: GearBoxShiftMap) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GearBox.vehicleSpeedLink

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.GearBox"
}

### Vehicular.GeneralWheelsAnimator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "activePostmortem", 
    "activePostmortem_gen", 
    "connectVehicleFashion", 
    "createCollision", 
    "getTraceConfigs", 
    "getWheelNodeNames", 
    "getWheelWorldTransform", 
    "getWheelsSpeed", 
    "isWheelDeflatable", 
    "overrideScrollDataLink", 
    "overrideSteeringDataLink", 
    "reattachToCrash", 
    "relinkTrack", 
    "removeScrollProcessors", 
    "scrollLinksRequired", 
    "scrollLinksRequired_gen", 
    "setLodLink", 
    "setLodSettings", 
    "setWheelsLinks", 
    "unlinkFromTrack", 
    "wheelIsFlying"
  ], 
  "bases": [
    "CGF.IComponent", 
    "Vehicular.IWheelsDataProvider"
  ]
}

### Vehicular.GeneralWheelsAnimator.activePostmortem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.GeneralWheelsAnimator"
}

### Vehicular.GeneralWheelsAnimator.activePostmortem_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

activePostmortem_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "activePostmortem_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimator.connectVehicleFashion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

connectVehicleFashion(self: Vehicular.GeneralWheelsAnimator, arg0: BigWorld.WGVehicleFashion) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "connectVehicleFashion(self: Vehicular.GeneralWheelsAnimator, arg0: BigWorld.WGVehicleFashion) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimator.createCollision

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

createCollision(self: Vehicular.GeneralWheelsAnimator, arg0: BW::ScriptObjectBasePtr<BW::PyGeneralWheelsAnimatorConfig,BW::SmartPointer<BW::PyGeneralWheelsAnimatorConfig> >, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "createCollision(self: Vehicular.GeneralWheelsAnimator, arg0: BW::ScriptObjectBasePtr<BW::PyGeneralWheelsAnimatorConfig,BW::SmartPointer<BW::PyGeneralWheelsAnimatorConfig> >, arg1: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimator.getTraceConfigs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getTraceConfigs(self: Vehicular.GeneralWheelsAnimator) -> List[TraceConfig]


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getTraceConfigs(self: Vehicular.GeneralWheelsAnimator) -> List[TraceConfig]\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimator.getWheelNodeNames

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getWheelNodeNames(self: Vehicular.GeneralWheelsAnimator) -> List[unicode]


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getWheelNodeNames(self: Vehicular.GeneralWheelsAnimator) -> List[unicode]\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimator.getWheelWorldTransform

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getWheelWorldTransform(self: Vehicular.GeneralWheelsAnimator, arg0: int) -> Matrix


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getWheelWorldTransform(self: Vehicular.GeneralWheelsAnimator, arg0: int) -> Matrix\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimator.getWheelsSpeed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getWheelsSpeed(self: Vehicular.GeneralWheelsAnimator) -> List[float]


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getWheelsSpeed(self: Vehicular.GeneralWheelsAnimator) -> List[float]\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimator.isWheelDeflatable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isWheelDeflatable(self: Vehicular.GeneralWheelsAnimator, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isWheelDeflatable(self: Vehicular.GeneralWheelsAnimator, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimator.overrideScrollDataLink

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

overrideScrollDataLink(self: Vehicular.GeneralWheelsAnimator, arg0: , arg1: ) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "overrideScrollDataLink(self: Vehicular.GeneralWheelsAnimator, arg0: , arg1: ) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimator.overrideSteeringDataLink

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

overrideSteeringDataLink(self: Vehicular.GeneralWheelsAnimator, arg0: List[]) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "overrideSteeringDataLink(self: Vehicular.GeneralWheelsAnimator, arg0: List[]) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimator.reattachToCrash

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reattachToCrash(self: Vehicular.GeneralWheelsAnimator, arg0: Compound, arg1: BigWorld.WGVehicleFashion) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reattachToCrash(self: Vehicular.GeneralWheelsAnimator, arg0: Compound, arg1: BigWorld.WGVehicleFashion) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimator.relinkTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

relinkTrack(self: Vehicular.GeneralWheelsAnimator, arg0: int, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "relinkTrack(self: Vehicular.GeneralWheelsAnimator, arg0: int, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimator.removeScrollProcessors

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeScrollProcessors(self: Vehicular.GeneralWheelsAnimator) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeScrollProcessors(self: Vehicular.GeneralWheelsAnimator) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimator.scrollLinksRequired

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.GeneralWheelsAnimator"
}

### Vehicular.GeneralWheelsAnimator.scrollLinksRequired_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scrollLinksRequired_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "scrollLinksRequired_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimator.setLodLink

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLodLink(self: Vehicular.GeneralWheelsAnimator, arg0: ) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLodLink(self: Vehicular.GeneralWheelsAnimator, arg0: ) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimator.setLodSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLodSettings(self: Vehicular.GeneralWheelsAnimator, arg0: LodSettings) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLodSettings(self: Vehicular.GeneralWheelsAnimator, arg0: LodSettings) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimator.setWheelsLinks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setWheelsLinks(self: Vehicular.GeneralWheelsAnimator, arg0: List[], arg1: List[]) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setWheelsLinks(self: Vehicular.GeneralWheelsAnimator, arg0: List[], arg1: List[]) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimator.unlinkFromTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

unlinkFromTrack(self: Vehicular.GeneralWheelsAnimator, arg0: int, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "unlinkFromTrack(self: Vehicular.GeneralWheelsAnimator, arg0: int, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimator.wheelIsFlying

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

wheelIsFlying(self: Vehicular.GeneralWheelsAnimator, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "wheelIsFlying(self: Vehicular.GeneralWheelsAnimator, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimatorConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "getHasTrackWithinTrack", 
    "getNonTrackWheelNodeNames", 
    "getNonTrackWheelsCount", 
    "getRadius", 
    "getSteerableWheelsCount", 
    "getWheelNodeNames", 
    "getWheelsCount", 
    "getXOffset", 
    "isNonTrackWheel", 
    "isWheeledVehicle", 
    "save"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Vehicular.GeneralWheelsAnimatorConfig.getHasTrackWithinTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getHasTrackWithinTrack(self: Vehicular.GeneralWheelsAnimatorConfig) -> bool


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimatorConfig", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getHasTrackWithinTrack(self: Vehicular.GeneralWheelsAnimatorConfig) -> bool\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimatorConfig.getNonTrackWheelNodeNames

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getNonTrackWheelNodeNames(self: Vehicular.GeneralWheelsAnimatorConfig) -> List[unicode]


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimatorConfig", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getNonTrackWheelNodeNames(self: Vehicular.GeneralWheelsAnimatorConfig) -> List[unicode]\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimatorConfig.getNonTrackWheelsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getNonTrackWheelsCount(self: Vehicular.GeneralWheelsAnimatorConfig) -> int


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimatorConfig", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getNonTrackWheelsCount(self: Vehicular.GeneralWheelsAnimatorConfig) -> int\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimatorConfig.getRadius

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getRadius(self: Vehicular.GeneralWheelsAnimatorConfig, arg0: unicode) -> float


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimatorConfig", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getRadius(self: Vehicular.GeneralWheelsAnimatorConfig, arg0: unicode) -> float\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimatorConfig.getSteerableWheelsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getSteerableWheelsCount(self: Vehicular.GeneralWheelsAnimatorConfig) -> int


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimatorConfig", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getSteerableWheelsCount(self: Vehicular.GeneralWheelsAnimatorConfig) -> int\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimatorConfig.getWheelNodeNames

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getWheelNodeNames(self: Vehicular.GeneralWheelsAnimatorConfig) -> List[unicode]


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimatorConfig", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getWheelNodeNames(self: Vehicular.GeneralWheelsAnimatorConfig) -> List[unicode]\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimatorConfig.getWheelsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getWheelsCount(self: Vehicular.GeneralWheelsAnimatorConfig) -> int


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimatorConfig", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getWheelsCount(self: Vehicular.GeneralWheelsAnimatorConfig) -> int\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimatorConfig.getXOffset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getXOffset(self: Vehicular.GeneralWheelsAnimatorConfig, arg0: unicode) -> float


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimatorConfig", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getXOffset(self: Vehicular.GeneralWheelsAnimatorConfig, arg0: unicode) -> float\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimatorConfig.isNonTrackWheel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isNonTrackWheel(self: Vehicular.GeneralWheelsAnimatorConfig, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimatorConfig", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isNonTrackWheel(self: Vehicular.GeneralWheelsAnimatorConfig, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimatorConfig.isWheeledVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isWheeledVehicle(self: Vehicular.GeneralWheelsAnimatorConfig) -> bool


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimatorConfig", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isWheeledVehicle(self: Vehicular.GeneralWheelsAnimatorConfig) -> bool\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimatorConfig.save

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

save(self: Vehicular.GeneralWheelsAnimatorConfig, arg0: ResMgr.DataSection) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.GeneralWheelsAnimatorConfig", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "save(self: Vehicular.GeneralWheelsAnimatorConfig, arg0: ResMgr.DataSection) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.GeneralWheelsAnimatorSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.ISystem"
  ]
}

### Vehicular.GunAudition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isPlayer"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.GunAudition.isPlayer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.GunAudition"
}

### Vehicular.GunInstallationComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.GunRotatorAudition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "damaged", 
    "maxTurretRotationSpeed", 
    "vehicleMatrixLink"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.GunRotatorAudition.damaged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.GunRotatorAudition"
}

### Vehicular.GunRotatorAudition.maxTurretRotationSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.GunRotatorAudition"
}

### Vehicular.GunRotatorAudition.vehicleMatrixLink

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.GunRotatorAudition"
}

### Vehicular.HaxapodMovementLegComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onLegMovementFinished"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.HaxapodMovementLegComponent.onLegMovementFinished

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.HaxapodMovementLegComponent"
}

### Vehicular.IWheelsDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Vehicular.LegMovementEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "add", 
    "invoke", 
    "remove"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Vehicular.LegMovementEvent.add

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

add(self: Vehicular.LegMovementEvent, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.LegMovementEvent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "add(self: Vehicular.LegMovementEvent, arg0: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.LegMovementEvent.invoke

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invoke(self: Vehicular.LegMovementEvent, arg0: BW::HaxapodMovementLegComponent, arg1: Vector3) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.LegMovementEvent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invoke(self: Vehicular.LegMovementEvent, arg0: BW::HaxapodMovementLegComponent, arg1: Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.LegMovementEvent.remove

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

remove(self: Vehicular.LegMovementEvent, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.LegMovementEvent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "remove(self: Vehicular.LegMovementEvent, arg0: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.LeveredSuspension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "activePostmortem", 
    "activePostmortem_gen", 
    "reattachCompound", 
    "setLiftMode", 
    "setupLodLink", 
    "setupLodSettings"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.LeveredSuspension.activePostmortem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.LeveredSuspension"
}

### Vehicular.LeveredSuspension.activePostmortem_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

activePostmortem_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>


Attributes JSON:
{
  "owner_class": "Vehicular.LeveredSuspension", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "activePostmortem_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.LeveredSuspension.reattachCompound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reattachCompound(self: Vehicular.LeveredSuspension, arg0: Compound) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.LeveredSuspension", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reattachCompound(self: Vehicular.LeveredSuspension, arg0: Compound) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.LeveredSuspension.setLiftMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLiftMode(self: Vehicular.LeveredSuspension, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.LeveredSuspension", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLiftMode(self: Vehicular.LeveredSuspension, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.LeveredSuspension.setupLodLink

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setupLodLink(self: Vehicular.LeveredSuspension, arg0: ) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.LeveredSuspension", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setupLodLink(self: Vehicular.LeveredSuspension, arg0: ) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.LeveredSuspension.setupLodSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setupLodSettings(self: Vehicular.LeveredSuspension, arg0: LodSettings) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.LeveredSuspension", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setupLodSettings(self: Vehicular.LeveredSuspension, arg0: LodSettings) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.LinkedNodesPitchAnimator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.LodCalculator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "isTopPriority", 
    "lodDistance", 
    "lodDistance_gen", 
    "lodGroup", 
    "lodStateLink", 
    "lodStateLink_gen", 
    "priority", 
    "priority_gen", 
    "setupPosition"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.LodCalculator.isTopPriority

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.LodCalculator"
}

### Vehicular.LodCalculator.lodDistance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.LodCalculator"
}

### Vehicular.LodCalculator.lodDistance_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

lodDistance_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<float>


Attributes JSON:
{
  "owner_class": "Vehicular.LodCalculator", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "lodDistance_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<float>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.LodCalculator.lodGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.LodCalculator"
}

### Vehicular.LodCalculator.lodStateLink

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.LodCalculator"
}

### Vehicular.LodCalculator.lodStateLink_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

lodStateLink_gen(arg0: BW::ScriptObject) -> cgf::script::link::DataLink<BW::LodProcessing::LodState const & __ptr64>


Attributes JSON:
{
  "owner_class": "Vehicular.LodCalculator", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "lodStateLink_gen(arg0: BW::ScriptObject) -> cgf::script::link::DataLink<BW::LodProcessing::LodState const & __ptr64>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.LodCalculator.priority

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.LodCalculator"
}

### Vehicular.LodCalculator.priority_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

priority_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<unsigned int>


Attributes JSON:
{
  "owner_class": "Vehicular.LodCalculator", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "priority_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<unsigned int>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.LodCalculator.setupPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setupPosition(self: Vehicular.LodCalculator, arg0: ) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.LodCalculator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setupPosition(self: Vehicular.LodCalculator, arg0: ) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.MultiShotEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IEvent"
  ]
}

### Vehicular.OnPlayerInZoneComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "enterReactionID", 
    "exitReactionID", 
    "prefabPath"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.OnPlayerInZoneComponent.enterReactionID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.OnPlayerInZoneComponent"
}

### Vehicular.OnPlayerInZoneComponent.exitReactionID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.OnPlayerInZoneComponent"
}

### Vehicular.OnPlayerInZoneComponent.prefabPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.OnPlayerInZoneComponent"
}

### Vehicular.PhysicalDestroyedTrack

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.PhysicalDestroyedTrackConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Vehicular.PhysicalTrack

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "inited", 
    "inited_gen"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.PhysicalTrack.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.PhysicalTrack"
}

### Vehicular.PhysicalTrack.inited_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

inited_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>


Attributes JSON:
{
  "owner_class": "Vehicular.PhysicalTrack", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "inited_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.PhysicalTrackBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "createLoader", 
    "save"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Vehicular.PhysicalTrackBuilder.createLoader

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

createLoader(self: Vehicular.PhysicalTrackBuilder, arg0: int, arg1: unicode, arg2: unicode) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "Vehicular.PhysicalTrackBuilder", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "createLoader(self: Vehicular.PhysicalTrackBuilder, arg0: int, arg1: unicode, arg2: unicode) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### Vehicular.PhysicalTrackBuilder.save

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

save(self: Vehicular.PhysicalTrackBuilder, arg0: ResMgr.DataSection) -> bool


Attributes JSON:
{
  "owner_class": "Vehicular.PhysicalTrackBuilder", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "save(self: Vehicular.PhysicalTrackBuilder, arg0: ResMgr.DataSection) -> bool\n", 
    "kind": "native_callable"
  }
}

### Vehicular.PhysicalTrackCreationData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Vehicular.PyPhysicalTrackData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isValid", 
    "trackThickness"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Vehicular.PyPhysicalTrackData.isValid

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isValid(self: Vehicular.PyPhysicalTrackData) -> bool


Attributes JSON:
{
  "owner_class": "Vehicular.PyPhysicalTrackData", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isValid(self: Vehicular.PyPhysicalTrackData) -> bool\n", 
    "kind": "native_callable"
  }
}

### Vehicular.PyPhysicalTrackData.trackThickness

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.PyPhysicalTrackData"
}

### Vehicular.PyPhysicalTrackLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "name"
  ], 
  "bases": [
    "BigWorld.CustomRefLoader"
  ]
}

### Vehicular.PyPhysicalTrackLoader.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.PyPhysicalTrackLoader"
}

### Vehicular.RecoilComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "recoil"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.RecoilComponent.recoil

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

recoil(self: Vehicular.RecoilComponent) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.RecoilComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "recoil(self: Vehicular.RecoilComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.RemainingAmmoClipPercentGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.SiegeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onSiegeStateChanged"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.SiegeState.onSiegeStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onSiegeStateChanged(self: Vehicular.SiegeState, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.SiegeState", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "onSiegeStateChanged(self: Vehicular.SiegeState, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.SimpleTrack

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.SimpleTrackCreationData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Vehicular.SingleShotEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IEvent"
  ]
}

### Vehicular.SplineTrack

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.SplineTrackCreationData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Vehicular.StringVector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "append", 
    "clear", 
    "count", 
    "extend", 
    "insert", 
    "pop", 
    "remove"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Vehicular.StringVector.append

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

append(self: List[unicode], x: unicode) -> None

Add an item to the end of the list


Attributes JSON:
{
  "owner_class": "Vehicular.StringVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "append(self: List[unicode], x: unicode) -> None\n\nAdd an item to the end of the list\n", 
    "kind": "native_callable"
  }
}

### Vehicular.StringVector.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: List[unicode]) -> None

Clear the contents


Attributes JSON:
{
  "owner_class": "Vehicular.StringVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clear(self: List[unicode]) -> None\n\nClear the contents\n", 
    "kind": "native_callable"
  }
}

### Vehicular.StringVector.count

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

count(self: List[unicode], x: unicode) -> int

Return the number of times ``x`` appears in the list


Attributes JSON:
{
  "owner_class": "Vehicular.StringVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "count(self: List[unicode], x: unicode) -> int\n\nReturn the number of times ``x`` appears in the list\n", 
    "kind": "native_callable"
  }
}

### Vehicular.StringVector.extend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

extend(*args, **kwargs)
Overloaded function.

1. extend(self: List[unicode], L: List[unicode]) -> None

Extend the list by appending all the items in the given list

2. extend(self: List[unicode], L: iterable) -> None

Extend the list by appending all the items in the given list


Attributes JSON:
{
  "owner_class": "Vehicular.StringVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "extend(*args, **kwargs)\nOverloaded function.\n\n1. extend(self: List[unicode], L: List[unicode]) -> None\n\nExtend the list by appending all the items in the given list\n\n2. extend(self: List[unicode], L: iterable) -> None\n\nExtend the list by appending all the items in the given list\n", 
    "kind": "native_callable"
  }
}

### Vehicular.StringVector.insert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

insert(self: List[unicode], i: int, x: unicode) -> None

Insert an item at a given position.


Attributes JSON:
{
  "owner_class": "Vehicular.StringVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "insert(self: List[unicode], i: int, x: unicode) -> None\n\nInsert an item at a given position.\n", 
    "kind": "native_callable"
  }
}

### Vehicular.StringVector.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pop(*args, **kwargs)
Overloaded function.

1. pop(self: List[unicode]) -> unicode

Remove and return the last item

2. pop(self: List[unicode], i: int) -> unicode

Remove and return the item at index ``i``


Attributes JSON:
{
  "owner_class": "Vehicular.StringVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "pop(*args, **kwargs)\nOverloaded function.\n\n1. pop(self: List[unicode]) -> unicode\n\nRemove and return the last item\n\n2. pop(self: List[unicode], i: int) -> unicode\n\nRemove and return the item at index ``i``\n", 
    "kind": "native_callable"
  }
}

### Vehicular.StringVector.remove

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

remove(self: List[unicode], x: unicode) -> None

Remove the first item from the list whose value is x. It is an error if there is no such item.


Attributes JSON:
{
  "owner_class": "Vehicular.StringVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "remove(self: List[unicode], x: unicode) -> None\n\nRemove the first item from the list whose value is x. It is an error if there is no such item.\n", 
    "kind": "native_callable"
  }
}

### Vehicular.Suspension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "activePostmortem", 
    "activePostmortem_gen", 
    "addGroundNode", 
    "addGroundNodesGroup", 
    "forceCorrectionRecalculation", 
    "hasGroundNodes", 
    "hasGroundNodes_gen", 
    "isFlying", 
    "isFlying_gen", 
    "isLeftSideFlying", 
    "isLeftSideFlying_gen", 
    "isRightSideFlying", 
    "isRightSideFlying_gen", 
    "reattachCompound", 
    "removeGroundNodes", 
    "setLiftMode", 
    "setLodLink", 
    "setLodSettings", 
    "setParameters", 
    "stopAnimating"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.Suspension.activePostmortem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.Suspension"
}

### Vehicular.Suspension.activePostmortem_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

activePostmortem_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>


Attributes JSON:
{
  "owner_class": "Vehicular.Suspension", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "activePostmortem_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.Suspension.addGroundNode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addGroundNode(self: Vehicular.Suspension, arg0: unicode, arg1: bool, arg2: float, arg3: float, arg4: unicode, arg5: int, arg6: bool) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.Suspension", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addGroundNode(self: Vehicular.Suspension, arg0: unicode, arg1: bool, arg2: float, arg3: float, arg4: unicode, arg5: int, arg6: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.Suspension.addGroundNodesGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addGroundNodesGroup(self: Vehicular.Suspension, arg0: List[unicode], arg1: bool, arg2: float, arg3: float, arg4: List[unicode], arg5: int, arg6: bool) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.Suspension", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addGroundNodesGroup(self: Vehicular.Suspension, arg0: List[unicode], arg1: bool, arg2: float, arg3: float, arg4: List[unicode], arg5: int, arg6: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.Suspension.forceCorrectionRecalculation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

forceCorrectionRecalculation(self: Vehicular.Suspension) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.Suspension", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "forceCorrectionRecalculation(self: Vehicular.Suspension) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.Suspension.hasGroundNodes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.Suspension"
}

### Vehicular.Suspension.hasGroundNodes_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

hasGroundNodes_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>


Attributes JSON:
{
  "owner_class": "Vehicular.Suspension", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "hasGroundNodes_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.Suspension.isFlying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.Suspension"
}

### Vehicular.Suspension.isFlying_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFlying_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>


Attributes JSON:
{
  "owner_class": "Vehicular.Suspension", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isFlying_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.Suspension.isLeftSideFlying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.Suspension"
}

### Vehicular.Suspension.isLeftSideFlying_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isLeftSideFlying_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>


Attributes JSON:
{
  "owner_class": "Vehicular.Suspension", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isLeftSideFlying_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.Suspension.isRightSideFlying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.Suspension"
}

### Vehicular.Suspension.isRightSideFlying_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isRightSideFlying_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>


Attributes JSON:
{
  "owner_class": "Vehicular.Suspension", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isRightSideFlying_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.Suspension.reattachCompound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reattachCompound(self: Vehicular.Suspension, arg0: Compound) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.Suspension", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reattachCompound(self: Vehicular.Suspension, arg0: Compound) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.Suspension.removeGroundNodes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeGroundNodes(self: Vehicular.Suspension) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.Suspension", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeGroundNodes(self: Vehicular.Suspension) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.Suspension.setLiftMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLiftMode(self: Vehicular.Suspension, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.Suspension", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLiftMode(self: Vehicular.Suspension, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.Suspension.setLodLink

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLodLink(self: Vehicular.Suspension, arg0: ) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.Suspension", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLodLink(self: Vehicular.Suspension, arg0: ) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.Suspension.setLodSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLodSettings(self: Vehicular.Suspension, arg0: LodSettings) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.Suspension", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLodSettings(self: Vehicular.Suspension, arg0: LodSettings) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.Suspension.setParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setParameters(self: Vehicular.Suspension, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.Suspension", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setParameters(self: Vehicular.Suspension, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.Suspension.stopAnimating

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stopAnimating(self: Vehicular.Suspension, arg0: bool, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.Suspension", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stopAnimating(self: Vehicular.Suspension, arg0: bool, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.SuspensionSound

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "angleLimitValue", 
    "bodyMatrix", 
    "lodLink", 
    "lodSetting", 
    "setSoundObject", 
    "setSoundsForState", 
    "vehicleMatrix", 
    "vehicleState"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.SuspensionSound.angleLimitValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.SuspensionSound"
}

### Vehicular.SuspensionSound.bodyMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.SuspensionSound"
}

### Vehicular.SuspensionSound.lodLink

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.SuspensionSound"
}

### Vehicular.SuspensionSound.lodSetting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.SuspensionSound"
}

### Vehicular.SuspensionSound.setSoundObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setSoundObject(self: Vehicular.SuspensionSound, arg0: BW::PySoundObject) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.SuspensionSound", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setSoundObject(self: Vehicular.SuspensionSound, arg0: BW::PySoundObject) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.SuspensionSound.setSoundsForState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setSoundsForState(self: Vehicular.SuspensionSound, arg0: unicode, arg1: unicode, arg2: unicode) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.SuspensionSound", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setSoundsForState(self: Vehicular.SuspensionSound, arg0: unicode, arg1: unicode, arg2: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.SuspensionSound.vehicleMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.SuspensionSound"
}

### Vehicular.SuspensionSound.vehicleState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.SuspensionSound"
}

### Vehicular.SwingingAnimator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "accelSwingingDirection", 
    "accelSwingingPeriod", 
    "lodLink", 
    "lodSetting", 
    "maxMovementSpeed", 
    "placingCompensationMatrix", 
    "receiveShotImpulse", 
    "setupPitchSwinging", 
    "setupRollSwinging", 
    "setupShotSwinging", 
    "worldMatrixGo"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.SwingingAnimator.accelSwingingDirection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.SwingingAnimator"
}

### Vehicular.SwingingAnimator.accelSwingingPeriod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.SwingingAnimator"
}

### Vehicular.SwingingAnimator.lodLink

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.SwingingAnimator"
}

### Vehicular.SwingingAnimator.lodSetting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.SwingingAnimator"
}

### Vehicular.SwingingAnimator.maxMovementSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.SwingingAnimator"
}

### Vehicular.SwingingAnimator.placingCompensationMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.SwingingAnimator"
}

### Vehicular.SwingingAnimator.receiveShotImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

receiveShotImpulse(self: Vehicular.SwingingAnimator, arg0: Vector3, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.SwingingAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "receiveShotImpulse(self: Vehicular.SwingingAnimator, arg0: Vector3, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.SwingingAnimator.setupPitchSwinging

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setupPitchSwinging(self: Vehicular.SwingingAnimator, arg0: float, arg1: float, arg2: float, arg3: float, arg4: float, arg5: float) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.SwingingAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setupPitchSwinging(self: Vehicular.SwingingAnimator, arg0: float, arg1: float, arg2: float, arg3: float, arg4: float, arg5: float) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.SwingingAnimator.setupRollSwinging

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setupRollSwinging(self: Vehicular.SwingingAnimator, arg0: float, arg1: float, arg2: float, arg3: float, arg4: float, arg5: float, arg6: float) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.SwingingAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setupRollSwinging(self: Vehicular.SwingingAnimator, arg0: float, arg1: float, arg2: float, arg3: float, arg4: float, arg5: float, arg6: float) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.SwingingAnimator.setupShotSwinging

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setupShotSwinging(self: Vehicular.SwingingAnimator, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.SwingingAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setupShotSwinging(self: Vehicular.SwingingAnimator, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.SwingingAnimator.worldMatrixGo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.SwingingAnimator"
}

### Vehicular.TankWheelsAnimator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "activePostmortem", 
    "activePostmortem_gen", 
    "addWheel", 
    "addWheelGroup", 
    "overrideScrollDataLink", 
    "overrideSteeringDataLink", 
    "removeScrollProcessors", 
    "scrollLinksRequired", 
    "scrollLinksRequired_gen", 
    "setLodLink", 
    "setLodSettings", 
    "setMovementInfo", 
    "setSplineTrackMovementData", 
    "stopAnimatingWheels", 
    "wheelIsFlying"
  ], 
  "bases": [
    "CGF.IComponent", 
    "Vehicular.IWheelsDataProvider"
  ]
}

### Vehicular.TankWheelsAnimator.activePostmortem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.TankWheelsAnimator"
}

### Vehicular.TankWheelsAnimator.activePostmortem_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

activePostmortem_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>


Attributes JSON:
{
  "owner_class": "Vehicular.TankWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "activePostmortem_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TankWheelsAnimator.addWheel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addWheel(self: Vehicular.TankWheelsAnimator, arg0: bool, arg1: float, arg2: unicode, arg3: bool, arg4: float) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.TankWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addWheel(self: Vehicular.TankWheelsAnimator, arg0: bool, arg1: float, arg2: unicode, arg3: bool, arg4: float) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TankWheelsAnimator.addWheelGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addWheelGroup(self: Vehicular.TankWheelsAnimator, arg0: bool, arg1: float, arg2: sequence) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.TankWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addWheelGroup(self: Vehicular.TankWheelsAnimator, arg0: bool, arg1: float, arg2: sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TankWheelsAnimator.overrideScrollDataLink

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

overrideScrollDataLink(self: Vehicular.TankWheelsAnimator, arg0: , arg1: ) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.TankWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "overrideScrollDataLink(self: Vehicular.TankWheelsAnimator, arg0: , arg1: ) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TankWheelsAnimator.overrideSteeringDataLink

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

overrideSteeringDataLink(self: Vehicular.TankWheelsAnimator, arg0: List[]) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.TankWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "overrideSteeringDataLink(self: Vehicular.TankWheelsAnimator, arg0: List[]) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TankWheelsAnimator.removeScrollProcessors

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeScrollProcessors(self: Vehicular.TankWheelsAnimator) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.TankWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeScrollProcessors(self: Vehicular.TankWheelsAnimator) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TankWheelsAnimator.scrollLinksRequired

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.TankWheelsAnimator"
}

### Vehicular.TankWheelsAnimator.scrollLinksRequired_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scrollLinksRequired_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>


Attributes JSON:
{
  "owner_class": "Vehicular.TankWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "scrollLinksRequired_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TankWheelsAnimator.setLodLink

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLodLink(self: Vehicular.TankWheelsAnimator, arg0: ) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.TankWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLodLink(self: Vehicular.TankWheelsAnimator, arg0: ) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TankWheelsAnimator.setLodSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLodSettings(self: Vehicular.TankWheelsAnimator, arg0: LodSettings) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.TankWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLodSettings(self: Vehicular.TankWheelsAnimator, arg0: LodSettings) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TankWheelsAnimator.setMovementInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMovementInfo(self: Vehicular.TankWheelsAnimator, arg0: Math.Vector4Provider) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.TankWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMovementInfo(self: Vehicular.TankWheelsAnimator, arg0: Math.Vector4Provider) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TankWheelsAnimator.setSplineTrackMovementData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setSplineTrackMovementData(self: Vehicular.TankWheelsAnimator, arg0: BigWorld.WGSplineTrack, arg1: BigWorld.WGSplineTrack) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.TankWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setSplineTrackMovementData(self: Vehicular.TankWheelsAnimator, arg0: BigWorld.WGSplineTrack, arg1: BigWorld.WGSplineTrack) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TankWheelsAnimator.stopAnimatingWheels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stopAnimatingWheels(self: Vehicular.TankWheelsAnimator, arg0: bool, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.TankWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stopAnimatingWheels(self: Vehicular.TankWheelsAnimator, arg0: bool, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TankWheelsAnimator.wheelIsFlying

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

wheelIsFlying(self: Vehicular.TankWheelsAnimator, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "Vehicular.TankWheelsAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "wheelIsFlying(self: Vehicular.TankWheelsAnimator, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TerrainMatKindSensor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "groundTypes", 
    "matKinds", 
    "setLodLink", 
    "setLodSettings"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.TerrainMatKindSensor.groundTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.TerrainMatKindSensor"
}

### Vehicular.TerrainMatKindSensor.matKinds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.TerrainMatKindSensor"
}

### Vehicular.TerrainMatKindSensor.setLodLink

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLodLink(self: Vehicular.TerrainMatKindSensor, arg0: ) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.TerrainMatKindSensor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLodLink(self: Vehicular.TerrainMatKindSensor, arg0: ) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TerrainMatKindSensor.setLodSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLodSettings(self: Vehicular.TerrainMatKindSensor, arg0: LodSettings) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.TerrainMatKindSensor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLodSettings(self: Vehicular.TerrainMatKindSensor, arg0: LodSettings) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TerrainMatKindSensorSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.ISystem"
  ]
}

### Vehicular.TessellationCollisionSensor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "activePostmortem", 
    "activePostmortem_gen", 
    "disable", 
    "reattachCompound", 
    "setActivePostmortem", 
    "setLodLink", 
    "setLodSettings"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.TessellationCollisionSensor.activePostmortem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.TessellationCollisionSensor"
}

### Vehicular.TessellationCollisionSensor.activePostmortem_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

activePostmortem_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>


Attributes JSON:
{
  "owner_class": "Vehicular.TessellationCollisionSensor", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "activePostmortem_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TessellationCollisionSensor.disable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

disable(self: Vehicular.TessellationCollisionSensor) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.TessellationCollisionSensor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "disable(self: Vehicular.TessellationCollisionSensor) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TessellationCollisionSensor.reattachCompound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reattachCompound(self: Vehicular.TessellationCollisionSensor, arg0: Compound) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.TessellationCollisionSensor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reattachCompound(self: Vehicular.TessellationCollisionSensor, arg0: Compound) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TessellationCollisionSensor.setActivePostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setActivePostmortem(self: Vehicular.TessellationCollisionSensor, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.TessellationCollisionSensor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setActivePostmortem(self: Vehicular.TessellationCollisionSensor, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TessellationCollisionSensor.setLodLink

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLodLink(self: Vehicular.TessellationCollisionSensor, arg0: ) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.TessellationCollisionSensor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLodLink(self: Vehicular.TessellationCollisionSensor, arg0: ) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TessellationCollisionSensor.setLodSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLodSettings(self: Vehicular.TessellationCollisionSensor, arg0: LodSettings) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.TessellationCollisionSensor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLodSettings(self: Vehicular.TessellationCollisionSensor, arg0: LodSettings) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TrackNodesAnimator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addTrackNode", 
    "setLodLink", 
    "setLodSettings", 
    "setParameters", 
    "setWheelsDataProvider"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.TrackNodesAnimator.addTrackNode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addTrackNode(self: Vehicular.TrackNodesAnimator, arg0: unicode, arg1: bool, arg2: float, arg3: unicode, arg4: unicode, arg5: SpringData) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.TrackNodesAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addTrackNode(self: Vehicular.TrackNodesAnimator, arg0: unicode, arg1: bool, arg2: float, arg3: unicode, arg4: unicode, arg5: SpringData) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TrackNodesAnimator.setLodLink

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLodLink(self: Vehicular.TrackNodesAnimator, arg0: ) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.TrackNodesAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLodLink(self: Vehicular.TrackNodesAnimator, arg0: ) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TrackNodesAnimator.setLodSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLodSettings(self: Vehicular.TrackNodesAnimator, arg0: LodSettings) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.TrackNodesAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLodSettings(self: Vehicular.TrackNodesAnimator, arg0: LodSettings) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TrackNodesAnimator.setParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setParameters(self: Vehicular.TrackNodesAnimator, arg0: float, arg1: float, arg2: float, arg3: float) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.TrackNodesAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setParameters(self: Vehicular.TrackNodesAnimator, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.TrackNodesAnimator.setWheelsDataProvider

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setWheelsDataProvider(self: Vehicular.TrackNodesAnimator, arg0: CGF.UUID) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.TrackNodesAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setWheelsDataProvider(self: Vehicular.TrackNodesAnimator, arg0: CGF.UUID) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VariablesChangedEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IEvent"
  ]
}

### Vehicular.VehicleAudition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "attachToModel", 
    "getSoundObject", 
    "initAdditionalEngineEvent", 
    "onCameraChanged", 
    "onChassisDestroy", 
    "onEngineDamageRisk", 
    "onEngineGearUp", 
    "onEngineStart", 
    "onSiegeStateChanged", 
    "setEffectMaterialsInfo", 
    "setIsInWaterInfo", 
    "setIsUnderwaterInfo", 
    "setSiegeSoundEvents", 
    "setSpeedInfo", 
    "setTracksInfo", 
    "setUpdatePeriod", 
    "setWeaponEnergy"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.VehicleAudition.attachToModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

attachToModel(self: Vehicular.VehicleAudition, arg0: Compound.CompoundModel) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "attachToModel(self: Vehicular.VehicleAudition, arg0: Compound.CompoundModel) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleAudition.getSoundObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getSoundObject(self: Vehicular.VehicleAudition, arg0: int) -> BW::PySoundObject


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getSoundObject(self: Vehicular.VehicleAudition, arg0: int) -> BW::PySoundObject\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleAudition.initAdditionalEngineEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

initAdditionalEngineEvent(self: Vehicular.VehicleAudition, arg0: unicode, arg1: unicode) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "initAdditionalEngineEvent(self: Vehicular.VehicleAudition, arg0: unicode, arg1: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleAudition.onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onCameraChanged(self: Vehicular.VehicleAudition, arg0: unicode, arg1: int) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "onCameraChanged(self: Vehicular.VehicleAudition, arg0: unicode, arg1: int) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleAudition.onChassisDestroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onChassisDestroy(self: Vehicular.VehicleAudition, arg0: Vector3, arg1: bool, arg2: int) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "onChassisDestroy(self: Vehicular.VehicleAudition, arg0: Vector3, arg1: bool, arg2: int) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleAudition.onEngineDamageRisk

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onEngineDamageRisk(self: Vehicular.VehicleAudition, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "onEngineDamageRisk(self: Vehicular.VehicleAudition, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleAudition.onEngineGearUp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onEngineGearUp(self: Vehicular.VehicleAudition) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "onEngineGearUp(self: Vehicular.VehicleAudition) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleAudition.onEngineStart

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onEngineStart(self: Vehicular.VehicleAudition) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "onEngineStart(self: Vehicular.VehicleAudition) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleAudition.onSiegeStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onSiegeStateChanged(self: Vehicular.VehicleAudition, arg0: VehicleSiegeMode) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "onSiegeStateChanged(self: Vehicular.VehicleAudition, arg0: VehicleSiegeMode) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleAudition.setEffectMaterialsInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setEffectMaterialsInfo(self: Vehicular.VehicleAudition, arg0: ) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setEffectMaterialsInfo(self: Vehicular.VehicleAudition, arg0: ) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleAudition.setIsInWaterInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIsInWaterInfo(self: Vehicular.VehicleAudition, arg0: ) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIsInWaterInfo(self: Vehicular.VehicleAudition, arg0: ) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleAudition.setIsUnderwaterInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIsUnderwaterInfo(self: Vehicular.VehicleAudition, arg0: ) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIsUnderwaterInfo(self: Vehicular.VehicleAudition, arg0: ) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleAudition.setSiegeSoundEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setSiegeSoundEvents(self: Vehicular.VehicleAudition, arg0: bool, arg1: unicode, arg2: unicode) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setSiegeSoundEvents(self: Vehicular.VehicleAudition, arg0: bool, arg1: unicode, arg2: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleAudition.setSpeedInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setSpeedInfo(self: Vehicular.VehicleAudition, arg0: , arg1: ) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setSpeedInfo(self: Vehicular.VehicleAudition, arg0: , arg1: ) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleAudition.setTracksInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTracksInfo(self: Vehicular.VehicleAudition, arg0: , arg1: , arg2: , arg3: ) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTracksInfo(self: Vehicular.VehicleAudition, arg0: , arg1: , arg2: , arg3: ) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleAudition.setUpdatePeriod

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setUpdatePeriod(self: Vehicular.VehicleAudition, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setUpdatePeriod(self: Vehicular.VehicleAudition, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleAudition.setWeaponEnergy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setWeaponEnergy(self: Vehicular.VehicleAudition, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setWeaponEnergy(self: Vehicular.VehicleAudition, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleAuditionSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.ISystem"
  ]
}

### Vehicular.VehicleSoundTriggerTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.VehicleTraces

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "activePostmortem", 
    "addTrackTrace", 
    "setActivePostmortem", 
    "setCompound", 
    "setCurrTerrainMatKinds", 
    "setLiftMode", 
    "setLodLink", 
    "setLodSettings", 
    "setMovementInfo", 
    "setStrafing", 
    "setTraceEnabled", 
    "setTrackTextures"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.VehicleTraces.activePostmortem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.VehicleTraces"
}

### Vehicular.VehicleTraces.addTrackTrace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addTrackTrace(self: Vehicular.VehicleTraces, arg0: unicode, arg1: Vector2, arg2: Vector2, arg3: float, arg4: unicode, arg5: bool) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTraces", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addTrackTrace(self: Vehicular.VehicleTraces, arg0: unicode, arg1: Vector2, arg2: Vector2, arg3: float, arg4: unicode, arg5: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTraces.setActivePostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setActivePostmortem(self: Vehicular.VehicleTraces, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTraces", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setActivePostmortem(self: Vehicular.VehicleTraces, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTraces.setCompound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setCompound(self: Vehicular.VehicleTraces, arg0: Compound.CompoundModel) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTraces", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setCompound(self: Vehicular.VehicleTraces, arg0: Compound.CompoundModel) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTraces.setCurrTerrainMatKinds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setCurrTerrainMatKinds(self: Vehicular.VehicleTraces, arg0: int, arg1: int) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTraces", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setCurrTerrainMatKinds(self: Vehicular.VehicleTraces, arg0: int, arg1: int) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTraces.setLiftMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLiftMode(self: Vehicular.VehicleTraces, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTraces", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLiftMode(self: Vehicular.VehicleTraces, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTraces.setLodLink

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLodLink(self: Vehicular.VehicleTraces, arg0: ) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTraces", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLodLink(self: Vehicular.VehicleTraces, arg0: ) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTraces.setLodSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLodSettings(self: Vehicular.VehicleTraces, arg0: LodSettings) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTraces", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLodSettings(self: Vehicular.VehicleTraces, arg0: LodSettings) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTraces.setMovementInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMovementInfo(self: Vehicular.VehicleTraces, arg0: Math.Vector4Provider) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTraces", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMovementInfo(self: Vehicular.VehicleTraces, arg0: Math.Vector4Provider) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTraces.setStrafing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setStrafing(self: Vehicular.VehicleTraces, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTraces", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setStrafing(self: Vehicular.VehicleTraces, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTraces.setTraceEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTraceEnabled(self: Vehicular.VehicleTraces, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTraces", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTraceEnabled(self: Vehicular.VehicleTraces, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTraces.setTrackTextures

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTrackTextures(self: Vehicular.VehicleTraces, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTraces", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTrackTextures(self: Vehicular.VehicleTraces, arg0: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTracks

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clearTracks", 
    "disableTrack", 
    "getPairsCount", 
    "getTrackGameObject", 
    "reset", 
    "setLodLink", 
    "setPhysicalDestroyedTracksVisible", 
    "sniperMode"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.VehicleTracks.clearTracks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clearTracks(self: Vehicular.VehicleTracks, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTracks", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clearTracks(self: Vehicular.VehicleTracks, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTracks.disableTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

disableTrack(self: Vehicular.VehicleTracks, arg0: bool, arg1: bool, arg2: int) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTracks", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "disableTrack(self: Vehicular.VehicleTracks, arg0: bool, arg1: bool, arg2: int) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTracks.getPairsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getPairsCount(self: Vehicular.VehicleTracks) -> int


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTracks", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getPairsCount(self: Vehicular.VehicleTracks) -> int\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTracks.getTrackGameObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getTrackGameObject(self: Vehicular.VehicleTracks, arg0: bool, arg1: int) -> cgf::GameObject


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTracks", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getTrackGameObject(self: Vehicular.VehicleTracks, arg0: bool, arg1: int) -> cgf::GameObject\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTracks.reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reset(self: Vehicular.VehicleTracks) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTracks", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reset(self: Vehicular.VehicleTracks) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTracks.setLodLink

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLodLink(self: Vehicular.VehicleTracks, arg0: ) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTracks", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLodLink(self: Vehicular.VehicleTracks, arg0: ) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTracks.setPhysicalDestroyedTracksVisible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPhysicalDestroyedTracksVisible(self: Vehicular.VehicleTracks, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTracks", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPhysicalDestroyedTracksVisible(self: Vehicular.VehicleTracks, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTracks.sniperMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

sniperMode(self: Vehicular.VehicleTracks, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTracks", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "sniperMode(self: Vehicular.VehicleTracks, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTracksCreationContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "addPhysicalTrack", 
    "addSimpleTrack", 
    "addSplineTrack", 
    "setLodLink", 
    "setTrackScrollLink", 
    "setTrackThickness", 
    "setWheelsProviderLink"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Vehicular.VehicleTracksCreationContext.addPhysicalTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addPhysicalTrack(self: Vehicular.VehicleTracksCreationContext, arg0: bool, arg1: List[Vehicular.PhysicalTrackCreationData], arg2: LodSettings) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTracksCreationContext", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addPhysicalTrack(self: Vehicular.VehicleTracksCreationContext, arg0: bool, arg1: List[Vehicular.PhysicalTrackCreationData], arg2: LodSettings) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTracksCreationContext.addSimpleTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addSimpleTrack(self: Vehicular.VehicleTracksCreationContext, arg0: bool, arg1: List[Vehicular.SimpleTrackCreationData], arg2: LodSettings) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTracksCreationContext", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addSimpleTrack(self: Vehicular.VehicleTracksCreationContext, arg0: bool, arg1: List[Vehicular.SimpleTrackCreationData], arg2: LodSettings) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTracksCreationContext.addSplineTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addSplineTrack(self: Vehicular.VehicleTracksCreationContext, arg0: bool, arg1: List[Vehicular.SplineTrackCreationData], arg2: LodSettings) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTracksCreationContext", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addSplineTrack(self: Vehicular.VehicleTracksCreationContext, arg0: bool, arg1: List[Vehicular.SplineTrackCreationData], arg2: LodSettings) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTracksCreationContext.setLodLink

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLodLink(self: Vehicular.VehicleTracksCreationContext, arg0: ) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTracksCreationContext", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLodLink(self: Vehicular.VehicleTracksCreationContext, arg0: ) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTracksCreationContext.setTrackScrollLink

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTrackScrollLink(self: Vehicular.VehicleTracksCreationContext, arg0: , arg1: ) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTracksCreationContext", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTrackScrollLink(self: Vehicular.VehicleTracksCreationContext, arg0: , arg1: ) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTracksCreationContext.setTrackThickness

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTrackThickness(self: Vehicular.VehicleTracksCreationContext, arg0: bool, arg1: int, arg2: float) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTracksCreationContext", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTrackThickness(self: Vehicular.VehicleTracksCreationContext, arg0: bool, arg1: int, arg2: float) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.VehicleTracksCreationContext.setWheelsProviderLink

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setWheelsProviderLink(self: Vehicular.VehicleTracksCreationContext, arg0: CGF.UUID) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.VehicleTracksCreationContext", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setWheelsProviderLink(self: Vehicular.VehicleTracksCreationContext, arg0: CGF.UUID) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.WaterSensor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "isInWater", 
    "isInWater_gen", 
    "isSplash", 
    "isSplash_gen", 
    "isUnderWater", 
    "isUnderWater_gen", 
    "onUnderWaterSwitch", 
    "onUnderWaterSwitch_gen", 
    "onWaterSplash", 
    "onWaterSplash_gen", 
    "sensorPlaneLink", 
    "sensorPlaneLink_gen", 
    "setLodLink", 
    "setLodSettings", 
    "speedLink", 
    "speedLink_gen", 
    "waterHeight", 
    "waterHeightWorld", 
    "waterHeightWorld_gen", 
    "waterHeight_gen"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Vehicular.WaterSensor.isInWater

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.WaterSensor"
}

### Vehicular.WaterSensor.isInWater_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isInWater_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>


Attributes JSON:
{
  "owner_class": "Vehicular.WaterSensor", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isInWater_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.WaterSensor.isSplash

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.WaterSensor"
}

### Vehicular.WaterSensor.isSplash_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isSplash_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>


Attributes JSON:
{
  "owner_class": "Vehicular.WaterSensor", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isSplash_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.WaterSensor.isUnderWater

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.WaterSensor"
}

### Vehicular.WaterSensor.isUnderWater_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isUnderWater_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>


Attributes JSON:
{
  "owner_class": "Vehicular.WaterSensor", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isUnderWater_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<bool>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.WaterSensor.onUnderWaterSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.WaterSensor"
}

### Vehicular.WaterSensor.onUnderWaterSwitch_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onUnderWaterSwitch_gen(arg0: BW::ScriptObject) -> cgf::script::link::DataLink<cgf::Event<BW::WaterSensor::UnderwaterStatusEventArgs> & __ptr64>


Attributes JSON:
{
  "owner_class": "Vehicular.WaterSensor", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "onUnderWaterSwitch_gen(arg0: BW::ScriptObject) -> cgf::script::link::DataLink<cgf::Event<BW::WaterSensor::UnderwaterStatusEventArgs> & __ptr64>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.WaterSensor.onWaterSplash

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.WaterSensor"
}

### Vehicular.WaterSensor.onWaterSplash_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onWaterSplash_gen(arg0: BW::ScriptObject) -> cgf::script::link::DataLink<cgf::Event<BW::WaterSensor::WaterSplashEventArgs> & __ptr64>


Attributes JSON:
{
  "owner_class": "Vehicular.WaterSensor", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "onWaterSplash_gen(arg0: BW::ScriptObject) -> cgf::script::link::DataLink<cgf::Event<BW::WaterSensor::WaterSplashEventArgs> & __ptr64>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.WaterSensor.sensorPlaneLink

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.WaterSensor"
}

### Vehicular.WaterSensor.sensorPlaneLink_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

sensorPlaneLink_gen(arg0: BW::ScriptObject) -> cgf::script::link::DataLink<cgf::link::DataLink<BW::Matrix,void> const & __ptr64>


Attributes JSON:
{
  "owner_class": "Vehicular.WaterSensor", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "sensorPlaneLink_gen(arg0: BW::ScriptObject) -> cgf::script::link::DataLink<cgf::link::DataLink<BW::Matrix,void> const & __ptr64>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.WaterSensor.setLodLink

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLodLink(self: Vehicular.WaterSensor, arg0: ) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.WaterSensor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLodLink(self: Vehicular.WaterSensor, arg0: ) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.WaterSensor.setLodSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setLodSettings(self: Vehicular.WaterSensor, arg0: LodSettings) -> None


Attributes JSON:
{
  "owner_class": "Vehicular.WaterSensor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setLodSettings(self: Vehicular.WaterSensor, arg0: LodSettings) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.WaterSensor.speedLink

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Vehicular.WaterSensor"
}

### Vehicular.WaterSensor.speedLink_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

speedLink_gen(arg0: BW::ScriptObject) -> cgf::script::link::DataLink<cgf::link::DataLink<float,void> const & __ptr64>


Attributes JSON:
{
  "owner_class": "Vehicular.WaterSensor", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "speedLink_gen(arg0: BW::ScriptObject) -> cgf::script::link::DataLink<cgf::link::DataLink<float,void> const & __ptr64>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.WaterSensor.waterHeight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.WaterSensor"
}

### Vehicular.WaterSensor.waterHeightWorld

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Vehicular.WaterSensor"
}

### Vehicular.WaterSensor.waterHeightWorld_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

waterHeightWorld_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<float>


Attributes JSON:
{
  "owner_class": "Vehicular.WaterSensor", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "waterHeightWorld_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<float>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.WaterSensor.waterHeight_gen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

waterHeight_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<float>


Attributes JSON:
{
  "owner_class": "Vehicular.WaterSensor", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "waterHeight_gen(arg0: BW::ScriptObject) -> CGF.DataLinks::PyDataLink<float>\n", 
    "kind": "native_callable"
  }
}

### Vehicular.connectVehicleHierarchy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

connectVehicleHierarchy(arg0: cgf::GameObject, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "connectVehicleHierarchy(arg0: cgf::GameObject, arg1: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### Vehicular.getDummyLodLink

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getDummyLodLink() -> 


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getDummyLodLink() -> \n", 
    "kind": "native_callable"
  }
}

### Vehicular.getMatKindsUnderTheVehicle

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getMatKindsUnderTheVehicle(arg0: int, arg1: BW::ScriptTuple) -> object


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getMatKindsUnderTheVehicle(arg0: int, arg1: BW::ScriptTuple) -> object\n", 
    "kind": "native_callable"
  }
}

### Vehicular.getVehicleComponentMatrices

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getVehicleComponentMatrices(arg0: Vector3, arg1: Vector3, arg2: Vector3, arg3: float, arg4: float, arg5: bool, arg6: BigWorld.WGVehicleFilter, arg7: Matrix) -> object


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getVehicleComponentMatrices(arg0: Vector3, arg1: Vector3, arg2: Vector3, arg3: float, arg4: float, arg5: bool, arg6: BigWorld.WGVehicleFilter, arg7: Matrix) -> object\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Vehicular.BurnoutProcessor — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.C11nComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.C11nEditComponent — DECLARES_METHOD → Vehicular.C11nEditComponent.setDecals (Runtime class dictionary)
- Vehicular.C11nEditComponent — DECLARES_METHOD → Vehicular.C11nEditComponent.setPartCamo (Runtime class dictionary)
- Vehicular.C11nEditComponent — DECLARES_METHOD → Vehicular.C11nEditComponent.setPartPaint (Runtime class dictionary)
- Vehicular.C11nEditComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.CollisionObstaclesCollector — DECLARES_METHOD → Vehicular.CollisionObstaclesCollector.activePostmortem_gen (Runtime class dictionary)
- Vehicular.CollisionObstaclesCollector — DECLARES_METHOD → Vehicular.CollisionObstaclesCollector.disable (Runtime class dictionary)
- Vehicular.CollisionObstaclesCollector — DECLARES_METHOD → Vehicular.CollisionObstaclesCollector.reattachCompound (Runtime class dictionary)
- Vehicular.CollisionObstaclesCollector — DECLARES_METHOD → Vehicular.CollisionObstaclesCollector.setActivePostmortem (Runtime class dictionary)
- Vehicular.CollisionObstaclesCollector — DECLARES_METHOD → Vehicular.CollisionObstaclesCollector.setLodLink (Runtime class dictionary)
- Vehicular.CollisionObstaclesCollector — DECLARES_METHOD → Vehicular.CollisionObstaclesCollector.setLodSettings (Runtime class dictionary)
- Vehicular.CollisionObstaclesCollector — DECLARES_PROPERTY → Vehicular.CollisionObstaclesCollector.activePostmortem (Runtime property descriptor)
- Vehicular.CollisionObstaclesCollector — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.CompositeTrack — DECLARES_METHOD → Vehicular.CompositeTrack.adjustTrackThickness (Runtime class dictionary)
- Vehicular.CompositeTrack — DECLARES_METHOD → Vehicular.CompositeTrack.createDebris (Runtime class dictionary)
- Vehicular.CompositeTrack — DECLARES_METHOD → Vehicular.CompositeTrack.disableTrack (Runtime class dictionary)
- Vehicular.CompositeTrack — DECLARES_METHOD → Vehicular.CompositeTrack.forceSendWheelScrollLinks (Runtime class dictionary)
- Vehicular.CompositeTrack — DECLARES_METHOD → Vehicular.CompositeTrack.setLodLink (Runtime class dictionary)
- Vehicular.CompositeTrack — DECLARES_PROPERTY → Vehicular.CompositeTrack.connectedWheels (Runtime property descriptor)
- Vehicular.CompositeTrack — DECLARES_PROPERTY → Vehicular.CompositeTrack.isLeft (Runtime property descriptor)
- Vehicular.CompositeTrack — DECLARES_PROPERTY → Vehicular.CompositeTrack.trackThickness (Runtime property descriptor)
- Vehicular.CompositeTrack — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.ContinuousBurstEvent — INHERITS → CGF.IEvent (Runtime class __bases__)
- Vehicular.DataLinks::PyDataLink<BW::LodProcessing::LodState> — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Vehicular.DataLinks::PyDataLink<std::vector<std::string>> — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Vehicular.DetailedEngineState — DECLARES_METHOD → Vehicular.DetailedEngineState.gearNum_gen (Runtime class dictionary)
- Vehicular.DetailedEngineState — DECLARES_METHOD → Vehicular.DetailedEngineState.mode_gen (Runtime class dictionary)
- Vehicular.DetailedEngineState — DECLARES_METHOD → Vehicular.DetailedEngineState.onEngineStart_gen (Runtime class dictionary)
- Vehicular.DetailedEngineState — DECLARES_METHOD → Vehicular.DetailedEngineState.onGearUpCbk_gen (Runtime class dictionary)
- Vehicular.DetailedEngineState — DECLARES_METHOD → Vehicular.DetailedEngineState.onStateChanged_gen (Runtime class dictionary)
- Vehicular.DetailedEngineState — DECLARES_METHOD → Vehicular.DetailedEngineState.rpm_gen (Runtime class dictionary)
- Vehicular.DetailedEngineState — DECLARES_METHOD → Vehicular.DetailedEngineState.setUpdatePeriod (Runtime class dictionary)
- Vehicular.DetailedEngineState — DECLARES_METHOD → Vehicular.DetailedEngineState.setVehicleParams (Runtime class dictionary)
- Vehicular.DetailedEngineState — DECLARES_METHOD → Vehicular.DetailedEngineState.startEngineWithDelay (Runtime class dictionary)
- Vehicular.DetailedEngineState — DECLARES_PROPERTY → Vehicular.DetailedEngineState.engineState (Runtime property descriptor)
- Vehicular.DetailedEngineState — DECLARES_PROPERTY → Vehicular.DetailedEngineState.gear2 (Runtime property descriptor)
- Vehicular.DetailedEngineState — DECLARES_PROPERTY → Vehicular.DetailedEngineState.gear3 (Runtime property descriptor)
- Vehicular.DetailedEngineState — DECLARES_PROPERTY → Vehicular.DetailedEngineState.gearNum (Runtime property descriptor)
- Vehicular.DetailedEngineState — DECLARES_PROPERTY → Vehicular.DetailedEngineState.gearUp (Runtime property descriptor)
- Vehicular.DetailedEngineState — DECLARES_PROPERTY → Vehicular.DetailedEngineState.mode (Runtime property descriptor)
- Vehicular.DetailedEngineState — DECLARES_PROPERTY → Vehicular.DetailedEngineState.onEngineStart (Runtime property descriptor)
- Vehicular.DetailedEngineState — DECLARES_PROPERTY → Vehicular.DetailedEngineState.onGearUpCbk (Runtime property descriptor)
- Vehicular.DetailedEngineState — DECLARES_PROPERTY → Vehicular.DetailedEngineState.physicGearLink (Runtime property descriptor)
- Vehicular.DetailedEngineState — DECLARES_PROPERTY → Vehicular.DetailedEngineState.physicLoad (Runtime property descriptor)
- Vehicular.DetailedEngineState — DECLARES_PROPERTY → Vehicular.DetailedEngineState.physicRPMLink (Runtime property descriptor)
- Vehicular.DetailedEngineState — DECLARES_PROPERTY → Vehicular.DetailedEngineState.relativeRPM (Runtime property descriptor)
- Vehicular.DetailedEngineState — DECLARES_PROPERTY → Vehicular.DetailedEngineState.relativeSpeed (Runtime property descriptor)
- Vehicular.DetailedEngineState — DECLARES_PROPERTY → Vehicular.DetailedEngineState.roatationRelSpeed (Runtime property descriptor)
- Vehicular.DetailedEngineState — DECLARES_PROPERTY → Vehicular.DetailedEngineState.rotationSpeed (Runtime property descriptor)
- Vehicular.DetailedEngineState — DECLARES_PROPERTY → Vehicular.DetailedEngineState.rotationSpeedLink (Runtime property descriptor)
- Vehicular.DetailedEngineState — DECLARES_PROPERTY → Vehicular.DetailedEngineState.roughnessValue (Runtime property descriptor)
- Vehicular.DetailedEngineState — DECLARES_PROPERTY → Vehicular.DetailedEngineState.rpm (Runtime property descriptor)
- Vehicular.DetailedEngineState — DECLARES_PROPERTY → Vehicular.DetailedEngineState.rpmPhysicAbs (Runtime property descriptor)
- Vehicular.DetailedEngineState — DECLARES_PROPERTY → Vehicular.DetailedEngineState.rpmPhysicRel (Runtime property descriptor)
- Vehicular.DetailedEngineState — DECLARES_PROPERTY → Vehicular.DetailedEngineState.starting (Runtime property descriptor)
- Vehicular.DetailedEngineState — DECLARES_PROPERTY → Vehicular.DetailedEngineState.throttle (Runtime property descriptor)
- Vehicular.DetailedEngineState — DECLARES_PROPERTY → Vehicular.DetailedEngineState.vehicleMatrixLink (Runtime property descriptor)
- Vehicular.DetailedEngineState — DECLARES_PROPERTY → Vehicular.DetailedEngineState.vehicleSpeedLink (Runtime property descriptor)
- Vehicular.DetailedEngineState — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.DetailedGunState — DECLARES_METHOD → Vehicular.DetailedGunState.isGunActive (Runtime class dictionary)
- Vehicular.DetailedGunState — DECLARES_METHOD → Vehicular.DetailedGunState.isGunAnimated (Runtime class dictionary)
- Vehicular.DetailedGunState — DECLARES_PROPERTY → Vehicular.DetailedGunState.activeGuns (Runtime property descriptor)
- Vehicular.DetailedGunState — DECLARES_PROPERTY → Vehicular.DetailedGunState.animatedGuns (Runtime property descriptor)
- Vehicular.DetailedGunState — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.DirtComponent — DECLARES_METHOD → Vehicular.DirtComponent.getHandlers (Runtime class dictionary)
- Vehicular.DirtComponent — DECLARES_METHOD → Vehicular.DirtComponent.init (Runtime class dictionary)
- Vehicular.DirtComponent — DECLARES_METHOD → Vehicular.DirtComponent.setBase (Runtime class dictionary)
- Vehicular.DirtComponent — DECLARES_METHOD → Vehicular.DirtComponent.update (Runtime class dictionary)
- Vehicular.DirtComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.DistanceToCannonGetter — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.FireRateChangedEvent — INHERITS → CGF.IEvent (Runtime class __bases__)
- Vehicular.FlagComponent — DECLARES_METHOD → Vehicular.FlagComponent.allowTransparency (Runtime class dictionary)
- Vehicular.FlagComponent — DECLARES_PROPERTY → Vehicular.FlagComponent.vehicleSpeedLink (Runtime property descriptor)
- Vehicular.FlagComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.FlyingInfoProvider — DECLARES_METHOD → Vehicular.FlyingInfoProvider.isFlying_gen (Runtime class dictionary)
- Vehicular.FlyingInfoProvider — DECLARES_METHOD → Vehicular.FlyingInfoProvider.isLeftSideFlying_gen (Runtime class dictionary)
- Vehicular.FlyingInfoProvider — DECLARES_METHOD → Vehicular.FlyingInfoProvider.isRightSideFlying_gen (Runtime class dictionary)
- Vehicular.FlyingInfoProvider — DECLARES_METHOD → Vehicular.FlyingInfoProvider.setData (Runtime class dictionary)
- Vehicular.FlyingInfoProvider — DECLARES_PROPERTY → Vehicular.FlyingInfoProvider.isFlying (Runtime property descriptor)
- Vehicular.FlyingInfoProvider — DECLARES_PROPERTY → Vehicular.FlyingInfoProvider.isLeftSideFlying (Runtime property descriptor)
- Vehicular.FlyingInfoProvider — DECLARES_PROPERTY → Vehicular.FlyingInfoProvider.isRightSideFlying (Runtime property descriptor)
- Vehicular.FlyingInfoProvider — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.FrictionAudition — DECLARES_METHOD → Vehicular.FrictionAudition.processFriction (Runtime class dictionary)
- Vehicular.FrictionAudition — DECLARES_METHOD → Vehicular.FrictionAudition.setVehicleMatrix (Runtime class dictionary)
- Vehicular.FrictionAudition — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.GearBox — DECLARES_METHOD → Vehicular.GearBox.setGearBoxParams (Runtime class dictionary)
- Vehicular.GearBox — DECLARES_PROPERTY → Vehicular.GearBox.gear (Runtime property descriptor)
- Vehicular.GearBox — DECLARES_PROPERTY → Vehicular.GearBox.rpm (Runtime property descriptor)
- Vehicular.GearBox — DECLARES_PROPERTY → Vehicular.GearBox.vehicleSpeedLink (Runtime property descriptor)
- Vehicular.GearBox — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.GeneralWheelsAnimatorConfig — DECLARES_METHOD → Vehicular.GeneralWheelsAnimatorConfig.getHasTrackWithinTrack (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimatorConfig — DECLARES_METHOD → Vehicular.GeneralWheelsAnimatorConfig.getNonTrackWheelNodeNames (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimatorConfig — DECLARES_METHOD → Vehicular.GeneralWheelsAnimatorConfig.getNonTrackWheelsCount (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimatorConfig — DECLARES_METHOD → Vehicular.GeneralWheelsAnimatorConfig.getRadius (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimatorConfig — DECLARES_METHOD → Vehicular.GeneralWheelsAnimatorConfig.getSteerableWheelsCount (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimatorConfig — DECLARES_METHOD → Vehicular.GeneralWheelsAnimatorConfig.getWheelNodeNames (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimatorConfig — DECLARES_METHOD → Vehicular.GeneralWheelsAnimatorConfig.getWheelsCount (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimatorConfig — DECLARES_METHOD → Vehicular.GeneralWheelsAnimatorConfig.getXOffset (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimatorConfig — DECLARES_METHOD → Vehicular.GeneralWheelsAnimatorConfig.isNonTrackWheel (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimatorConfig — DECLARES_METHOD → Vehicular.GeneralWheelsAnimatorConfig.isWheeledVehicle (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimatorConfig — DECLARES_METHOD → Vehicular.GeneralWheelsAnimatorConfig.save (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimatorConfig — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Vehicular.GeneralWheelsAnimatorSystem — INHERITS → CGF.ISystem (Runtime class __bases__)
- Vehicular.GeneralWheelsAnimator — DECLARES_METHOD → Vehicular.GeneralWheelsAnimator.activePostmortem_gen (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimator — DECLARES_METHOD → Vehicular.GeneralWheelsAnimator.connectVehicleFashion (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimator — DECLARES_METHOD → Vehicular.GeneralWheelsAnimator.createCollision (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimator — DECLARES_METHOD → Vehicular.GeneralWheelsAnimator.getTraceConfigs (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimator — DECLARES_METHOD → Vehicular.GeneralWheelsAnimator.getWheelNodeNames (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimator — DECLARES_METHOD → Vehicular.GeneralWheelsAnimator.getWheelWorldTransform (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimator — DECLARES_METHOD → Vehicular.GeneralWheelsAnimator.getWheelsSpeed (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimator — DECLARES_METHOD → Vehicular.GeneralWheelsAnimator.isWheelDeflatable (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimator — DECLARES_METHOD → Vehicular.GeneralWheelsAnimator.overrideScrollDataLink (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimator — DECLARES_METHOD → Vehicular.GeneralWheelsAnimator.overrideSteeringDataLink (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimator — DECLARES_METHOD → Vehicular.GeneralWheelsAnimator.reattachToCrash (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimator — DECLARES_METHOD → Vehicular.GeneralWheelsAnimator.relinkTrack (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimator — DECLARES_METHOD → Vehicular.GeneralWheelsAnimator.removeScrollProcessors (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimator — DECLARES_METHOD → Vehicular.GeneralWheelsAnimator.scrollLinksRequired_gen (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimator — DECLARES_METHOD → Vehicular.GeneralWheelsAnimator.setLodLink (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimator — DECLARES_METHOD → Vehicular.GeneralWheelsAnimator.setLodSettings (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimator — DECLARES_METHOD → Vehicular.GeneralWheelsAnimator.setWheelsLinks (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimator — DECLARES_METHOD → Vehicular.GeneralWheelsAnimator.unlinkFromTrack (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimator — DECLARES_METHOD → Vehicular.GeneralWheelsAnimator.wheelIsFlying (Runtime class dictionary)
- Vehicular.GeneralWheelsAnimator — DECLARES_PROPERTY → Vehicular.GeneralWheelsAnimator.activePostmortem (Runtime property descriptor)
- Vehicular.GeneralWheelsAnimator — DECLARES_PROPERTY → Vehicular.GeneralWheelsAnimator.scrollLinksRequired (Runtime property descriptor)
- Vehicular.GeneralWheelsAnimator — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.GeneralWheelsAnimator — INHERITS → Vehicular.IWheelsDataProvider (Runtime class __bases__)
- Vehicular.GunAudition — DECLARES_PROPERTY → Vehicular.GunAudition.isPlayer (Runtime property descriptor)
- Vehicular.GunAudition — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.GunInstallationComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.GunRotatorAudition — DECLARES_PROPERTY → Vehicular.GunRotatorAudition.damaged (Runtime property descriptor)
- Vehicular.GunRotatorAudition — DECLARES_PROPERTY → Vehicular.GunRotatorAudition.maxTurretRotationSpeed (Runtime property descriptor)
- Vehicular.GunRotatorAudition — DECLARES_PROPERTY → Vehicular.GunRotatorAudition.vehicleMatrixLink (Runtime property descriptor)
- Vehicular.GunRotatorAudition — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.HaxapodMovementLegComponent — DECLARES_PROPERTY → Vehicular.HaxapodMovementLegComponent.onLegMovementFinished (Runtime property descriptor)
- Vehicular.HaxapodMovementLegComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.IWheelsDataProvider — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Vehicular.LegMovementEvent — DECLARES_METHOD → Vehicular.LegMovementEvent.add (Runtime class dictionary)
- Vehicular.LegMovementEvent — DECLARES_METHOD → Vehicular.LegMovementEvent.invoke (Runtime class dictionary)
- Vehicular.LegMovementEvent — DECLARES_METHOD → Vehicular.LegMovementEvent.remove (Runtime class dictionary)
- Vehicular.LegMovementEvent — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Vehicular.LeveredSuspension — DECLARES_METHOD → Vehicular.LeveredSuspension.activePostmortem_gen (Runtime class dictionary)
- Vehicular.LeveredSuspension — DECLARES_METHOD → Vehicular.LeveredSuspension.reattachCompound (Runtime class dictionary)
- Vehicular.LeveredSuspension — DECLARES_METHOD → Vehicular.LeveredSuspension.setLiftMode (Runtime class dictionary)
- Vehicular.LeveredSuspension — DECLARES_METHOD → Vehicular.LeveredSuspension.setupLodLink (Runtime class dictionary)
- Vehicular.LeveredSuspension — DECLARES_METHOD → Vehicular.LeveredSuspension.setupLodSettings (Runtime class dictionary)
- Vehicular.LeveredSuspension — DECLARES_PROPERTY → Vehicular.LeveredSuspension.activePostmortem (Runtime property descriptor)
- Vehicular.LeveredSuspension — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.LinkedNodesPitchAnimator — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.LodCalculator — DECLARES_METHOD → Vehicular.LodCalculator.lodDistance_gen (Runtime class dictionary)
- Vehicular.LodCalculator — DECLARES_METHOD → Vehicular.LodCalculator.lodStateLink_gen (Runtime class dictionary)
- Vehicular.LodCalculator — DECLARES_METHOD → Vehicular.LodCalculator.priority_gen (Runtime class dictionary)
- Vehicular.LodCalculator — DECLARES_METHOD → Vehicular.LodCalculator.setupPosition (Runtime class dictionary)
- Vehicular.LodCalculator — DECLARES_PROPERTY → Vehicular.LodCalculator.isTopPriority (Runtime property descriptor)
- Vehicular.LodCalculator — DECLARES_PROPERTY → Vehicular.LodCalculator.lodDistance (Runtime property descriptor)
- Vehicular.LodCalculator — DECLARES_PROPERTY → Vehicular.LodCalculator.lodGroup (Runtime property descriptor)
- Vehicular.LodCalculator — DECLARES_PROPERTY → Vehicular.LodCalculator.lodStateLink (Runtime property descriptor)
- Vehicular.LodCalculator — DECLARES_PROPERTY → Vehicular.LodCalculator.priority (Runtime property descriptor)
- Vehicular.LodCalculator — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.MultiShotEvent — INHERITS → CGF.IEvent (Runtime class __bases__)
- Vehicular.OnPlayerInZoneComponent — DECLARES_PROPERTY → Vehicular.OnPlayerInZoneComponent.enterReactionID (Runtime property descriptor)
- Vehicular.OnPlayerInZoneComponent — DECLARES_PROPERTY → Vehicular.OnPlayerInZoneComponent.exitReactionID (Runtime property descriptor)
- Vehicular.OnPlayerInZoneComponent — DECLARES_PROPERTY → Vehicular.OnPlayerInZoneComponent.prefabPath (Runtime property descriptor)
- Vehicular.OnPlayerInZoneComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.PhysicalDestroyedTrackConfig — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Vehicular.PhysicalDestroyedTrack — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.PhysicalTrackBuilder — DECLARES_METHOD → Vehicular.PhysicalTrackBuilder.createLoader (Runtime class dictionary)
- Vehicular.PhysicalTrackBuilder — DECLARES_METHOD → Vehicular.PhysicalTrackBuilder.save (Runtime class dictionary)
- Vehicular.PhysicalTrackBuilder — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Vehicular.PhysicalTrackCreationData — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Vehicular.PhysicalTrack — DECLARES_METHOD → Vehicular.PhysicalTrack.inited_gen (Runtime class dictionary)
- Vehicular.PhysicalTrack — DECLARES_PROPERTY → Vehicular.PhysicalTrack.inited (Runtime property descriptor)
- Vehicular.PhysicalTrack — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.PyPhysicalTrackData — DECLARES_METHOD → Vehicular.PyPhysicalTrackData.isValid (Runtime class dictionary)
- Vehicular.PyPhysicalTrackData — DECLARES_PROPERTY → Vehicular.PyPhysicalTrackData.trackThickness (Runtime property descriptor)
- Vehicular.PyPhysicalTrackData — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Vehicular.PyPhysicalTrackLoader — DECLARES_PROPERTY → Vehicular.PyPhysicalTrackLoader.name (Runtime property descriptor)
- Vehicular.PyPhysicalTrackLoader — INHERITS → BigWorld.CustomRefLoader (Runtime class __bases__)
- Vehicular.RecoilComponent — DECLARES_METHOD → Vehicular.RecoilComponent.recoil (Runtime class dictionary)
- Vehicular.RecoilComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.RemainingAmmoClipPercentGetter — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.SiegeState — DECLARES_METHOD → Vehicular.SiegeState.onSiegeStateChanged (Runtime class dictionary)
- Vehicular.SiegeState — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.SimpleTrackCreationData — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Vehicular.SimpleTrack — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.SingleShotEvent — INHERITS → CGF.IEvent (Runtime class __bases__)
- Vehicular.SplineTrackCreationData — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Vehicular.SplineTrack — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.StringVector — DECLARES_METHOD → Vehicular.StringVector.append (Runtime class dictionary)
- Vehicular.StringVector — DECLARES_METHOD → Vehicular.StringVector.clear (Runtime class dictionary)
- Vehicular.StringVector — DECLARES_METHOD → Vehicular.StringVector.count (Runtime class dictionary)
- Vehicular.StringVector — DECLARES_METHOD → Vehicular.StringVector.extend (Runtime class dictionary)
- Vehicular.StringVector — DECLARES_METHOD → Vehicular.StringVector.insert (Runtime class dictionary)
- Vehicular.StringVector — DECLARES_METHOD → Vehicular.StringVector.pop (Runtime class dictionary)
- Vehicular.StringVector — DECLARES_METHOD → Vehicular.StringVector.remove (Runtime class dictionary)
- Vehicular.StringVector — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Vehicular.SuspensionSound — DECLARES_METHOD → Vehicular.SuspensionSound.setSoundObject (Runtime class dictionary)
- Vehicular.SuspensionSound — DECLARES_METHOD → Vehicular.SuspensionSound.setSoundsForState (Runtime class dictionary)
- Vehicular.SuspensionSound — DECLARES_PROPERTY → Vehicular.SuspensionSound.angleLimitValue (Runtime property descriptor)
- Vehicular.SuspensionSound — DECLARES_PROPERTY → Vehicular.SuspensionSound.bodyMatrix (Runtime property descriptor)
- Vehicular.SuspensionSound — DECLARES_PROPERTY → Vehicular.SuspensionSound.lodLink (Runtime property descriptor)
- Vehicular.SuspensionSound — DECLARES_PROPERTY → Vehicular.SuspensionSound.lodSetting (Runtime property descriptor)
- Vehicular.SuspensionSound — DECLARES_PROPERTY → Vehicular.SuspensionSound.vehicleMatrix (Runtime property descriptor)
- Vehicular.SuspensionSound — DECLARES_PROPERTY → Vehicular.SuspensionSound.vehicleState (Runtime property descriptor)
- Vehicular.SuspensionSound — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.Suspension — DECLARES_METHOD → Vehicular.Suspension.activePostmortem_gen (Runtime class dictionary)
- Vehicular.Suspension — DECLARES_METHOD → Vehicular.Suspension.addGroundNode (Runtime class dictionary)
- Vehicular.Suspension — DECLARES_METHOD → Vehicular.Suspension.addGroundNodesGroup (Runtime class dictionary)
- Vehicular.Suspension — DECLARES_METHOD → Vehicular.Suspension.forceCorrectionRecalculation (Runtime class dictionary)
- Vehicular.Suspension — DECLARES_METHOD → Vehicular.Suspension.hasGroundNodes_gen (Runtime class dictionary)
- Vehicular.Suspension — DECLARES_METHOD → Vehicular.Suspension.isFlying_gen (Runtime class dictionary)
- Vehicular.Suspension — DECLARES_METHOD → Vehicular.Suspension.isLeftSideFlying_gen (Runtime class dictionary)
- Vehicular.Suspension — DECLARES_METHOD → Vehicular.Suspension.isRightSideFlying_gen (Runtime class dictionary)
- Vehicular.Suspension — DECLARES_METHOD → Vehicular.Suspension.reattachCompound (Runtime class dictionary)
- Vehicular.Suspension — DECLARES_METHOD → Vehicular.Suspension.removeGroundNodes (Runtime class dictionary)
- Vehicular.Suspension — DECLARES_METHOD → Vehicular.Suspension.setLiftMode (Runtime class dictionary)
- Vehicular.Suspension — DECLARES_METHOD → Vehicular.Suspension.setLodLink (Runtime class dictionary)
- Vehicular.Suspension — DECLARES_METHOD → Vehicular.Suspension.setLodSettings (Runtime class dictionary)
- Vehicular.Suspension — DECLARES_METHOD → Vehicular.Suspension.setParameters (Runtime class dictionary)
- Vehicular.Suspension — DECLARES_METHOD → Vehicular.Suspension.stopAnimating (Runtime class dictionary)
- Vehicular.Suspension — DECLARES_PROPERTY → Vehicular.Suspension.activePostmortem (Runtime property descriptor)
- Vehicular.Suspension — DECLARES_PROPERTY → Vehicular.Suspension.hasGroundNodes (Runtime property descriptor)
- Vehicular.Suspension — DECLARES_PROPERTY → Vehicular.Suspension.isFlying (Runtime property descriptor)
- Vehicular.Suspension — DECLARES_PROPERTY → Vehicular.Suspension.isLeftSideFlying (Runtime property descriptor)
- Vehicular.Suspension — DECLARES_PROPERTY → Vehicular.Suspension.isRightSideFlying (Runtime property descriptor)
- Vehicular.Suspension — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.SwingingAnimator — DECLARES_METHOD → Vehicular.SwingingAnimator.receiveShotImpulse (Runtime class dictionary)
- Vehicular.SwingingAnimator — DECLARES_METHOD → Vehicular.SwingingAnimator.setupPitchSwinging (Runtime class dictionary)
- Vehicular.SwingingAnimator — DECLARES_METHOD → Vehicular.SwingingAnimator.setupRollSwinging (Runtime class dictionary)
- Vehicular.SwingingAnimator — DECLARES_METHOD → Vehicular.SwingingAnimator.setupShotSwinging (Runtime class dictionary)
- Vehicular.SwingingAnimator — DECLARES_PROPERTY → Vehicular.SwingingAnimator.accelSwingingDirection (Runtime property descriptor)
- Vehicular.SwingingAnimator — DECLARES_PROPERTY → Vehicular.SwingingAnimator.accelSwingingPeriod (Runtime property descriptor)
- Vehicular.SwingingAnimator — DECLARES_PROPERTY → Vehicular.SwingingAnimator.lodLink (Runtime property descriptor)
- Vehicular.SwingingAnimator — DECLARES_PROPERTY → Vehicular.SwingingAnimator.lodSetting (Runtime property descriptor)
- Vehicular.SwingingAnimator — DECLARES_PROPERTY → Vehicular.SwingingAnimator.maxMovementSpeed (Runtime property descriptor)
- Vehicular.SwingingAnimator — DECLARES_PROPERTY → Vehicular.SwingingAnimator.placingCompensationMatrix (Runtime property descriptor)
- Vehicular.SwingingAnimator — DECLARES_PROPERTY → Vehicular.SwingingAnimator.worldMatrixGo (Runtime property descriptor)
- Vehicular.SwingingAnimator — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.TankWheelsAnimator — DECLARES_METHOD → Vehicular.TankWheelsAnimator.activePostmortem_gen (Runtime class dictionary)
- Vehicular.TankWheelsAnimator — DECLARES_METHOD → Vehicular.TankWheelsAnimator.addWheel (Runtime class dictionary)
- Vehicular.TankWheelsAnimator — DECLARES_METHOD → Vehicular.TankWheelsAnimator.addWheelGroup (Runtime class dictionary)
- Vehicular.TankWheelsAnimator — DECLARES_METHOD → Vehicular.TankWheelsAnimator.overrideScrollDataLink (Runtime class dictionary)
- Vehicular.TankWheelsAnimator — DECLARES_METHOD → Vehicular.TankWheelsAnimator.overrideSteeringDataLink (Runtime class dictionary)
- Vehicular.TankWheelsAnimator — DECLARES_METHOD → Vehicular.TankWheelsAnimator.removeScrollProcessors (Runtime class dictionary)
- Vehicular.TankWheelsAnimator — DECLARES_METHOD → Vehicular.TankWheelsAnimator.scrollLinksRequired_gen (Runtime class dictionary)
- Vehicular.TankWheelsAnimator — DECLARES_METHOD → Vehicular.TankWheelsAnimator.setLodLink (Runtime class dictionary)
- Vehicular.TankWheelsAnimator — DECLARES_METHOD → Vehicular.TankWheelsAnimator.setLodSettings (Runtime class dictionary)
- Vehicular.TankWheelsAnimator — DECLARES_METHOD → Vehicular.TankWheelsAnimator.setMovementInfo (Runtime class dictionary)
- Vehicular.TankWheelsAnimator — DECLARES_METHOD → Vehicular.TankWheelsAnimator.setSplineTrackMovementData (Runtime class dictionary)
- Vehicular.TankWheelsAnimator — DECLARES_METHOD → Vehicular.TankWheelsAnimator.stopAnimatingWheels (Runtime class dictionary)
- Vehicular.TankWheelsAnimator — DECLARES_METHOD → Vehicular.TankWheelsAnimator.wheelIsFlying (Runtime class dictionary)
- Vehicular.TankWheelsAnimator — DECLARES_PROPERTY → Vehicular.TankWheelsAnimator.activePostmortem (Runtime property descriptor)
- Vehicular.TankWheelsAnimator — DECLARES_PROPERTY → Vehicular.TankWheelsAnimator.scrollLinksRequired (Runtime property descriptor)
- Vehicular.TankWheelsAnimator — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.TankWheelsAnimator — INHERITS → Vehicular.IWheelsDataProvider (Runtime class __bases__)
- Vehicular.TerrainMatKindSensorSystem — INHERITS → CGF.ISystem (Runtime class __bases__)
- Vehicular.TerrainMatKindSensor — DECLARES_METHOD → Vehicular.TerrainMatKindSensor.setLodLink (Runtime class dictionary)
- Vehicular.TerrainMatKindSensor — DECLARES_METHOD → Vehicular.TerrainMatKindSensor.setLodSettings (Runtime class dictionary)
- Vehicular.TerrainMatKindSensor — DECLARES_PROPERTY → Vehicular.TerrainMatKindSensor.groundTypes (Runtime property descriptor)
- Vehicular.TerrainMatKindSensor — DECLARES_PROPERTY → Vehicular.TerrainMatKindSensor.matKinds (Runtime property descriptor)
- Vehicular.TerrainMatKindSensor — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.TessellationCollisionSensor — DECLARES_METHOD → Vehicular.TessellationCollisionSensor.activePostmortem_gen (Runtime class dictionary)
- Vehicular.TessellationCollisionSensor — DECLARES_METHOD → Vehicular.TessellationCollisionSensor.disable (Runtime class dictionary)
- Vehicular.TessellationCollisionSensor — DECLARES_METHOD → Vehicular.TessellationCollisionSensor.reattachCompound (Runtime class dictionary)
- Vehicular.TessellationCollisionSensor — DECLARES_METHOD → Vehicular.TessellationCollisionSensor.setActivePostmortem (Runtime class dictionary)
- Vehicular.TessellationCollisionSensor — DECLARES_METHOD → Vehicular.TessellationCollisionSensor.setLodLink (Runtime class dictionary)
- Vehicular.TessellationCollisionSensor — DECLARES_METHOD → Vehicular.TessellationCollisionSensor.setLodSettings (Runtime class dictionary)
- Vehicular.TessellationCollisionSensor — DECLARES_PROPERTY → Vehicular.TessellationCollisionSensor.activePostmortem (Runtime property descriptor)
- Vehicular.TessellationCollisionSensor — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.TrackNodesAnimator — DECLARES_METHOD → Vehicular.TrackNodesAnimator.addTrackNode (Runtime class dictionary)
- Vehicular.TrackNodesAnimator — DECLARES_METHOD → Vehicular.TrackNodesAnimator.setLodLink (Runtime class dictionary)
- Vehicular.TrackNodesAnimator — DECLARES_METHOD → Vehicular.TrackNodesAnimator.setLodSettings (Runtime class dictionary)
- Vehicular.TrackNodesAnimator — DECLARES_METHOD → Vehicular.TrackNodesAnimator.setParameters (Runtime class dictionary)
- Vehicular.TrackNodesAnimator — DECLARES_METHOD → Vehicular.TrackNodesAnimator.setWheelsDataProvider (Runtime class dictionary)
- Vehicular.TrackNodesAnimator — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.VariablesChangedEvent — INHERITS → CGF.IEvent (Runtime class __bases__)
- Vehicular.VehicleAuditionSystem — INHERITS → CGF.ISystem (Runtime class __bases__)
- Vehicular.VehicleAudition — DECLARES_METHOD → Vehicular.VehicleAudition.attachToModel (Runtime class dictionary)
- Vehicular.VehicleAudition — DECLARES_METHOD → Vehicular.VehicleAudition.getSoundObject (Runtime class dictionary)
- Vehicular.VehicleAudition — DECLARES_METHOD → Vehicular.VehicleAudition.initAdditionalEngineEvent (Runtime class dictionary)
- Vehicular.VehicleAudition — DECLARES_METHOD → Vehicular.VehicleAudition.onCameraChanged (Runtime class dictionary)
- Vehicular.VehicleAudition — DECLARES_METHOD → Vehicular.VehicleAudition.onChassisDestroy (Runtime class dictionary)
- Vehicular.VehicleAudition — DECLARES_METHOD → Vehicular.VehicleAudition.onEngineDamageRisk (Runtime class dictionary)
- Vehicular.VehicleAudition — DECLARES_METHOD → Vehicular.VehicleAudition.onEngineGearUp (Runtime class dictionary)
- Vehicular.VehicleAudition — DECLARES_METHOD → Vehicular.VehicleAudition.onEngineStart (Runtime class dictionary)
- Vehicular.VehicleAudition — DECLARES_METHOD → Vehicular.VehicleAudition.onSiegeStateChanged (Runtime class dictionary)
- Vehicular.VehicleAudition — DECLARES_METHOD → Vehicular.VehicleAudition.setEffectMaterialsInfo (Runtime class dictionary)
- Vehicular.VehicleAudition — DECLARES_METHOD → Vehicular.VehicleAudition.setIsInWaterInfo (Runtime class dictionary)
- Vehicular.VehicleAudition — DECLARES_METHOD → Vehicular.VehicleAudition.setIsUnderwaterInfo (Runtime class dictionary)
- Vehicular.VehicleAudition — DECLARES_METHOD → Vehicular.VehicleAudition.setSiegeSoundEvents (Runtime class dictionary)
- Vehicular.VehicleAudition — DECLARES_METHOD → Vehicular.VehicleAudition.setSpeedInfo (Runtime class dictionary)
- Vehicular.VehicleAudition — DECLARES_METHOD → Vehicular.VehicleAudition.setTracksInfo (Runtime class dictionary)
- Vehicular.VehicleAudition — DECLARES_METHOD → Vehicular.VehicleAudition.setUpdatePeriod (Runtime class dictionary)
- Vehicular.VehicleAudition — DECLARES_METHOD → Vehicular.VehicleAudition.setWeaponEnergy (Runtime class dictionary)
- Vehicular.VehicleAudition — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.VehicleSoundTriggerTarget — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.VehicleTraces — DECLARES_METHOD → Vehicular.VehicleTraces.addTrackTrace (Runtime class dictionary)
- Vehicular.VehicleTraces — DECLARES_METHOD → Vehicular.VehicleTraces.setActivePostmortem (Runtime class dictionary)
- Vehicular.VehicleTraces — DECLARES_METHOD → Vehicular.VehicleTraces.setCompound (Runtime class dictionary)
- Vehicular.VehicleTraces — DECLARES_METHOD → Vehicular.VehicleTraces.setCurrTerrainMatKinds (Runtime class dictionary)
- Vehicular.VehicleTraces — DECLARES_METHOD → Vehicular.VehicleTraces.setLiftMode (Runtime class dictionary)
- Vehicular.VehicleTraces — DECLARES_METHOD → Vehicular.VehicleTraces.setLodLink (Runtime class dictionary)
- Vehicular.VehicleTraces — DECLARES_METHOD → Vehicular.VehicleTraces.setLodSettings (Runtime class dictionary)
- Vehicular.VehicleTraces — DECLARES_METHOD → Vehicular.VehicleTraces.setMovementInfo (Runtime class dictionary)
- Vehicular.VehicleTraces — DECLARES_METHOD → Vehicular.VehicleTraces.setStrafing (Runtime class dictionary)
- Vehicular.VehicleTraces — DECLARES_METHOD → Vehicular.VehicleTraces.setTraceEnabled (Runtime class dictionary)
- Vehicular.VehicleTraces — DECLARES_METHOD → Vehicular.VehicleTraces.setTrackTextures (Runtime class dictionary)
- Vehicular.VehicleTraces — DECLARES_PROPERTY → Vehicular.VehicleTraces.activePostmortem (Runtime property descriptor)
- Vehicular.VehicleTraces — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.VehicleTracksCreationContext — DECLARES_METHOD → Vehicular.VehicleTracksCreationContext.addPhysicalTrack (Runtime class dictionary)
- Vehicular.VehicleTracksCreationContext — DECLARES_METHOD → Vehicular.VehicleTracksCreationContext.addSimpleTrack (Runtime class dictionary)
- Vehicular.VehicleTracksCreationContext — DECLARES_METHOD → Vehicular.VehicleTracksCreationContext.addSplineTrack (Runtime class dictionary)
- Vehicular.VehicleTracksCreationContext — DECLARES_METHOD → Vehicular.VehicleTracksCreationContext.setLodLink (Runtime class dictionary)
- Vehicular.VehicleTracksCreationContext — DECLARES_METHOD → Vehicular.VehicleTracksCreationContext.setTrackScrollLink (Runtime class dictionary)
- Vehicular.VehicleTracksCreationContext — DECLARES_METHOD → Vehicular.VehicleTracksCreationContext.setTrackThickness (Runtime class dictionary)
- Vehicular.VehicleTracksCreationContext — DECLARES_METHOD → Vehicular.VehicleTracksCreationContext.setWheelsProviderLink (Runtime class dictionary)
- Vehicular.VehicleTracksCreationContext — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Vehicular.VehicleTracks — DECLARES_METHOD → Vehicular.VehicleTracks.clearTracks (Runtime class dictionary)
- Vehicular.VehicleTracks — DECLARES_METHOD → Vehicular.VehicleTracks.disableTrack (Runtime class dictionary)
- Vehicular.VehicleTracks — DECLARES_METHOD → Vehicular.VehicleTracks.getPairsCount (Runtime class dictionary)
- Vehicular.VehicleTracks — DECLARES_METHOD → Vehicular.VehicleTracks.getTrackGameObject (Runtime class dictionary)
- Vehicular.VehicleTracks — DECLARES_METHOD → Vehicular.VehicleTracks.reset (Runtime class dictionary)
- Vehicular.VehicleTracks — DECLARES_METHOD → Vehicular.VehicleTracks.setLodLink (Runtime class dictionary)
- Vehicular.VehicleTracks — DECLARES_METHOD → Vehicular.VehicleTracks.setPhysicalDestroyedTracksVisible (Runtime class dictionary)
- Vehicular.VehicleTracks — DECLARES_METHOD → Vehicular.VehicleTracks.sniperMode (Runtime class dictionary)
- Vehicular.VehicleTracks — INHERITS → CGF.IComponent (Runtime class __bases__)
- Vehicular.WaterSensor — DECLARES_METHOD → Vehicular.WaterSensor.isInWater_gen (Runtime class dictionary)
- Vehicular.WaterSensor — DECLARES_METHOD → Vehicular.WaterSensor.isSplash_gen (Runtime class dictionary)
- Vehicular.WaterSensor — DECLARES_METHOD → Vehicular.WaterSensor.isUnderWater_gen (Runtime class dictionary)
- Vehicular.WaterSensor — DECLARES_METHOD → Vehicular.WaterSensor.onUnderWaterSwitch_gen (Runtime class dictionary)
- Vehicular.WaterSensor — DECLARES_METHOD → Vehicular.WaterSensor.onWaterSplash_gen (Runtime class dictionary)
- Vehicular.WaterSensor — DECLARES_METHOD → Vehicular.WaterSensor.sensorPlaneLink_gen (Runtime class dictionary)
- Vehicular.WaterSensor — DECLARES_METHOD → Vehicular.WaterSensor.setLodLink (Runtime class dictionary)
- Vehicular.WaterSensor — DECLARES_METHOD → Vehicular.WaterSensor.setLodSettings (Runtime class dictionary)
- Vehicular.WaterSensor — DECLARES_METHOD → Vehicular.WaterSensor.speedLink_gen (Runtime class dictionary)
- Vehicular.WaterSensor — DECLARES_METHOD → Vehicular.WaterSensor.waterHeightWorld_gen (Runtime class dictionary)
- Vehicular.WaterSensor — DECLARES_METHOD → Vehicular.WaterSensor.waterHeight_gen (Runtime class dictionary)
- Vehicular.WaterSensor — DECLARES_PROPERTY → Vehicular.WaterSensor.isInWater (Runtime property descriptor)
- Vehicular.WaterSensor — DECLARES_PROPERTY → Vehicular.WaterSensor.isSplash (Runtime property descriptor)
- Vehicular.WaterSensor — DECLARES_PROPERTY → Vehicular.WaterSensor.isUnderWater (Runtime property descriptor)
- Vehicular.WaterSensor — DECLARES_PROPERTY → Vehicular.WaterSensor.onUnderWaterSwitch (Runtime property descriptor)
- Vehicular.WaterSensor — DECLARES_PROPERTY → Vehicular.WaterSensor.onWaterSplash (Runtime property descriptor)
- Vehicular.WaterSensor — DECLARES_PROPERTY → Vehicular.WaterSensor.sensorPlaneLink (Runtime property descriptor)
- Vehicular.WaterSensor — DECLARES_PROPERTY → Vehicular.WaterSensor.speedLink (Runtime property descriptor)
- Vehicular.WaterSensor — DECLARES_PROPERTY → Vehicular.WaterSensor.waterHeight (Runtime property descriptor)
- Vehicular.WaterSensor — DECLARES_PROPERTY → Vehicular.WaterSensor.waterHeightWorld (Runtime property descriptor)
- Vehicular.WaterSensor — INHERITS → CGF.IComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:57Z | runtime_introspection | Read-only REPL inventory: 350 symbols and 347 relationships.
