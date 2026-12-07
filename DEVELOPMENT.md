# Development Guide for Shinn5112's Estuary Skin

This guide explains how to develop and customize your new Kodi skin addon.

## Directory Structure

```
skin.estuary.shinn512/
├── 1080i/                      # UI layouts for 1080p resolution
│   ├── Home.xml               # Home screen layout (modified from Estuary)
│   ├── StreamingAddons.xml    # Streaming addons display window
│   └── strings.xml            # String labels and localization
├── backgrounds/               # Background images
│   ├── default.jpg
│   └── home.jpg
├── colors/                    # Color scheme definitions
│   └── default.xml
├── font/                      # Font definitions
│   └── font.xml
├── images/                    # UI element images
│   ├── button.png
│   ├── button_focused.png
│   └── button_focus_overlay.png
├── media/                     # Media assets
│   ├── logos/                 # Logo images
│   ├── videos/                # Background videos
│   └── screenshots/           # Screenshot references
├── addon.xml                  # Addon metadata
├── changelog.txt              # Version history
├── LICENSE.txt                # License file
├── README.md                  # User documentation
└── streaming_addon_detector.py # Python helper for streaming addon detection
```

## Key Files Explained

### addon.xml
Defines the skin as a Kodi addon with metadata. This file tells Kodi:
- Addon ID: `skin.estuary.shinn512`
- Name displayed in Kodi: `Shinn5112's Estuary`
- Version number
- Required dependencies
- File paths and structure

### 1080i/Home.xml
The main home screen layout. This file:
- Defines the visual layout of the home menu
- Creates the menu items (TV, Movies, Music, **Streaming**, Settings)
- Sets up navigation between items
- Displays the welcome text

**Key Section: Menu Items**
```xml
<content>
    <item>
        <label>$LOCALIZE[31101]</label>
        <onclick>ActivateWindow(TVChannels)</onclick>
        <icon>special://skin/media/logos/tv.png</icon>
    </item>
    <!-- Add more items here -->
</content>
```

To add a new menu item:
1. Add a new `<item>` block in the content section
2. Set the label (text shown)
3. Set the onclick action (what happens when selected)
4. Add an icon

### 1080i/StreamingAddons.xml
Dedicated window for displaying streaming addons. This window:
- Shows installed streaming addons in a grid layout
- Displays addon icons and names
- Handles focus/selection states
- Uses the addon list from `streaming_addon_detector.py`

### colors/default.xml
Defines all colors used throughout the skin. This makes it easy to:
- Change the entire color scheme
- Maintain consistency
- Support different themes

Common colors to modify:
- `highlight`: Focus/selected color (currently `#00a4ff` - blue)
- `background`: Main background color
- `textcolor`: Default text color

### streaming_addon_detector.py
Python helper script that:
- Scans for installed streaming addons
- Identifies known services (Crunchyroll, Netflix, Hulu, etc.)
- Provides addon information (name, icon, ID)
- Returns data in JSON format for easy parsing

## How the Streaming Section Works

1. **Detection**: When the skin loads, `streaming_addon_detector.py` scans the addons folder
2. **Identification**: It recognizes known streaming addon IDs (see `KNOWN_STREAMING_ADDONS`)
3. **Display**: The `StreamingAddons.xml` window displays found addons as a grid
4. **Interaction**: Users can select an addon to launch it

## Customization Examples

### Change the highlight color
Edit `colors/default.xml`:
```xml
<color name="highlight">ff00ff00</color>  <!-- Green instead of blue -->
```

### Add a new streaming addon
Edit `streaming_addon_detector.py`:
```python
KNOWN_STREAMING_ADDONS = {
    'plugin.video.crunchyroll': 'Crunchyroll',
    'plugin.video.mystreaming': 'My Streaming Service',  # Add this line
    # ... other addons
}
```

### Add a new home menu item
Edit `1080i/Home.xml` in the `<content>` section:
```xml
<item>
    <label>My Custom Section</label>
    <onclick>ActivateWindow(Videos,plugin)</onclick>
    <icon>special://skin/media/logos/custom.png</icon>
</item>
```

### Modify home screen layout
Edit `1080i/Home.xml`:
- Change `<width>` and `<height>` to adjust sizes
- Modify `<posx>` and `<posy>` to reposition elements
- Change `<font>` for different text sizes

## Installing for Testing

1. Copy the entire `skin.estuary.shinn512` folder to your Kodi addons directory:
   - Linux/Mac: `~/.kodi/addons/`
   - Windows: `%APPDATA%\kodi\addons\`
   - Kodi on TV: Check your device's storage location

2. Restart Kodi

3. Go to `Settings > Interface > Skins`

4. Select "Shinn5112's Estuary"

5. Restart Kodi for the skin to fully load

## Debugging Tips

### View Kodi logs
- Look for errors in `~/.kodi/kodi.log`
- Errors in XML files will prevent the skin from loading
- Python errors will be logged if skin helpers are used

### Common XML Issues
- Unclosed tags (e.g., missing `</control>`)
- Invalid window IDs
- Missing texture files
- Incorrect path references

### Test specific windows
In Kodi debug mode, you can directly activate windows:
- `ActivateWindow(Home)` - Test the home screen
- `ActivateWindow(1138)` - Test the streaming addons window (ID 1138)

## Extending the Skin Further

### Add More Windows
Create new XML files in `1080i/` for different screens:
- `Settings.xml` - Custom settings interface
- `VideoList.xml` - Streaming video browsing
- `SearchStreaming.xml` - Search streaming content

### Create Themes
Add more color schemes:
- Create `colors/dark.xml`
- Create `colors/light.xml`
- Users can switch themes in skin settings

### Add Python Components
Enhance `streaming_addon_detector.py` to:
- Fetch streaming addon metadata from online sources
- Track recently played streams
- Create streaming playlists
- Manage favorites

## Resources

- [Kodi Skin Development Wiki](https://kodi.wiki/view/Skinning)
- [Estuary Skin Repository](https://github.com/xbmc/skin.estuary)
- [XML GUI Window Descriptions](https://kodi.wiki/view/Window_IDs)
- [Kodi Script Python API](https://kodi.wiki/view/Script)

## Next Steps

1. Test the skin in Kodi
2. Customize colors and fonts to your preference
3. Add more streaming addon IDs to the detector
4. Create custom graphics/logos for your services
5. Add additional windows for specific streaming services
6. Share with the community on GitHub or Kodi forums
