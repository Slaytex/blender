bl_info = {
    "name": "Create Controller Empty from Selection",
    "author": "Chris + ChatGPT",
    "version": (1, 0),
    "blender": (4, 5, 0),
    "location": "View3D > Sidebar > Tools",
    "description": "Creates an empty at the center of selected objects and parents them to it",
    "category": "Object"
}

import bpy
from mathutils import Vector

class OBJECT_OT_create_controller_empty(bpy.types.Operator):
    bl_idname = "object.create_controller_empty"
    bl_label = "Create Empty for Selection"
    bl_description = "Create an empty at selection center and parent objects to it"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):

        objs = context.selected_objects
        if not objs:
            self.report({'WARNING'}, "No objects selected")
            return {'CANCELLED'}

        # Store current selection
        bpy.ops.object.select_all(action='DESELECT')
        
        # Move origin of each object to its geometric center
        for obj in objs:
            obj.select_set(True)
            context.view_layer.objects.active = obj
            bpy.ops.object.origin_set(type='ORIGIN_GEOMETRY', center='MEDIAN')
            obj.select_set(False)

        # Restore selection
        for obj in objs:
            obj.select_set(True)

        # Compute center of all selected objects (after origin move)
        centers = [obj.matrix_world.translation for obj in objs]
        avg_center = sum(centers, Vector()) / len(centers)

        # Create empty
        empty = bpy.data.objects.new("CTRL_Empty", None)
        context.scene.collection.objects.link(empty)
        empty.location = avg_center

        # Parent selected objects to the empty
        for obj in objs:
            obj.parent = empty

        return {'FINISHED'}


class VIEW3D_PT_controller_empty_panel(bpy.types.Panel):
    bl_label = "Controller Tools"
    bl_idname = "VIEW3D_PT_controller_empty_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Tools'

    def draw(self, context):
        self.layout.operator("object.create_controller_empty", icon='EMPTY_AXIS')


def register():
    bpy.utils.register_class(OBJECT_OT_create_controller_empty)
    bpy.utils.register_class(VIEW3D_PT_controller_empty_panel)

def unregister():
    bpy.utils.unregister_class(OBJECT_OT_create_controller_empty)
    bpy.utils.unregister_class(VIEW3D_PT_controller_empty_panel)


if __name__ == "__main__":
    register()