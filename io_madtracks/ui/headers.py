# Mad Tracks Blender add-on, based on Re-Volt Addon for Blender by Marvin Thiel.
# Copyright (C) 2026  Lucas Pottier
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
#-------------------------------------------------------------------------------

import bpy
from ..common import *


class MadTracksIOToolPanel(bpy.types.Panel):
    """
    Tool panel in the left sidebar of the viewport for performing
    various operations
    """
    bl_label = "Import/Export"
    bl_space_type = "VIEW_3D"
    bl_region_type = "TOOLS"
    bl_context = "objectmode"
    bl_category = "Mad Tracks"
    bl_options = {"HIDE_HEADER"}

    def draw(self, context):
        # i/o buttons
        props = context.scene.madtracks

        box = self.layout.box()
        box.label("Work Folder:")
        box.prop(props, "work_dir", text="")
        if props.work_dir == "":
            box.label("Folder path not specified", icon="ERROR")

        row = self.layout.row(align=True)
        row.operator("import_scene.madtracks", text="Import", icon="IMPORT")
        row.operator("export_scene.madtracks", text="Export", icon="EXPORT")
