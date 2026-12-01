"""Pure configuration/readback tests and optional native USD composition tests."""
import json
from copy import deepcopy
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest

from isaacsim_lab.scene_physics import (
    apply_scene_physics,
    load_physics_config,
    read_runtime_physics,
)


def profile():
    return load_physics_config(Path(__file__).parents[1] / "configs/labutopia-mixture-physics.json")


@pytest.mark.parametrize("key,value", [("mass_kg", 0), ("mass_kg", float("nan")),
                                      ("mass_kg", True), ("hull_vertex_limit", 2)])
def test_invalid_physics_rejected_before_stage_access(tmp_path, key, value):
    config = profile()
    config["bodies"][0][key] = value
    path = tmp_path / "invalid.json"
    path.write_text(json.dumps(config))
    with pytest.raises(ValueError):
        load_physics_config(path)


def test_runtime_readback_uses_replacement_view_not_configured_mass():
    report = {"bodies": [{"path": "/alternative/beaker", "configured_mass_kg": .1}]}
    calls = []
    def factory(path):
        calls.append(path)
        return SimpleNamespace(initialize=lambda: calls.append("initialized"), get_masses=lambda: [.1],
                               get_inertias=lambda: [np.eye(3) * .0001],
                               get_coms=lambda: ([[.01, 0, 0]], [[1, 0, 0, 0]]))
    result = read_runtime_physics(report, rigid_factory=factory)
    assert calls == ["/alternative/beaker", "initialized"]
    assert result["bodies"][0]["measured_com_local_m"] == [.01, 0, 0]
    assert "measured_mass_kg" not in report["bodies"][0]


@pytest.mark.parametrize("mass,inertia", [(.00001, np.eye(3)), (.1, np.zeros((3, 3))),
                                          (float("nan"), np.eye(3))])
def test_bad_runtime_mass_or_inertia_cannot_be_reported_as_success(mass, inertia):
    def factory(_):
        return SimpleNamespace(initialize=lambda: None, get_masses=lambda: [mass],
                               get_inertias=lambda: [inertia],
                               get_coms=lambda: ([[0, 0, 0]], [[1, 0, 0, 0]]))
    with pytest.raises(ValueError):
        read_runtime_physics({"bodies": [{"path": "/body", "configured_mass_kg": .1}]}, rigid_factory=factory)


def usd_fixture():
    pytest.importorskip("pxr.Usd")
    pytest.importorskip("pxr.PhysxSchema")
    from pxr import Sdf, Usd, UsdGeom, UsdPhysics
    stage = Usd.Stage.CreateInMemory()
    UsdGeom.SetStageMetersPerUnit(stage, 1.)
    UsdPhysics.SetStageKilogramsPerUnit(stage, 1.)
    root = stage.DefinePrim("/World/AlternativeVessel", "Xform")
    root.CreateAttribute("lab:asset_type", Sdf.ValueTypeNames.String).Set("test_vessel")
    mesh = UsdGeom.Mesh.Define(stage, "/World/AlternativeVessel/Body").GetPrim()
    UsdPhysics.RigidBodyAPI.Apply(mesh)
    UsdPhysics.CollisionAPI.Apply(mesh)
    UsdPhysics.MassAPI.Apply(mesh).CreateDensityAttr(.1)
    surface = UsdGeom.Mesh.Define(stage, "/World/OtherRobot/Finger").GetPrim()
    UsdPhysics.CollisionAPI.Apply(surface)
    UsdGeom.Subset.Define(stage, "/World/OtherRobot/Finger/subset")
    UsdPhysics.PrismaticJoint.Define(stage, "/World/OtherRobot/Joint")
    config = profile()
    config["bodies"][0]["asset_type"] = "test_vessel"
    config["surfaces"] = [{"paths": ["/World/OtherRobot/Finger"], "material": "finger"}]
    config["drives"][0]["joint_path"] = "/World/OtherRobot/Joint"
    return stage, config


def test_physics_applies_to_alternative_usd_paths_in_session_layer_only():
    stage, config = usd_fixture()
    from pxr import PhysxSchema, UsdPhysics, UsdShade
    original = stage.GetRootLayer().ExportToString()
    report = apply_scene_physics(stage, config)
    assert stage.GetRootLayer().ExportToString() == original
    body = stage.GetPrimAtPath("/World/AlternativeVessel/Body")
    assert body.HasAPI(PhysxSchema.PhysxContactReportAPI)
    assert PhysxSchema.PhysxContactReportAPI(body).GetThresholdAttr().Get() == 0.
    assert UsdPhysics.MassAPI(body).GetMassAttr().Get() == pytest.approx(.1)
    assert UsdPhysics.MassAPI(body).GetDensityAttr().Get() == 0
    for path in ("/World/OtherRobot/Finger", "/World/OtherRobot/Finger/subset"):
        material, _ = UsdShade.MaterialBindingAPI(stage.GetPrimAtPath(path)).ComputeBoundMaterial("physics")
        assert str(material.GetPath()) == "/World/PAOSPhysics/finger"
    assert report["bodies"][0]["before"]["density"] == pytest.approx(.1)


def test_missing_surface_does_not_partially_change_scene():
    stage, config = usd_fixture()
    config = deepcopy(config)
    config["surfaces"][0]["paths"] = ["/World/Missing"]
    original = stage.GetSessionLayer().ExportToString()
    with pytest.raises(ValueError, match="no active surface"):
        apply_scene_physics(stage, config)
    assert stage.GetSessionLayer().ExportToString() == original


def label_fixture():
    pytest.importorskip("pxr.Usd")
    from pxr import Sdf, Usd, UsdGeom, UsdPhysics, UsdShade

    stage = Usd.Stage.CreateInMemory()
    root = UsdGeom.Xform.Define(stage, "/Scene/AlternativeBottle")
    root.AddTranslateOp().Set((.4, -.2, .8))
    root.AddRotateXYZOp().Set((35., -60., 110.))
    root.AddScaleOp().Set((1.3, .6, 1.7))
    root.GetPrim().CreateAttribute("lab:asset_type", Sdf.ValueTypeNames.String).Set("reagent_bottle")
    body = UsdGeom.Mesh.Define(stage, root.GetPath().AppendPath("Model/Body"))
    body.AddTranslateOp().Set((.01, .02, .03))
    body.AddRotateZOp().Set(17.)
    body.AddScaleOp().Set((.8, .8, .8))
    UsdPhysics.RigidBodyAPI.Apply(body.GetPrim())
    UsdPhysics.CollisionAPI.Apply(body.GetPrim())
    label = UsdGeom.Mesh.Define(stage, root.GetPath().AppendChild("BottleLabel"))
    label.CreatePointsAttr([(-.02, 0, .02), (.02, 0, .02), (0, 0, .07)])
    label.CreateFaceVertexCountsAttr([3])
    label.CreateFaceVertexIndicesAttr([0, 1, 2])
    label.AddTranslateOp().Set((.02, -.04, .01))
    label.SetResetXformStack(True)
    UsdGeom.PrimvarsAPI(label).CreatePrimvar("st", Sdf.ValueTypeNames.TexCoord2fArray,
                                           UsdGeom.Tokens.vertex).Set([(0, 0), (1, 0), (.5, 1)])
    material = UsdShade.Material.Define(stage, "/Scene/Looks/Label")
    UsdShade.MaterialBindingAPI.Apply(label.GetPrim()).Bind(material)
    return stage, body, label


def world_label_points(label):
    from pxr import Gf, UsdGeom

    matrix = UsdGeom.XformCache().GetLocalToWorldTransform(label.GetPrim())
    return np.asarray([matrix.Transform(Gf.Vec3d(*point)) for point in label.GetPointsAttr().Get()])


def test_bottle_label_attaches_without_changing_world_geometry_uv_or_material():
    pytest.importorskip("pxr.Usd")
    from pxr import UsdGeom, UsdPhysics, UsdShade

    from isaacsim_lab.scene_physics import _attach_bottle_labels

    stage, body, source = label_fixture()
    original_root = stage.GetRootLayer().ExportToString()
    before = world_label_points(source)
    uv = UsdGeom.PrimvarsAPI(source).GetPrimvar("st").Get()
    report = _attach_bottle_labels(stage)
    attached = UsdGeom.Mesh(stage.GetPrimAtPath(report[0]["attached"]))
    np.testing.assert_allclose(world_label_points(attached), before, atol=1e-12)
    assert UsdGeom.PrimvarsAPI(attached).GetPrimvar("st").Get() == uv
    assert UsdShade.MaterialBindingAPI(attached).ComputeBoundMaterial()[0].GetPath() == "/Scene/Looks/Label"
    assert attached.ComputeVisibility() == "inherited"
    assert source.ComputeVisibility() == "invisible"
    assert attached.GetPrim().GetParent() == body.GetPrim()
    assert not attached.GetResetXformStack()
    assert not attached.GetPrim().HasAPI(UsdPhysics.RigidBodyAPI)
    assert not attached.GetPrim().HasAPI(UsdPhysics.CollisionAPI)
    assert stage.GetRootLayer().ExportToString() == original_root


@pytest.mark.parametrize("translate,rotate", [((.2, -.1, .3), 0.), ((0., 0., 0.), 80.), ((.1, .1, .1), -45.)])
def test_label_follows_body_translation_rotation_and_repeat_initialization(translate, rotate):
    pytest.importorskip("pxr.Usd")
    from pxr import Gf, Usd, UsdGeom

    from isaacsim_lab.scene_physics import _attach_bottle_labels

    stage, body, source = label_fixture()
    report = _attach_bottle_labels(stage)
    attached = UsdGeom.Mesh(stage.GetPrimAtPath(report[0]["attached"]))
    old_body = UsdGeom.XformCache().GetLocalToWorldTransform(body.GetPrim())
    initial = world_label_points(attached)
    with Usd.EditContext(stage, stage.GetSessionLayer()):
        ops = body.GetOrderedXformOps()
        ops[0].Set(translate)
        ops[1].Set(rotate)
    new_body = UsdGeom.XformCache().GetLocalToWorldTransform(body.GetPrim())
    expected = np.asarray([(old_body.GetInverse() * new_body).Transform(Gf.Vec3d(*p)) for p in initial])
    np.testing.assert_allclose(world_label_points(attached), expected, atol=1e-12)
    session = stage.GetSessionLayer().ExportToString()
    assert _attach_bottle_labels(stage) == report
    assert stage.GetSessionLayer().ExportToString() == session
    visible = [p for p in stage.Traverse() if p.GetName() == "BottleLabel"
               and UsdGeom.Imageable(p).ComputeVisibility() != "invisible"]
    assert visible == [attached.GetPrim()]
    assert source.ComputeVisibility() == "invisible"


def test_explicit_static_support_collision_is_session_only_and_keeps_dynamic_bodies():
    pytest.importorskip("pxr.Usd")
    from pxr import UsdGeom, UsdPhysics

    from isaacsim_lab.scene_physics import _apply_static_collision_meshes, _static_collision_meshes

    stage, body, _source = label_fixture()
    support = UsdGeom.Mesh.Define(stage, '/Scene/RackSupport').GetPrim()
    before = stage.GetRootLayer().ExportToString()
    _apply_static_collision_meshes(stage, _static_collision_meshes(stage, [str(support.GetPath())]))
    assert support.HasAPI(UsdPhysics.CollisionAPI)
    assert UsdPhysics.MeshCollisionAPI(support).GetApproximationAttr().Get() == 'none'
    assert not support.HasAPI(UsdPhysics.RigidBodyAPI)
    assert stage.GetRootLayer().ExportToString() == before
    with pytest.raises(ValueError, match='belongs to a rigid body'):
        _static_collision_meshes(stage, [str(body.GetPath())])
    UsdGeom.Imageable(support).MakeInvisible()
    with pytest.raises(ValueError, match='not a visible mesh'):
        _static_collision_meshes(stage, [str(support.GetPath())])


@pytest.mark.parametrize('key,value', [('hull_vertex_limit', 0), ('error_percentage', float('nan')),
                                      ('min_thickness', -1.), ('shrink_wrap', 1)])
def test_optional_cooking_rejects_invalid_values_without_stage_access(tmp_path, key, value):
    config = profile()
    config['convex_decompositions'] = [{'asset_type': 'test_tube', 'hull_vertex_limit': 128,
        'max_convex_hulls': 128, 'error_percentage': 1., 'min_thickness': .0001,
        'voxel_resolution': 2000000, 'shrink_wrap': True}]
    config['convex_decompositions'][0][key] = value
    path = tmp_path/'bad-cooking.json'
    path.write_text(json.dumps(config))
    with pytest.raises(ValueError, match='convex decomposition'):
        load_physics_config(path)


def test_optional_cooking_preserves_mass_material_and_transform():
    stage, config = usd_fixture()
    from pxr import PhysxSchema, UsdGeom, UsdPhysics

    config['convex_decompositions'] = [{'asset_type': 'test_vessel', 'hull_vertex_limit': 128,
        'max_convex_hulls': 128, 'error_percentage': 1., 'min_thickness': .0001,
        'voxel_resolution': 2000000, 'shrink_wrap': True}]
    shape = stage.GetPrimAtPath('/World/AlternativeVessel/Body')
    before = UsdGeom.Xformable(shape).GetLocalTransformation()
    root_before = stage.GetRootLayer().ExportToString()
    report = apply_scene_physics(stage, config)
    assert stage.GetRootLayer().ExportToString() == root_before
    assert UsdGeom.Xformable(shape).GetLocalTransformation() == before
    assert UsdPhysics.MassAPI(shape).GetMassAttr().Get() == pytest.approx(.1)
    convex = PhysxSchema.PhysxConvexDecompositionCollisionAPI(shape)
    assert convex.GetHullVertexLimitAttr().Get() == 128
    assert convex.GetMaxConvexHullsAttr().Get() == 128
    assert convex.GetErrorPercentageAttr().Get() == 1.
    assert convex.GetMinThicknessAttr().Get() == pytest.approx(.0001)
    assert convex.GetVoxelResolutionAttr().Get() == 2000000
    assert convex.GetShrinkWrapAttr().Get() is True
    assert report['convex_decompositions'][0]['colliders'] == ['/World/AlternativeVessel/Body']
    missing = deepcopy(config)
    missing['convex_decompositions'][0]['asset_type'] = 'missing_vessel'
    session_before = stage.GetSessionLayer().ExportToString()
    with pytest.raises(ValueError, match='no visible mesh colliders'):
        apply_scene_physics(stage, missing)
    assert stage.GetSessionLayer().ExportToString() == session_before


def test_runtime_readback_default_view_does_not_reauthor_transform_or_sleep(monkeypatch):
    import sys

    calls = []
    def factory(**kwargs):
        calls.append(kwargs)
        return SimpleNamespace(initialize=lambda: None, get_masses=lambda: [.1],
            get_inertias=lambda: [np.eye(3)*.0001],
            get_coms=lambda: ([[0., 0., 0.]], [[1., 0., 0., 0.]]))
    monkeypatch.setitem(sys.modules, 'isaacsim.core.prims', SimpleNamespace(RigidPrim=factory))
    result = read_runtime_physics({'bodies': [{'path': '/Alternative/Body', 'configured_mass_kg': .1}]})
    assert calls == [{'prim_paths_expr': '/Alternative/Body', 'reset_xform_properties': False,
                      'prepare_contact_sensors': False}]
    assert result['bodies'][0]['measured_mass_kg'] == .1
