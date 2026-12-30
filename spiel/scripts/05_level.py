import unreal
root="/5bbb4952-c668-4c2c-ac27-50d5cc864875/"
path=root+"Car_Tycoon"
lib=unreal.EditorAssetLibrary
ok="exists"
if not lib.does_asset_exist(path):
    ok=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).new_level_from_template(path,"/ValkyrieFortnite/Maps/EditorTemplates/Blank")
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
str({"ok":ok,"level":w.get_path_name(),"actors":[a.get_class().get_name() for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors()][:30],"exists":lib.does_asset_exist(path)})
