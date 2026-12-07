# Quick Start Guide: Shinn5112's Estuary Skin

## Installation Steps

### For Linux/Mac Users:
```bash
# Navigate to your Kodi addons folder
cd ~/.kodi/addons/

# If the skin folder doesn't exist yet, copy it from the repository
cp -r ~/Github/kodi/skin.estuary.shinn512 ~/.kodi/addons/

# Restart Kodi
```

### For Windows Users:
1. Open File Explorer
2. Navigate to `%APPDATA%\kodi\addons\`
3. Copy the `skin.estuary.shinn512` folder there
4. Restart Kodi

### For Kodi on TV/Android:
1. SSH or use a file manager to navigate to your Kodi addons folder
2. Copy the skin folder there
3. Restart Kodi

## Activate the Skin in Kodi

1. Open Kodi
2. Go to **Settings** > **Interface** > **Skins**
3. Find and select **Shinn5112's Estuary**
4. Click on it to activate
5. Restart Kodi for changes to take effect

## What's New in This Skin?

### Home Screen
Your new home screen includes these menu items:
- **TV Shows** - Browse your TV library
- **Movies** - Browse your movie library
- **Music** - Access your music
- **Streaming** - **NEW!** Quick access to streaming service addons
- **Settings** - Configure Kodi

### Streaming Section
When you click on "Streaming", you'll see:
- All detected streaming addons installed on your system
- Addon icons and names in a grid layout
- One-click access to launch your favorite streaming services

### Supported Streaming Services
The skin automatically detects these services if installed:
- Crunchyroll
- Netflix
- Hulu
- HiDive
- Prime Video
- Disney+
- HBO Max
- Peacock
- Paramount+
- YouTube
- Twitch
- And more!

## Customization

### Change Colors
Edit `skin.estuary.shinn512/colors/default.xml`:
```xml
<color name="highlight">ff00ff00</color>  <!-- Change to green -->
```

### Add More Streaming Services
Edit `skin.estuary.shinn512/streaming_addon_detector.py`:
```python
KNOWN_STREAMING_ADDONS = {
    'plugin.video.myservice': 'My Service',
}
```

### Modify Home Menu
Edit `skin.estuary.shinn512/1080i/Home.xml` to:
- Add/remove menu items
- Change layout and positioning
- Adjust text sizes and fonts

## Troubleshooting

### Skin Won't Load
- Check Kodi logs at `~/.kodi/kodi.log`
- Ensure all XML files are in `1080i/` folder
- Verify XML syntax (no unclosed tags)

### Streaming Section Empty
- Install some streaming addon plugins (e.g., plugin.video.crunchyroll)
- Restart Kodi to detect addons
- Check that addon IDs match those in `streaming_addon_detector.py`

### Wrong Colors/Fonts
- Clear Kodi cache: `Settings > System > Library > Clean Library`
- Delete Kodi cache folder: `~/.kodi/cache/`
- Restart Kodi

### Need to Revert to Estuary
1. Go to `Settings > Interface > Skins`
2. Select the original **Estuary** skin
3. Restart Kodi

## File Structure Reference

```
skin.estuary.shinn512/
├── 1080i/              <- UI layouts (modify for menu/layout changes)
├── colors/             <- Colors (modify for color scheme changes)
├── backgrounds/        <- Background images
├── images/             <- UI element graphics
├── media/              <- Logos and assets
├── addon.xml           <- Addon metadata (don't modify)
└── streaming_addon_detector.py  <- Addon detection logic
```

## Tips & Tricks

1. **Fast Menu Navigation**: Use arrow keys to quickly move between menu items
2. **Customizing Fonts**: Edit `font/font.xml` to change text size and style
3. **Adding Background**: Replace images in `backgrounds/` folder
4. **Testing Changes**: After editing, clear Kodi cache and restart

## Need Help?

- **Installation Issues**: Check the README.md
- **Customization Help**: Read DEVELOPMENT.md
- **More Details**: Visit Kodi's skin wiki at https://kodi.wiki/view/Skinning

## Want to Share Your Customizations?

If you create a great customization:
1. Fork or clone the repository
2. Make your changes
3. Test thoroughly
4. Create a pull request with a description of changes
5. Help others enjoy your improvements!

## License

This skin is licensed under Creative Commons Attribution Non Commercial Share Alike 4.0.
See LICENSE.txt for details.

---

**Enjoy your new streaming-focused Kodi skin!** 🎬
