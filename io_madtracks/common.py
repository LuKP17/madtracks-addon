# Copyright (C) 2024-2026  Lucas Pottier
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
#-----------------------------------------------------------------------------
# Mad Tracks Blender Add-on, based on Re-Volt Blender Add-on.
# Original author: Marvin Thiel
#-----------------------------------------------------------------------------

"""
Name:    common
Purpose: Providing variables and functions available for all modules

Description:
Contains values that are specific to Mad Tracks, functions for converting units
and helper functions for Blender. 

"""

import bpy
import os
import platform

import mathutils

# Relative paths from the user's Mad Tracks data folder
LDO_PATH        = os.path.sep + os.path.join("Gfx", "models", "Geometry") + os.path.sep
TEXTURE_PATH    = os.path.sep + os.path.join("Graph", "maps", "High") + os.path.sep
HUD_PATH        = os.path.sep + os.path.join("Graph", "hud", "in") + os.path.sep
DESCRIPTOR_PATH = os.path.sep + os.path.join("Bin", "Descriptors") + os.path.sep
LEVEL_PATH      = os.path.sep + os.path.join("Bin", "Levels") + os.path.sep
WORLD_PATH      = os.path.sep + os.path.join("Bin", "universes") + os.path.sep
LDL_PATH        = os.path.sep + os.path.join("Gfx", "Lightmaps") + os.path.sep
CACHE_PATH      = os.path.sep + ".cache" + os.path.sep

# Global dictionaries
global ERRORS
ERRORS = {}  # Dictionary that holds error messages

# If True, more debug messages will be printed
DEBUG = True

# NOTE modifying this value will break quite a few things
SCALE = 1


def dprint(*str):
    """ Debug print: only prints if debug is enabled """
    if DEBUG:
        print(*str)


"""
File Formats
"""
FORMAT_UNK = -1
FORMAT_LDO = 0
FORMAT_INI = 2
FORMAT_DESCRIPTOR = 3
FORMAT_LEVEL_INI = 4
FORMAT_DAM = 5
FORMAT_GRA = 6
FORMAT_LDL = 7

FORMATS = {
    FORMAT_LDO: "LDO (.ldo)",
    FORMAT_DESCRIPTOR: "Descriptor (.ini)",
    FORMAT_LEVEL_INI: "Level instances (.ini)",
    FORMAT_DAM: "Level settings (.dam)",
    FORMAT_GRA: "AI Paths (.gra)",
    FORMAT_LDL: "Lightmap (.ldl)"
}


"""
Constants used by multiple modules
"""
DUMMY_FLAG_POS    =  64
DUMMY_FLAG_POSROT = 128
DUMMY_MASK_TYPE = 15

DUMMY_TYPE_WORLD =  5  # atomic offset (in local space?)
DUMMY_TYPE_NUM =    6  # atomic mesh offset in local space, the number is the one at the end of the targeted mesh name
DUMMY_TYPE_OUT =    9  # trackpart offset in local space
DUMMY_TYPE_ROOF =  10
DUMMY_TYPE_BONUS = 11

LIGHT_SHAPE_DIRECTIONAL = 0
LIGHT_SHAPE_AMBIENT     = 1
LIGHT_SHAPE_POINT       = 2
LIGHT_SHAPE_SPOT        = 3
LIGHT_SHAPE_SPOTSOFT    = 4

# world numbers in game's files
WORLD_FRA_BISTRO    = 0
WORLD_DEV_ONE       = 1  # dev test world
WORLD_DEV_TWO       = 2  # dev test world
WORLD_UK_MINIGOLF   = 3
WORLD_GER_BAL       = 4
WORLD_UK_STAIRS     = 5
WORLD_USA_ROOF      = 6
WORLD_GER_REMP      = 7
WORLD_USA_TOY       = 8
WORLD_FRA_MUSEE     = 9
WORLD_ANT           = 10
WORLD_DEV_LABO      = 11  # dev test world

world_filenames = [
    "FrBistrot.ini",
    "WorldTest.ini",
    "WorldTest.ini",
    "UkMiniGolf.ini",
    "GerBal.ini",
    "UkStairs.ini",
    "UsRoofs.ini",
    "GerRamparts.ini",
    "US_ToyStore.ini",
    "FR_Musee.ini",
    "Antartique.ini",
    "Labo.ini"
]

trackpart_types = {"trackpart", "looping", "start", "startfinish", "checkpoint", "finish"}
respawn_types = {"start", "startfinish", "checkpoint"}
collectible_types = {"pickupbonus", "defi", "achievement1", "achievement2", "treasure"}

"""
Conversion functions for Mad Tracks structures.
Axes are saved differently and many indices are saved in a different order.
"""

def to_blender_axis(vec):
    return [-vec[0], vec[2], vec[1]]


def to_blender_coord(vec):
    return [-vec[0] * SCALE, vec[2] * SCALE, vec[1] * SCALE]


def to_blender_lengths(vec):
    return [vec[0] / 2 * SCALE, vec[2] / 2 * SCALE, vec[1] / 2 * SCALE]


def to_blender_scale(num):
    return num * SCALE


def to_blender_matrix(matrix):
    return mathutils.Matrix((
        (matrix[2][0], -matrix[0][0], -matrix[1][0], 0),
        (-matrix[2][2], matrix[0][2], matrix[1][2], 0),
        (-matrix[2][1], matrix[0][1], matrix[1][1], 0),
        (0, 0, 0, 1)
        ))

def to_blender_color(color):
    return [float(color[0] / 255),
            float(color[1] / 255),
            float(color[2] / 255)]


def to_madtracks_axis(vec):
    return [-vec[0], vec[2], vec[1]]


def to_madtracks_coord(vec):
    return [-vec[0] / SCALE, vec[2] / SCALE, vec[1] / SCALE]


def to_madtracks_lengths(vec):
    return [int(vec[0] * 2 / SCALE), int(vec[2] * 2 / SCALE), int(vec[1] * 2 / SCALE)]


def to_madtracks_scale(num):
    return num / SCALE


def to_madtracks_matrix(matrix):
    return [
        (-matrix[0][1], matrix[2][1], matrix[1][1]),
        (-matrix[0][2], matrix[2][2], matrix[1][2]),
        (matrix[0][0], -matrix[2][0], -matrix[1][0])
    ]

def to_madtracks_color(color):
    return (int(color[0] * 255),
            int(color[1] * 255),
            int(color[2] * 255))


class DialogOperator(bpy.types.Operator):
    bl_idname = "madtracks.dialog"
    bl_label = "Mad Tracks Add-On Notification"

    def execute(self, context):
        return {"FINISHED"}

    def invoke(self, context, event):
        wm = context.window_manager
        return wm.invoke_props_dialog(self)

    def draw(self, context):
        global dialog_message
        global dialog_icon
        row = self.layout.row()
        row.label("", icon=dialog_icon)
        column = row.column()
        for line in str.split(dialog_message, "\n"):
            column.label(line)


def msg_box(message, icon="INFO"):
    global dialog_message
    global dialog_icon
    print(message)
    dialog_message = message
    dialog_icon = icon
    bpy.ops.madtracks.dialog("INVOKE_DEFAULT")


def get_errors():
    global ERRORS
    if ERRORS:
        errors = "The following errors have been encountered:\n\n"
        for error in ERRORS:
            errors += "~ ERROR while {}:\n     {}\n\n".format(error, ERRORS[error])
        errors += "Check the console if available for more information."
    else:
        errors = "Successfully completed."

    # Clears the error messages
    ERRORS = {}

    return errors


def set_error(step, msg):
    global ERRORS
    if step in ERRORS.keys():
        # don't overwrite previous error
        return
    ERRORS[step] = msg


def redraw_3d():
    for window in bpy.context.window_manager.windows:
        screen = window.screen
        for area in screen.areas:
            if area.type == "VIEW_3D":
                area.tag_redraw()
                break


def enable_any_tex_mode(context):
    """ Enables the preferred texture mode according to settings """
    enable_texture_mode()
    # props = context.scene.revolt
    # if props.prefer_tex_solid_mode:
    #     enable_textured_solid_mode()
    # else:
    #     enable_texture_mode()


def enable_texture_mode():
    """ Enables textured shading in the viewport """
    for area in bpy.context.screen.areas:
        if area.type == "VIEW_3D":
            for space in area.spaces:
                if space.type == "VIEW_3D":
                    space.viewport_shade = "TEXTURED"
    return


def find_reusable_ldo(ldo_filename):
    """ Searches Blender objects for a reusable LDO level instance"""
    for i in range(len(bpy.data.objects)):
        obj = bpy.data.objects[i]
        if obj.type == 'MESH' \
            and not obj.madtracks.descriptor \
            and obj.madtracks.ldo.lower() == ldo_filename.lower() \
            and not "LightMap" in obj.data.uv_layers.keys():
            return i
    return -1


def find_reusable_descriptor(descriptor):
    """ Searches Blender objects for a reusable Descriptor level instance"""
    for i in range(len(bpy.data.objects)):
        obj = bpy.data.objects[i]
        if obj.type == 'MESH' \
            and obj.madtracks.descriptor.lower() == descriptor.lower() \
            and not "LightMap" in obj.data.uv_layers.keys():
            return i
    return -1


"""
Non-Blender helper functions
"""
def filepath_insensitive(filepath):
    """
    Mad Tracks heavily relies on insensitive casing for files, which doesn't cut it in Linux.
    Doesn't guarantee that the filepath returned exists.
    """
    path, filename = os.path.split(filepath)
    for filename_real in os.listdir(path):
        if filename_real.lower() == filename.lower():
            return os.path.join(path, filename_real)
    return filepath


def open_insensitive(filepath, mode):
    """
    Opens a file in a case sensitive filesystem.
    Additionally use valid codec for caractères spéciaux français.
    """
    filepath_real = filepath_insensitive(filepath)

    if mode in ['r', 'w']:
        return open(filepath_real, mode, encoding="ISO-8859-1")
    else:
        return open(filepath_real, mode)


def get_format(fstr):
    """
    Gets the format by the ending and returns an int
    """
    fstr = fstr.lower()  # support uppercase letters
    if os.sep in fstr:
        fstr = fstr.split(os.sep)[-1]
    try:
        fname, ext = fstr.split(".", 1)
    except:
        fname, ext = ("", "")

    if ext == "ldo":
        return FORMAT_LDO
    elif ext == "ini":
        return FORMAT_INI
    elif ext == "dam":
        return FORMAT_DAM
    elif ext == "gra":
        return FORMAT_GRA
    elif ext == "ldl":
        return FORMAT_LDL
    else:
        return FORMAT_UNK


def float_format(value):
    eps = 0.000001
    if -eps < value < eps:
        # remove minus sign in front of zeroes, useful for export fidelity
        value = 0.000000
    return '{:f}'.format(value)

def vector_format(vector, as_floats=False):
    if as_floats:
        return "{},{},{}".format(float_format(vector[0]), float_format(vector[1]), float_format(vector[2]))
    else:
        return "{},{},{}".format(vector[0], vector[1], vector[2])
