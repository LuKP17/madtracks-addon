# Mad Tracks Blender 2.79b add-on

With the release of Mad Tracks on Steam, the game files became easy to access and modify.  
The goal of this project is to import, edit and export them using Blender, with a focus on level editing.

## Requirements

* Mad Tracks version Steam 2020 (older versions not supported)
* Blender version 2.79b (Windows and Linux, macOS not tested)

## Setting up

1) Paste the `io_madtracks` folder in Blender's add-ons folder (`<blender_path>/2.79/scripts/addons`)  

2) Open Blender, go to "File > User Preferences > Add-ons" and tick the "Import-Export: Mad Tracks" box  
A new tab on the left of the Blender 3D view called "Mad Tracks" needs to appear. Click on it to open the main add-on panel.

3) Create an empty work folder anywhere on your PC and copy/paste the folder path at the top of the main add-on panel ("Work Folder" field).

4) Go in the `Data` folder of your Mad Tracks game and extract `data.zip` to the work folder  
You can now start importing/exporting the game files in Blender using the main add-on panel buttons.

For convenience, go to "File > User Preferences > Input" to set the selection mouse button to "Left" and go to "Interface" tab to make sure "Cursor Depth" is enabled. Click on "Save User Settings".  
Also for convenience, remove the default Blender objects from the scene and go to "File > Save Startup File". This also saves the work folder path.

## Main panel

![Main Panel](images/main_panel.png)

The main panel is accessible on the left of the 3D view in Object mode (hidden in Edit mode). All add-on features are here. From top to bottom:  
* **Work folder path**, needed to automatically import necessary game files (like importing texture files if a model is imported).  
* **Import/Export** buttons will open the file browser to import/export game files.  
* **Trackparts subpanel** buttons will create and help to organize trackpart sequences in a way the game can understand.  
* **AI Paths subpanel** buttons will create and help to organize AI paths in a way the game can understand.  
* **Lightmap subpanel** buttons will *destructively* setup the scene for lightmap baking and allow to (re)generate a lightmap texture applied to the scene for preview.
* **Cameras subpanel** buttons will create level intro/outro cameras with constraints to edit and preview their in-game motion.

## Import/Export

![Import](images/import.png)

When clicking on the "Import" or "Export" button of the main panel, the file explorer opens to let you pick a file from the work folder.
When a file is selected, the file type and options are displayed at the bottom of the left side bar.  
A list of supported file types (some partially supported):  
* `.ldo (...\Gfx\models\Geometry)`  
A static game 3D model with materials  
* `.ini (...\Bin\Descriptors)`  
A game object descriptor, it can define a movable model, a light, a camera, a pickup, a game area...  
* `.ini (...\Bin\Levels)`  
A list of static model and game object instances with positions and rotations that make a level  
* `.dam (...\Bin\Levels)`  
Level settings for game rules, the world to use, intro/outro cameras and more  
* `.gra (...\Bin\Levels)`  
A sequence of nodes and edges for AI navigation in a level  
* `.ldl (...\Gfx\Lightmaps)`  
A sequence of static models with UV coordinates of a level lightmap

If a `.ini` file is selected, the specific INI type needs to be set correctly in the options.

When importing a level, the level `.ini` file will give you most of the level geometry, but it's sometimes necessary to also import the level `.dam` file since the optional level skybox and world geometry are defined there. Some levels are located at the bottom of the skybox, far below the 3D view origin.

## Making a level

The add-on can be used to import, edit and export entire levels. Unfortunately, making your first fully-playable level is very challenging even for those familiar with Blender.  
It's encouraged to start learning by importing and playing with the original levels before diving into your own level.  
You can find the most detailed and up-to-date documentation by hovering your mouse over any Blender button or field for tooltips.  
If you are stuck working on a level, a [level editing guide](docs/ADDON_GUIDE.md) is available.  

You can test a level by copying extracted files from the work folder to the game's "Data" folder and renaming them to match the filenames of an original level (new levels are not supported by the game).  
For quick testing, you can also extract the files directly to the game's "Data" folder and re-enter the level.

![Level editing](images/level_editing.png)

## License

This project is licensed under the GNU GPLv3 License - see the LICENSE file for details

## Acknowledgments

Huge thanks to Marvin Thiel, the author of the [revolt-addon](https://gitlab.com/re-volt/re-volt-addon) who made this project possible.
